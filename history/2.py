
# ============================================================
# main.py
# Raspberry Pi Pico RP2040 + SIMCom A7670C
# AWS MQTT over TLS + external LED on GP15
#
# Incoming payloads:
# {"command":"LED_ON"}
# {"command":"LED_OFF"}
# ============================================================

from machine import UART, Pin
import time
CONFIG_FILE = "config.txt"


def load_config():
    """Load all settings from config.txt."""

    config = {
        "MOTOR_STATE": 0,
        "WHEEL_COUNT": 30,
        "LUBRICANT_DURATION": 1,
    }

    try:
        with open(CONFIG_FILE, "r") as file:
            for line in file:
                line = line.strip()

                if "=" not in line:
                    continue

                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip()

                try:
                    value = int(value)
                except ValueError:
                    continue

                if key == "MOTOR_STATE" and value in (0, 1):
                    config[key] = value

                elif key == "WHEEL_COUNT" and 1 <= value <= 1000000:
                    config[key] = value

                elif (
                    key == "LUBRICANT_DURATION"
                    and 1 <= value <= 3600
                ):
                    config[key] = value

    except OSError:
        print("config.txt not found. Using default settings.")

    return config


def save_config():
    """Save all settings without deleting other values."""

    with open(CONFIG_FILE, "w") as file:
        file.write("MOTOR_STATE={}\n".format(motor_state))
        file.write("WHEEL_COUNT={}\n".format(wheel_count))
        file.write(
            "LUBRICANT_DURATION={}\n".format(lubricant_duration)
        )

    print("Configuration saved:")
    print("MOTOR_STATE:", motor_state)
    print("WHEEL_COUNT:", wheel_count)
    print("LUBRICANT_DURATION:", lubricant_duration)


def save_motor_state(state):
    """Save the motor/LED state while preserving other settings."""

    global motor_state

    if state not in (0, 1):
        raise ValueError("Motor state must be 0 or 1")

    motor_state = state
    save_config()


# Load all settings when the Pico starts.
config = load_config()

motor_state = config["MOTOR_STATE"]
wheel_count = config["WHEEL_COUNT"]
lubricant_duration = config["LUBRICANT_DURATION"]

print("Loaded MOTOR_STATE:", motor_state)
print("Loaded WHEEL_COUNT:", wheel_count)
print("Loaded LUBRICANT_DURATION:", lubricant_duration)

# -------------------- CONFIGURATION --------------------------

UART_ID = 0
UART_BAUDRATE = 115200
UART_TX_PIN = 0
UART_RX_PIN = 1


APN = "jionet"

MQTT_HOST = (
    "ec2-43-204-87-61.ap-south-1.compute.amazonaws.com"
)
MQTT_PORT = 8883

# Unique ID for this physical device.
# Each Pico must have its own ID.
MQTT_CLIENT_ID = "TBLS00001"

MQTT_USERNAME = "pico001"
MQTT_PASSWORD = "TBLS@2#"

# Build all topics from this device's ID.
MQTT_TOPIC = "tb/{}/led/command".format(MQTT_CLIENT_ID)
MQTT_ACK_TOPIC = "tb/{}/led/ack".format(MQTT_CLIENT_ID)
MQTT_STATUS_TOPIC = "tb/{}/status".format(MQTT_CLIENT_ID)

MQTT_CONFIG_TOPIC = "tb/{}/config/command".format(MQTT_CLIENT_ID)
MQTT_CONFIG_ACK_TOPIC = "tb/{}/config/ack".format(MQTT_CLIENT_ID)

MQTT_AVAILABILITY_TOPIC = "tb/{}/availability".format(MQTT_CLIENT_ID)

# This firmware currently controls GP15 as an LED.
# Change to "motor" only when it reports the real motor output.
STATUS_TARGET = "led"
CA_CERT = "isrgrootx1.pem"
SSL_CONTEXT = 0

# TEMPORARY diagnostic setting:
# Your demonstrated successful connection used certificate
# verification disabled. Do not retain this for production.
# Restore 1 after verifying the broker's certificate chain.
TLS_AUTH_MODE = 0

LED_GPIO = 15

# -------------------- HARDWARE ------------------------------

modem = UART(
    UART_ID,
    baudrate=UART_BAUDRATE,
    tx=Pin(UART_TX_PIN),
    rx=Pin(UART_RX_PIN),
    timeout=1000
)

led = Pin(LED_GPIO, Pin.OUT, value=motor_state)

rx_buffer = b""
connection_lost = False


# -------------------- UART HELPERS --------------------------

def read_until(markers, timeout_ms=5000):
    response = b""
    started = time.ticks_ms()

    while time.ticks_diff(
        time.ticks_ms(), started
    ) < timeout_ms:

        if modem.any():
            chunk = modem.read()

            if chunk:
                response += chunk

                for marker in markers:
                    if marker in response:
                        print(
                            response.decode(
                                "utf-8", "replace"
                            ),
                            end=""
                        )
                        return response

        time.sleep_ms(20)

    if response:
        print(
            response.decode("utf-8", "replace"),
            end=""
        )

    return response


def drain_uart(duration_ms=300):
    started = time.ticks_ms()

    while time.ticks_diff(
        time.ticks_ms(), started
    ) < duration_ms:

        if modem.any():
            data = modem.read()

            if data:
                print(
                    data.decode("utf-8", "replace"),
                    end=""
                )

        time.sleep_ms(20)


def send_at(command, timeout_ms=5000, quiet=False):
    if not quiet:
        print("\n\n>>", command)

    modem.write((command + "\r\n").encode())

    response = read_until(
        [b"OK\r\n", b"ERROR\r\n", b"+CME ERROR:"],
        timeout_ms
    )

    succeeded = (
        b"OK" in response
        and b"ERROR" not in response
    )

    if not quiet and not response:
        print("No modem response.")

    return succeeded


def send_topic_data(command, topic):
    # The modem prompts for the topic contents after this command.
    print("\n\n>>", command)
    modem.write((command + "\r\n").encode())

    response = read_until(
        [b">", b"ERROR\r\n", b"+CME ERROR:"],
        10000
    )

    if b">" not in response or b"ERROR" in response:
        raise RuntimeError(
            "Modem did not request MQTT topic data"
        )

    # Send the exact topic bytes, without adding CR/LF.
    print("Sending topic:", topic.decode())
    modem.write(topic)

    response = read_until(
        [b"OK\r\n", b"ERROR\r\n", b"+CME ERROR:"],
        10000
    )

    if b"OK" not in response or b"ERROR" in response:
        raise RuntimeError(
            "Modem rejected the MQTT topic"
        )



def send_mqtt_field(command, data):
    """Send a topic or payload using the modem's data prompt."""
    data = data.encode() if isinstance(data, str) else data

    print("\n>>", command)
    modem.write((command + "\r\n").encode())

    response = read_until(
        [b">", b"ERROR\r\n", b"+CME ERROR:"],
        10000
    )

    if b">" not in response or b"ERROR" in response:
        raise RuntimeError("MQTT data prompt failed")

    modem.write(data)

    response = read_until(
        [b"OK\r\n", b"ERROR\r\n", b"+CME ERROR:"],
        10000
    )

    if b"OK" not in response or b"ERROR" in response:
        raise RuntimeError("MQTT topic/payload rejected")

def publish_device_status(state):
    """
    Publish the current device state to MQTT.
    Retain the latest status so a new subscriber can receive it.
    """
    import ujson

    topic = MQTT_STATUS_TOPIC.encode()

    payload = ujson.dumps({
        "deviceId": MQTT_CLIENT_ID,
        "target": STATUS_TARGET,
        "state": state
    }).encode()

    # Set the status topic.
    send_mqtt_field(
        "AT+CMQTTTOPIC=0," + str(len(topic)),
        topic
    )

    # Set the JSON payload.
    send_mqtt_field(
        "AT+CMQTTPAYLOAD=0," + str(len(payload)),
        payload
    )

    # QoS 1, 60-second timeout, retain enabled.
    modem.write(b"AT+CMQTTPUB=0,1,60,1\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        30000
    )

    if b"+CMQTTPUB: 0,0" not in response:
        raise RuntimeError("Failed to publish device status")

    print("Device status published:", state)
    

def publish_device_ack(state, command_id):
    """Publish the acknowledgement for the matching command."""
    import ujson

    topic = MQTT_ACK_TOPIC.encode()

    payload = ujson.dumps({
        "deviceId": MQTT_CLIENT_ID,
        "commandId": command_id,
        "state": state,
        "status": "confirmed"
    }).encode()

    send_mqtt_field(
        "AT+CMQTTTOPIC=0," + str(len(topic)),
        topic
    )

    send_mqtt_field(
        "AT+CMQTTPAYLOAD=0," + str(len(payload)),
        payload
    )

    print("\n>> AT+CMQTTPUB=0,1,60,0")
    modem.write(b"AT+CMQTTPUB=0,1,60,0\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        30000
    )

    if b"+CMQTTPUB: 0,0" not in response:
        raise RuntimeError("MQTT acknowledgement publish failed")

    print("Device acknowledgement published:", state, command_id)

def publish_config_ack(command_id, status, message=None):
    """Publish configuration save confirmation to MQTT."""
    import ujson

    topic = MQTT_CONFIG_ACK_TOPIC.encode()

    payload_data = {
        "deviceId": MQTT_CLIENT_ID,
        "commandId": command_id,
        "status": status,
        "wheelCount": wheel_count,
        "lubricantDuration": lubricant_duration,
    }

    if message:
        payload_data["message"] = message

    payload = ujson.dumps(payload_data).encode()

    send_mqtt_field(
        "AT+CMQTTTOPIC=0," + str(len(topic)),
        topic
    )

    send_mqtt_field(
        "AT+CMQTTPAYLOAD=0," + str(len(payload)),
        payload
    )

    modem.write(b"AT+CMQTTPUB=0,1,60,0\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        30000
    )

    if b"+CMQTTPUB: 0,0" not in response:
        raise RuntimeError("Configuration acknowledgement failed")

    print("Configuration acknowledgement:", status, command_id)

def publish_device_availability(status):
    """Publish whether the device is online or offline."""
    import ujson

    if status not in ("online", "offline"):
        raise ValueError("Invalid availability status")

    topic = MQTT_AVAILABILITY_TOPIC.encode()

    payload = ujson.dumps({
        "deviceId": MQTT_CLIENT_ID,
        "status": status
    }).encode()

    send_mqtt_field(
        "AT+CMQTTTOPIC=0," + str(len(topic)),
        topic
    )

    send_mqtt_field(
        "AT+CMQTTPAYLOAD=0," + str(len(payload)),
        payload
    )

    # QoS 1, timeout 60 seconds, retain disabled.
    # This avoids leaving a stale retained "online" value
    # when the modem's Last Will publishes "offline".
    modem.write(b"AT+CMQTTPUB=0,1,60,0\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        30000
    )

    if b"+CMQTTPUB: 0,0" not in response:
        raise RuntimeError("Availability publish failed")

    print("Device availability published:", status)

# -------------------- MQTT CONNECTION -----------------------

def reset_mqtt():
    # These commands may return ERROR if there is no active
    # session. That is normal during startup after a power cut.
    send_at("AT+CMQTTDISC=0", 3000, quiet=True)
    time.sleep_ms(200)

    drain_uart(200)

    send_at("AT+CMQTTREL=0", 3000, quiet=True)
    time.sleep_ms(200)

    send_at("AT+CMQTTSTOP", 5000, quiet=True)
    time.sleep(1)


def get_registration_status():
    """Return the current CEREG status, or None if unreadable."""
    modem.write(b"AT+CEREG?\r\n")

    response = read_until(
        [b"OK\r\n", b"ERROR\r\n", b"+CME ERROR:"],
        5000
    )

    marker = b"+CEREG:"
    if marker not in response:
        return None

    try:
        line = response.rsplit(marker, 1)[1]
        line = line.split(b"\r", 1)[0].strip()
        fields = [item.strip() for item in line.split(b",")]

        # With AT+CEREG=2, the fields are <n>,<stat>,...
        return int(fields[1]) if len(fields) >= 2 else int(fields[0])

    except Exception:
        return None


def ensure_cellular_registered():
    """Initialize Jio LTE and wait until the SIM registers."""

    print("\n========== CELLULAR INITIALIZATION ==========")

    if not send_at("AT+CEREG=2", 5000):
        raise RuntimeError("Failed to enable registration reporting")

    # Preserve the PDP contexts from the previously working setup.
    if not send_at(
        'AT+CGDCONT=1,"IPV4V6","jionet"', 8000
    ):
        raise RuntimeError("Failed to configure Jio APN")

    if not send_at(
        'AT+CGDCONT=2,"IPV4V6","ims"', 8000
    ):
        raise RuntimeError("Failed to configure IMS context")

    # Avoid resetting the radio if it is already registered.
    status = get_registration_status()

    if status in (1, 5):
        print("Cellular network already registered:", status)
        return

    # Reproduce the radio initialization that worked for you.
    if not send_at("AT+CNMP=38", 10000):
        raise RuntimeError("Failed to select LTE mode")

    if not send_at("AT+CFUN=0", 10000):
        raise RuntimeError("Failed to disable radio temporarily")

    time.sleep(1)

    if not send_at("AT+CFUN=1", 15000):
        raise RuntimeError("Failed to restore radio functionality")

    # Allow the SIM and radio to initialize.
    time.sleep(8)

    if not send_at("AT+COPS=0", 60000):
        raise RuntimeError("Failed to enable automatic operator selection")

    print("Waiting for cellular registration...")

    start = time.ticks_ms()
    timeout_ms = 180000

    while time.ticks_diff(time.ticks_ms(), start) < timeout_ms:
        status = get_registration_status()
        print("Cellular registration status:", status)

        if status in (1, 5):
            print("Cellular registration successful.")
            return

        time.sleep(5)

    raise RuntimeError(
        "Cellular registration timed out. "
        "Check Jio service, SIM authorization and antenna."
    )


def connect_to_broker():
    global connection_lost

    connection_lost = False

    # Wait for modem communication.
    if not send_at("AT", 5000):
        raise RuntimeError(
            "No response from A7670C. Check UART wiring."
        )

    send_at("ATE0", 3000)
    send_at("AT+CMEE=2", 3000)

    # Clean up stale local MQTT state.
    reset_mqtt()

    # Cellular APN.
    # Restore cellular connectivity before attempting MQTT.
    ensure_cellular_registered()

    # TLS settings.
    if not send_at(
        'AT+CSSLCFG="sslversion",0,4'
    ):
        raise RuntimeError("Failed to configure TLS version")

    if not send_at(
        'AT+CSSLCFG="authmode",1,'
        + str(TLS_AUTH_MODE)
    ):
        raise RuntimeError("Failed to configure TLS authentication")

    if not send_at(
        'AT+CSSLCFG="cacert",0,"'
        + CA_CERT + '"'
    ):
        raise RuntimeError("Failed to configure CA certificate")

    if not send_at(
        'AT+CSSLCFG="enableSNI",0,1'
    ):
        raise RuntimeError("Failed to enable SNI")

    # Start MQTT service.
    if not send_at("AT+CMQTTSTART", 15000):
        raise RuntimeError("MQTT service failed to start")

    time.sleep(1)
    drain_uart(300)

    # Acquire MQTT client.
    if not send_at(
        'AT+CMQTTACCQ=0,"'
        + MQTT_CLIENT_ID + '",1',
        8000
    ):
        raise RuntimeError("Failed to acquire MQTT client")

    # Assign SSL context to MQTT client.
    if not send_at(
        "AT+CMQTTSSLCFG=0,"
        + str(SSL_CONTEXT),
        8000
    ):
        raise RuntimeError("Failed to assign TLS context")

    # Configure MQTT Last Will before connecting.
    import ujson

    will_topic = MQTT_AVAILABILITY_TOPIC.encode()

    send_topic_data(
        "AT+CMQTTWILLTOPIC=0," + str(len(will_topic)),
        will_topic
    )

    will_payload = ujson.dumps({
        "deviceId": MQTT_CLIENT_ID,
        "status": "offline"
    }).encode()

    send_mqtt_field(
        "AT+CMQTTWILLMSG=0,"
        + str(len(will_payload))
        + ",1",
        will_payload
    )

    print("MQTT Last Will configured: offline")

    # Connect using the previously working credentials.
    broker_url = (
        "tcp://" + MQTT_HOST + ":" + str(MQTT_PORT)
    )

    command = (
        'AT+CMQTTCONNECT=0,"'
        + broker_url
        + '",10,1,"'
        + MQTT_USERNAME
        + '","'
        + MQTT_PASSWORD
        + '"'
    )

    print("\n\n>>", command.split(',"')[0] + ',[credentials hidden]')

    modem.write((command + "\r\n").encode())

    # OK alone does not mean MQTT is connected.
    # Wait for the asynchronous +CMQTTCONNECT result.
    response = read_until(
        [
            b"+CMQTTCONNECT:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        120000
    )

    if b"+CMQTTCONNECT:" not in response:
        raise RuntimeError(
            "No MQTT connection result received"
        )

    try:
        result = response.split(
            b"+CMQTTCONNECT:", 1
        )[1].splitlines()[0]

        status = int(result.split(b",")[-1].strip())

    except Exception:
        raise RuntimeError(
            "Could not parse MQTT connection result"
        )

    if status != 0:
        raise RuntimeError(
            "Broker rejected MQTT connection, code "
            + str(status)
        )

    print("\nMQTT broker connected successfully.")
    
    try:
        publish_device_availability("online")
    except Exception as error:
        print("Failed to publish online status:", error)

    # Correct A7670C subscription sequence:
    # 1. Set topic length and QoS.
    # 2. Send topic bytes after the prompt.
    # 3. Execute CMQTTSUB with message ID 0.

    topic = MQTT_TOPIC.encode()

    command = (
        "AT+CMQTTSUBTOPIC=0,"
        + str(len(topic))
        + ",2"
    )

    send_topic_data(command, topic)

    print("\n\n>> AT+CMQTTSUB=0,0")
    modem.write(b"AT+CMQTTSUB=0,0\r\n")

    response = read_until(
        [
            b"+CMQTTSUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        15000
    )

    if (
        b"+CMQTTSUB: 0,0" not in response
        and b"+CMQTTSUB:0,0" not in response
    ):
        raise RuntimeError(
            "MQTT topic subscription failed"
        )
    
    
    print("\nSubscribed to:", MQTT_TOPIC)
    
        # Subscribe to configuration commands.
    config_topic = MQTT_CONFIG_TOPIC.encode()

    command = (
        "AT+CMQTTSUBTOPIC=0,"
        + str(len(config_topic))
        + ",2"
    )

    send_topic_data(command, config_topic)

    modem.write(b"AT+CMQTTSUB=0,0\r\n")

    response = read_until(
        [
            b"+CMQTTSUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        15000
    )

    if (
        b"+CMQTTSUB: 0,0" not in response
        and b"+CMQTTSUB:0,0" not in response
    ):
        raise RuntimeError(
            "Configuration topic subscription failed"
        )

    print("Subscribed to:", MQTT_CONFIG_TOPIC)

    current_state = "ON" if motor_state == 1 else "OFF"

    try:
        publish_device_status(current_state)
    except Exception as error:
        print("Failed to publish initial device status:", error)

    print("Waiting for LED commands...")


# -------------------- LED COMMAND HANDLER -------------------

def poll_mqtt():
    global rx_buffer
    global connection_lost
    global motor_state
    global wheel_count
    global lubricant_duration

    if not modem.any():
        return

    chunk = modem.read()

    if not chunk:
        return

    rx_buffer += chunk

    # Detect broker/network disconnection.
    if (
        b"+CMQTTCONNLOST:" in rx_buffer
        or b"+CMQTTNONET" in rx_buffer
    ):
        print("\nMQTT connection lost.")
        rx_buffer = b""
        connection_lost = True
        return

    # MQTT payload is a JSON object inside the modem's UART output.
    start = rx_buffer.find(b"{")
    end = (
        rx_buffer.find(b"}", start + 1)
        if start >= 0
        else -1
    )

    if start >= 0 and end > start:
        raw_payload = rx_buffer[start:end + 1]

        # Clear the received data before publishing an acknowledgement.
        rx_buffer = b""

        try:
            import ujson
            message = ujson.loads(raw_payload.decode("utf-8"))
        except Exception as error:
            print("Invalid MQTT command:", error)
            return

        device_id = message.get("deviceId")
        command_id = message.get("commandId")
        command = message.get("command")

        # Only execute commands addressed to this device.
        if device_id != MQTT_CLIENT_ID:
            print("Ignoring command for another device.")
            return
        
        if not isinstance(command_id, str) or not command_id:
            print("Ignoring command without commandId.")
            return

        # Handle configuration updates.
        if command == "SET_CONFIG":
            new_wheel_count = message.get("wheelCount")
            new_duration = message.get("lubricantDuration")

            if (
                type(new_wheel_count) is not int
                or not 1 <= new_wheel_count <= 1000000
                or type(new_duration) is not int
                or not 1 <= new_duration <= 3600
            ):
                print("Invalid configuration values.")

                try:
                    publish_config_ack(
                        command_id,
                        "failed",
                        "Invalid configuration values"
                    )
                except Exception as error:
                    print("Failed to publish config acknowledgement:", error)

                return

            # Keep the previous values in case saving fails.
            previous_wheel_count = wheel_count
            previous_duration = lubricant_duration

            wheel_count = new_wheel_count
            lubricant_duration = new_duration

            try:
                save_config()

            except Exception as error:
                wheel_count = previous_wheel_count
                lubricant_duration = previous_duration

                print("Failed to save configuration:", error)

                try:
                    publish_config_ack(
                        command_id,
                        "failed",
                        "Could not save config.txt"
                    )
                except Exception as ack_error:
                    print("Failed to publish config acknowledgement:", ack_error)

                return

            print("Configuration updated successfully.")
            print("Wheel count:", wheel_count)
            print("Lubricant duration:", lubricant_duration)

            try:
                publish_config_ack(command_id, "confirmed")
            except Exception as error:
                print("Failed to publish config acknowledgement:", error)

            return

        # Existing LED commands.
        elif command == "LED_ON":
            led.value(1)
            save_motor_state(1)
            state = "ON"

        elif command == "LED_OFF":
            led.value(0)
            save_motor_state(0)
            state = "OFF"

        else:
            print("Unknown MQTT command:", command)
            return
        
        print("LED output applied:", state)
        print("Command ID:", command_id)

        try:
           publish_device_status(state)
        except Exception as error:
           print("Failed to publish device status:", error)
        
        try:
            publish_device_ack(state, command_id)
        except Exception as error:
            print("Failed to publish acknowledgement:", error)

    elif b"+CMQTTRXEND:" in rx_buffer:
        rx_buffer = b""

    elif len(rx_buffer) > 1024:
        rx_buffer = rx_buffer[-256:]

# -------------------- AUTOMATIC STARTUP ---------------------

print("\nPico booted.")
print("Waiting for A7670C modem...")
time.sleep(8)

while True:
    try:

        connect_to_broker()

        while True:
            poll_mqtt()

            if connection_lost:
                raise RuntimeError(
                    "MQTT link lost; reconnecting"
                )

            time.sleep_ms(20)

    except Exception as error:
        print("\n\nERROR:", error)


        print("Retrying MQTT setup in 10 seconds...")
        time.sleep(10)

# it has ack, availability