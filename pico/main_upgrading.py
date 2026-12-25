# ============================================================
# main.py
# Raspberry Pi Pico RP2040 + SIMCom A7670C + Dual INA260
# AWS MQTT over TLS + external LED/output + Battery/Solar telemetry
#
# Incoming payloads:
# {"deviceId":"TBLS00002","commandId":"...","command":"LED_ON"}
# {"deviceId":"TBLS00002","commandId":"...","command":"LED_OFF"}
# {"deviceId":"TBLS00002","commandId":"...","command":"SET_CONFIG","wheelCount":30,"lubricantDuration":1}
# ============================================================

from machine import I2C, Pin, UART
import time
import ujson
from wheel_counter import WheelCounter
from motor_health import MotorHealthMonitor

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
motor_health_monitor = None

# Unique ID for this physical device.
# Each Pico must have its own ID.
MQTT_CLIENT_ID = "TBLS00001"

MQTT_USERNAME = "pico001"
MQTT_PASSWORD = "TBLS@2#"

# Build all topics from this device's ID.
MQTT_TOPIC = "tb/{}/led/command".format(MQTT_CLIENT_ID)
MQTT_ACK_TOPIC = "tb/{}/led/ack".format(MQTT_CLIENT_ID)
MQTT_STATUS_TOPIC = "tb/{}/status".format(MQTT_CLIENT_ID)
MQTT_TELEMETRY_TOPIC = "tb/{}/telemetry".format(MQTT_CLIENT_ID)
MQTT_PROXIMITY_TOPIC = "tb/{}/proximity".format(MQTT_CLIENT_ID)
MQTT_MOTOR_HEALTH_TOPIC = "tb/{}/motor/health".format(MQTT_CLIENT_ID)

MQTT_CONFIG_TOPIC = "tb/{}/config/command".format(MQTT_CLIENT_ID)
MQTT_CONFIG_ACK_TOPIC = "tb/{}/config/ack".format(MQTT_CLIENT_ID)
MQTT_CONFIG_STATUS_TOPIC = "tb/{}/config/status".format(MQTT_CLIENT_ID)

MQTT_AVAILABILITY_TOPIC = "tb/{}/availability".format(MQTT_CLIENT_ID)

# This firmware currently controls LED_GPIO as an LED.
# Change to "motor" only when it reports the real motor output.
STATUS_TARGET = "led"
CA_CERT = "isrgrootx1.pem"
SSL_CONTEXT = 0

# TEMPORARY diagnostic setting:
# Your demonstrated successful connection used certificate
# verification disabled. Do not retain this for production.
# Restore 1 after verifying the broker's certificate chain.
TLS_AUTH_MODE = 0

LED_GPIO = 17

# Dual INA260 I2C configuration
BAT_ADDR = 0x40
SOLAR_ADDR = 0x40  # Update if A0/A1 jumpers are bridged on the solar sensor

REG_CURRENT = 0x01
REG_BUS_VOLTAGE = 0x02
REG_POWER = 0x03

# TELEMETRY_INTERVAL_MS = 1000 * 10 # 10 sec
TELEMETRY_INTERVAL_MS = 1000 * 60 # 1 min
# -------------------- MQTT RECOVERY --------------------

MQTT_KEEPALIVE_SECONDS = 60
MAX_TELEMETRY_FAILURES = 2

RECONNECT_INITIAL_DELAY = 5
RECONNECT_MAX_DELAY = 60

MAX_MQTT_RECONNECT_FAILURES = 3
# -------------------- HARDWARE ------------------------------

modem = UART(
    UART_ID,
    baudrate=UART_BAUDRATE,
    tx=Pin(UART_TX_PIN),
    rx=Pin(UART_RX_PIN),
    timeout=1000
)

motor_state = 0

led = Pin(LED_GPIO, Pin.OUT, value=0)

# I2C0 for Battery (SDA = GP4, SCL = GP5)
i2c_solar = I2C(0, scl=Pin(5), sda=Pin(4), freq=100000)

# I2C1 for Solar Panel (SDA = GP6, SCL = GP7)
i2c_bat = I2C(1, scl=Pin(7), sda=Pin(6), freq=100000)

rx_buffer = b""
connection_lost = False
telemetry_failures = 0
urc_tail = b""
last_telemetry_ms = None


# -------------------- INA260 TELEMETRY ----------------------

def read_voltage(i2c_bus, addr):
    data = i2c_bus.readfrom_mem(addr, REG_BUS_VOLTAGE, 2)
    raw_val = (data[0] << 8) | data[1]
    # 1.25 mV per LSB
    return raw_val * 0.00125


def read_current_amps(i2c_bus, addr):
    data = i2c_bus.readfrom_mem(addr, REG_CURRENT, 2)
    raw_val = (data[0] << 8) | data[1]
    # Convert unsigned 16-bit to signed 16-bit (handles negative/charging current)
    if raw_val > 32767:
        raw_val -= 65536
    # 1.25 mA per LSB -> divide by 1000 for Amps (0.00125 A)
    return raw_val * 0.00125

def poll_motor_health():

    if motor_health_monitor is None:
        return

    try:

        motor_health_monitor.poll()

    except Exception as error:

        print("[MOTOR HEALTH ERROR]", error)

def read_power_watts(i2c_bus, addr):
    data = i2c_bus.readfrom_mem(addr, REG_POWER, 2)
    raw_val = (data[0] << 8) | data[1]
    # 10 mW per LSB -> 0.01 W
    return raw_val * 0.01


def voltage_to_percentage(voltage):
    max_v = 28.8
    min_v = 20.0
    if voltage >= max_v:
        return 100.0
    elif voltage <= min_v:
        return 0.0
    return ((voltage - min_v) / (max_v - min_v)) * 100.0


def read_channel(i2c_bus, addr):
    voltage = read_voltage(i2c_bus, addr)
    amps = read_current_amps(i2c_bus, addr)
    watts = read_power_watts(i2c_bus, addr)
    return voltage, amps, amps * 1000.0, watts


def sample_power_channels():
    """Read battery and solar INA260 channels independently and print logs."""
    bat_data = None
    sol_data = None

    try:
        bat_v, bat_a, bat_ma, bat_w = read_channel(i2c_bat, BAT_ADDR)
        bat_pct = voltage_to_percentage(bat_v)
        bat_data = {
            "voltageV": round(bat_v, 3),
            "percentage": round(bat_pct, 1),
            "currentA": round(bat_a, 3),
            "currentMA": round(bat_ma, 1),
            "powerW": round(bat_w, 2),
        }
        print(
            f"[BAT]   V: {bat_v:.3f}V ({bat_pct:.1f}%) | "
            f"I: {bat_a:.3f}A ({bat_ma:.1f}mA) | P: {bat_w:.2f}W"
        )
    except Exception as e:
        print("Error reading Battery INA260:", e)

    try:
        sol_v, sol_a, sol_ma, sol_w = read_channel(i2c_solar, SOLAR_ADDR)
        sol_data = {
            "voltageV": round(sol_v, 3),
            "currentA": round(sol_a, 3),
            "currentMA": round(sol_ma, 1),
            "powerW": round(sol_w, 2),
        }
        print(
            f"[SOLAR] V: {sol_v:.3f}V | "
            f"I: {sol_a:.3f}A ({sol_ma:.1f}mA) | P: {sol_w:.2f}W"
        )
    except Exception as e:
        print("Error reading Solar INA260:", e)

    return bat_data, sol_data


# -------------------- UART HELPERS --------------------------

def inspect_modem_notifications(data):
    global connection_lost
    global urc_tail

    if not data:
        return

    combined = urc_tail + data

    if (
        b"+CMQTTCONNLOST:" in combined
        or b"+CMQTTNONET" in combined
    ):
        print("[MQTT] Connection lost notification received.")

        connection_lost = True
        urc_tail = b""
        return

    urc_tail = combined[-64:]
    
def read_until(markers, timeout_ms=5000):
    response = b""
    started = time.ticks_ms()

    while time.ticks_diff(
        time.ticks_ms(), started
    ) < timeout_ms:
        
        poll_motor_health()

        available = modem.any()
        
        if available:
            chunk = modem.read(available)

            if chunk:
                inspect_modem_notifications(chunk)
                response += chunk

                for marker in markers:
                    marker_position = response.find(marker)

                    if marker_position == -1:
                        continue

                    if marker.startswith(b"+"):
                        line_end = response.find(
                            b"\n",
                            marker_position + len(marker)
                        )

                        if line_end == -1:
                            continue

                    if marker_position >= 0:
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
        
        poll_motor_health()

        available = modem.any()
        
        if available:
            data = modem.read(available)

            if data:
                inspect_modem_notifications(data)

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

    data = data.encode() if isinstance(data, str) else data

    print("\n>>", command)

    modem.write((command + "\r\n").encode())

    response = read_until(
        [b">", b"ERROR\r\n", b"+CME ERROR:"],
        10000
    )

    if b">" not in response or b"ERROR" in response:

        raise RuntimeError("MQTT data prompt failed")

    # Send larger payloads in smaller chunks.
    chunk_size = 64 if len(data) > 256 else len(data)

    offset = 0

    if len(data) > 256:
        monitored_sleep_ms(20)

    while offset < len(data):

        chunk = data[offset:offset + chunk_size]

        written = modem.write(chunk)

        if not written:

            raise RuntimeError("UART data transmission failed")

        offset += written

        if offset < len(data):

            monitored_sleep_ms(20)

    print(
        "[UART] Bytes written:",
        offset,
        "/",
        len(data)
    )

    response = read_until(
        [b"OK\r\n", b"ERROR\r\n", b"+CME ERROR:"],
        10000
    )

    if b"OK" not in response or b"ERROR" in response:

        print("[UART] Raw response:", repr(response))

        raise RuntimeError("MQTT topic/payload rejected")

def publish_device_status(state):
    """
    Publish the current device state to MQTT.
    Retain the latest status so a new subscriber can receive it.
    """
    topic = MQTT_STATUS_TOPIC.encode()

    payload = ujson.dumps({
        "deviceId": MQTT_CLIENT_ID,
        "target": STATUS_TARGET,
        "state": state
    }).encode()

    send_mqtt_field(
        "AT+CMQTTTOPIC=0," + str(len(topic)),
        topic
    )

    send_mqtt_field(
        "AT+CMQTTPAYLOAD=0," + str(len(payload)),
        payload
    )

    modem.write(b"AT+CMQTTPUB=0,1,15,1\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        20000
    )

    if (
        b"+CMQTTPUB: 0,0" not in response
        and b"+CMQTTPUB:0,0" not in response
    ):
        raise RuntimeError("Failed to publish device status")

    print("Device status published:", state)


def publish_device_ack(state, command_id):
    """Publish the acknowledgement for the matching command."""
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

    print("\n>> AT+CMQTTPUB=0,1,15,0")
    modem.write(b"AT+CMQTTPUB=0,1,15,0\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        20000
    )

    if (
        b"+CMQTTPUB: 0,0" not in response
        and b"+CMQTTPUB:0,0" not in response
    ):
        raise RuntimeError("MQTT acknowledgement publish failed")

    print("Device acknowledgement published:", state, command_id)


def publish_config_ack(command_id, status, message=None):
    """Publish configuration save confirmation to MQTT."""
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

    modem.write(b"AT+CMQTTPUB=0,1,15,0\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        20000
    )

    if (
        b"+CMQTTPUB: 0,0" not in response
        and b"+CMQTTPUB:0,0" not in response
    ):
        raise RuntimeError("Configuration acknowledgement failed")

    print("Configuration acknowledgement:", status, command_id)

def publish_config_status():
    """Report the actual configuration stored on the Pico."""

    topic = MQTT_CONFIG_STATUS_TOPIC.encode()

    payload = ujson.dumps({
        "deviceId": MQTT_CLIENT_ID,
        "wheelCount": wheel_count,
        "lubricantDuration": lubricant_duration
    }).encode()

    send_mqtt_field(
        "AT+CMQTTTOPIC=0," + str(len(topic)),
        topic
    )

    send_mqtt_field(
        "AT+CMQTTPAYLOAD=0," + str(len(payload)),
        payload
    )

    # QoS 1, timeout 15 seconds, retained message
    modem.write(b"AT+CMQTTPUB=0,1,15,1\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        20000
    )

    if (
        b"+CMQTTPUB: 0,0" not in response
        and b"+CMQTTPUB:0,0" not in response
    ):
        raise RuntimeError(
            "Failed to publish configuration status"
        )

    print("[CONFIG] Configuration published successfully.")
    print("[CONFIG] Wheel count:", wheel_count)
    print("[CONFIG] Lubricant duration:", lubricant_duration)

def publish_device_availability(status):
    """Publish whether the device is online or offline."""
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

    modem.write(b"AT+CMQTTPUB=0,1,15,0\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        20000
    )

    if (
        b"+CMQTTPUB: 0,0" not in response
        and b"+CMQTTPUB:0,0" not in response
    ):
        raise RuntimeError("Availability publish failed")

    print("Device availability published:", status)


def publish_telemetry(bat_data, sol_data):
    """Publish telemetry even when both sensors fail."""
    
    topic = MQTT_TELEMETRY_TOPIC.encode()

    payload_obj = {
        "deviceId": MQTT_CLIENT_ID,
    }
    if bat_data is not None:
        payload_obj["battery"] = bat_data
    if sol_data is not None:
        payload_obj["solar"] = sol_data

    payload = ujson.dumps(payload_obj).encode()

    send_mqtt_field(
        "AT+CMQTTTOPIC=0," + str(len(topic)),
        topic
    )

    send_mqtt_field(
        "AT+CMQTTPAYLOAD=0," + str(len(payload)),
        payload
    )

    modem.write(b"AT+CMQTTPUB=0,1,15,0\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        20000
    )

    if (
        b"+CMQTTPUB: 0,0" not in response
        and b"+CMQTTPUB:0,0" not in response
    ):
        raise RuntimeError("Failed to publish telemetry")

    print("Telemetry published to:", MQTT_TELEMETRY_TOPIC)


def publish_proximity(data):

    topic = MQTT_PROXIMITY_TOPIC.encode()

    payload_obj = {
        "deviceId": MQTT_CLIENT_ID
    }
    
    payload_obj.update(data)

    payload = ujson.dumps(payload_obj).encode()

    send_mqtt_field(
        "AT+CMQTTTOPIC=0," + str(len(topic)),
        topic
    )

    send_mqtt_field(
        "AT+CMQTTPAYLOAD=0," + str(len(payload)),
        payload
    )

    modem.write(b"AT+CMQTTPUB=0,1,15,0\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        20000
    )

    if (
        b"+CMQTTPUB: 0,0" not in response
        and b"+CMQTTPUB:0,0" not in response
    ):
        raise RuntimeError(
            "Failed to publish proximity data"
        )

    print("[PROXIMITY] Published:", payload_obj)

def publish_motor_health(data):

    topic = MQTT_MOTOR_HEALTH_TOPIC.encode()

    payload_obj = {
        "deviceId": MQTT_CLIENT_ID
    }

    payload_obj.update(data)

    payload = ujson.dumps(payload_obj).encode()

    send_mqtt_field(
        "AT+CMQTTTOPIC=0," + str(len(topic)),
        topic
    )

    send_mqtt_field(
        "AT+CMQTTPAYLOAD=0," + str(len(payload)),
        payload
    )

    # QoS 1, timeout 15 seconds, non-retained.
    modem.write(b"AT+CMQTTPUB=0,1,15,0\r\n")

    response = read_until(
        [
            b"+CMQTTPUB:",
            b"ERROR\r\n",
            b"+CME ERROR:"
        ],
        20000
    )

    if (
        b"+CMQTTPUB: 0,0" not in response
        and b"+CMQTTPUB:0,0" not in response
    ):

        raise RuntimeError(
            "Failed to publish motor health"
        )

    print("[MOTOR HEALTH] Published:", payload_obj)

def monitored_sleep_ms(duration_ms):

    started = time.ticks_ms()

    while time.ticks_diff(
        time.ticks_ms(), started
    ) < duration_ms:

        poll_motor_health()

        time.sleep_ms(20)
# -------------------- MQTT CONNECTION -----------------------

def reset_mqtt():
    send_at("AT+CMQTTDISC=0", 3000, quiet=True)
    monitored_sleep_ms(200)

    drain_uart(200)

    send_at("AT+CMQTTREL=0", 3000, quiet=True)
    monitored_sleep_ms(200)

    send_at("AT+CMQTTSTOP", 5000, quiet=True)
    monitored_sleep_ms(1000)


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

        return int(fields[1]) if len(fields) >= 2 else int(fields[0])

    except Exception:
        return None


def ensure_cellular_registered():
    """Initialize Jio LTE and wait until the SIM registers."""

    print("\n========== CELLULAR INITIALIZATION ==========")

    if not send_at("AT+CEREG=2", 5000):
        raise RuntimeError("Failed to enable registration reporting")

    if not send_at(
        'AT+CGDCONT=1,"IPV4V6","jionet"', 8000
    ):
        raise RuntimeError("Failed to configure Jio APN")

    if not send_at(
        'AT+CGDCONT=2,"IPV4V6","ims"', 8000
    ):
        raise RuntimeError("Failed to configure IMS context")

    status = get_registration_status()

    if status in (1, 5):
        print("Cellular network already registered:", status)
        return

    if not send_at("AT+CNMP=38", 10000):
        raise RuntimeError("Failed to select LTE mode")

    if not send_at("AT+CFUN=0", 10000):
        raise RuntimeError("Failed to disable radio temporarily")

    monitored_sleep_ms(1000)

    if not send_at("AT+CFUN=1", 15000):
        raise RuntimeError("Failed to restore radio functionality")

    monitored_sleep_ms(8000)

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

        monitored_sleep_ms(5000)

    raise RuntimeError(
        "Cellular registration timed out. "
        "Check Jio service, SIM authorization and antenna."
    )


def recover_cellular_network():

    print("[RECOVERY] Restarting cellular radio...")

    reset_mqtt()

    if not send_at("AT+CFUN=0", 15000):
        raise RuntimeError("Failed to disable radio")

    monitored_sleep_ms(3000)

    if not send_at("AT+CFUN=1", 15000):
        raise RuntimeError("Failed to enable radio")

    monitored_sleep_ms(10000)

    ensure_cellular_registered()

    print("[RECOVERY] Cellular network restored.")
    
    
def connect_to_broker():
    global connection_lost
    global urc_tail

    connection_lost = False

    if not send_at("AT", 5000):
        raise RuntimeError(
            "No response from A7670C. Check UART wiring."
        )

    send_at("ATE0", 3000)
    send_at("AT+CMEE=2", 3000)

    reset_mqtt()
    ensure_cellular_registered()
    
    # Ignore notifications from the previous MQTT session.
    connection_lost = False
    urc_tail = b""

    if not send_at(
        'AT+CSSLCFG="sslversion",0,4'
    ):
        raise RuntimeError("Failed to configure TLS version")

    if not send_at(
    'AT+CSSLCFG="authmode",'
    + str(SSL_CONTEXT)
    + ','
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

    if not send_at("AT+CMQTTSTART", 15000):
        raise RuntimeError("MQTT service failed to start")

    monitored_sleep_ms(1000)
    drain_uart(300)

    if not send_at(
        'AT+CMQTTACCQ=0,"'
        + MQTT_CLIENT_ID + '",1',
        8000
    ):
        raise RuntimeError("Failed to acquire MQTT client")

    if not send_at(
        "AT+CMQTTSSLCFG=0,"
        + str(SSL_CONTEXT),
        8000
    ):
        raise RuntimeError("Failed to assign TLS context")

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

    broker_url = (
        "tcp://" + MQTT_HOST + ":" + str(MQTT_PORT)
    )

    command = (
        'AT+CMQTTCONNECT=0,"'
        + broker_url
        + '",'
        + str(MQTT_KEEPALIVE_SECONDS)
        + ',1,"'
        + MQTT_USERNAME
        + '","'
        + MQTT_PASSWORD
        + '"'
    )

    print("\n\n>>", command.split(',"')[0] + ',[credentials hidden]')

    modem.write((command + "\r\n").encode())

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

    current_state = (
    "ON" if wheel_monitor.motor_state == 1
    else "OFF"
    )

    try:
        publish_device_status(current_state)
    except Exception as error:
        print("Failed to publish initial device status:", error)

    # Synchronize actual configuration with backend.
    publish_config_status()

    # Mark device online after initialization.
    publish_device_availability("online")

    print("[MQTT] Device online and ready.")
    print("Waiting for LED commands and publishing power telemetry...")



# -------------------- COMMAND & TELEMETRY LOOP --------------

def poll_mqtt():
    global rx_buffer
    global connection_lost
    global motor_state
    global wheel_count
    global lubricant_duration

    available = modem.any()
    
    if not available:
        return
    
    chunk = modem.read(available)
    
    if not chunk:
        return


    inspect_modem_notifications(chunk)

    if connection_lost:
        rx_buffer = b""
        return

    rx_buffer += chunk

    start = rx_buffer.find(b"{")
    end = (
        rx_buffer.find(b"}", start + 1)
        if start >= 0
        else -1
    )

    if start >= 0 and end > start:
        raw_payload = rx_buffer[start:end + 1]
        rx_buffer = b""

        try:
            message = ujson.loads(raw_payload.decode("utf-8"))
        except Exception as error:
            print("Invalid MQTT command:", error)
            return

        device_id = message.get("deviceId")
        command_id = message.get("commandId")
        command = message.get("command")

        if device_id != MQTT_CLIENT_ID:
            print("Ignoring command for another device.")
            return

        if not isinstance(command_id, str) or not command_id:
            print("Ignoring command without commandId.")
            return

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
            
            wheel_monitor.update_config(
                wheel_count,
                lubricant_duration
            )
            print("Configuration updated successfully.")
            print("Wheel count:", wheel_count)
            print("Lubricant duration:", lubricant_duration)

            try:
                publish_config_ack(command_id, "confirmed")
            except Exception as error:
                print("Failed to publish config acknowledgement:", error)
                connection_lost = True
                return
            
            try:
                publish_config_status()
            except Exception as error:
                print("Failed to publish configuration status:", error)
                connection_lost = True
            
            return

        elif command == "LED_ON":
            wheel_monitor.manual_control(1)
            save_motor_state(1)
            state = "ON"
        
        elif command == "LED_OFF":
            wheel_monitor.manual_control(0)
            save_motor_state(0)
            state = "OFF"

        else:
            print("Unknown MQTT command:", command)
            return

        print("LED output applied:", state)
        print("Command ID:", command_id)

        try:
            started = time.ticks_ms()
        
            publish_device_ack(state, command_id)
        
            elapsed = time.ticks_diff(
                time.ticks_ms(), started
            )
        
            print("[PERFORMANCE] ACK publish:", elapsed, "ms")
            print("[PERFORMANCE] ACK publish:", elapsed / 1000, "seconds")
        
        except Exception as error:
            print("Failed to publish acknowledgement:", error)
            connection_lost = True
            return
        
        try:
            publish_device_status(state)
        except Exception as error:
            print("Failed to publish device status:", error)
            connection_lost = True

    elif b"+CMQTTRXEND:" in rx_buffer:
        rx_buffer = b""

    elif len(rx_buffer) > 1024:
        rx_buffer = rx_buffer[-256:]


def poll_telemetry():
    global last_telemetry_ms
    global telemetry_failures
    global connection_lost

    now = time.ticks_ms()

    if (
        last_telemetry_ms is not None
        and time.ticks_diff(
            now, last_telemetry_ms
        ) < TELEMETRY_INTERVAL_MS
    ):
        return

    last_telemetry_ms = now

    bat_data, sol_data = sample_power_channels()

    print("-" * 60)

    if bat_data is None and sol_data is None:
        print("[SENSOR] Both INA260 sensors unavailable.")
        print("[SENSOR] Publishing telemetry for health monitoring.")

    try:
        publish_telemetry(bat_data, sol_data)

        telemetry_failures = 0

        print("[MQTT] Telemetry published successfully.")

    except Exception as error:

        telemetry_failures += 1

        print("[MQTT] Telemetry failed:", error)

        print(
            "[MQTT] Consecutive failures:",
            telemetry_failures
        )

        if telemetry_failures >= MAX_TELEMETRY_FAILURES:

            print("[MQTT] Reconnection required.")

            connection_lost = True

PROXIMITY_RETRY_MS = 5000

last_proximity_attempt = None


def poll_proximity():

    global last_proximity_attempt

    data = wheel_monitor.get_pending_event()

    # No completed lubrication cycle.
    if data is None:
        return

    now = time.ticks_ms()

    if last_proximity_attempt is not None:

        if time.ticks_diff(
            now,
            last_proximity_attempt
        ) < PROXIMITY_RETRY_MS:

            return

    try:

        publish_proximity(data)

        # Remove the event only after successful publishing.
        wheel_monitor.confirm_published()

        last_proximity_attempt = None

    except Exception as error:

        last_proximity_attempt = time.ticks_ms()

        print(
            "[PROXIMITY] Publish failed:",
            error
        )

MOTOR_HEALTH_RETRY_MS = 5000

last_motor_health_attempt = None


def poll_motor_health_publish():

    global last_motor_health_attempt
    global connection_lost

    data = motor_health_monitor.get_pending_result()

    if data is None:
        return

    now = time.ticks_ms()

    if last_motor_health_attempt is not None:

        if time.ticks_diff(
            now,
            last_motor_health_attempt
        ) < MOTOR_HEALTH_RETRY_MS:

            return

    try:

        publish_motor_health(data)

        motor_health_monitor.confirm_published(
            data["eventId"]
        )

        last_motor_health_attempt = None

    except Exception as error:
    
        last_motor_health_attempt = time.ticks_ms()
    
        print(
            "[MOTOR HEALTH] Publish failed:",
            error
        )
    
        # Request MQTT recovery before sending more messages.
        connection_lost = True
# -------------------- AUTOMATIC STARTUP ---------------------

print("\nPico booted.")
print("Waiting for A7670C modem...")

time.sleep(8)
wheel_monitor = WheelCounter(
    motor_pin=led,
    threshold=wheel_count,
    duration=lubricant_duration
)

motor_health_monitor = MotorHealthMonitor(
    read_current=lambda: read_current_amps(
        i2c_bat,
        BAT_ADDR
    ),
    get_motor_snapshot=wheel_monitor.get_motor_snapshot
)

print("[MOTOR HEALTH] Monitoring initialized")

print("[PROXIMITY] Threshold:", wheel_monitor.threshold)

last_debug_count = -1

def debug_wheel_count():

    global last_debug_count

    count = wheel_monitor.wheel_count

    if count != last_debug_count:

        print(
            "[PROXIMITY] Wheel count:",
            count,
            "/",
            wheel_monitor.threshold
        )

        last_debug_count = count
        
reconnect_attempts = 0
reconnect_delay = RECONNECT_INITIAL_DELAY

while True:

    try:

        connection_lost = False
        rx_buffer = b""
        urc_tail = b""

        print("\n========== MQTT SETUP ==========")

        if reconnect_attempts >= MAX_MQTT_RECONNECT_FAILURES:

            recover_cellular_network()

            reconnect_attempts = 0

        connect_to_broker()

        if connection_lost:
            raise RuntimeError("MQTT lost during setup")

        last_telemetry_ms = None
        telemetry_failures = 0
        last_proximity_attempt = None
        last_proximity_publish = None
        last_proximity_signature = None

        print("[SYSTEM] Device operational.")

        connected_since = time.ticks_ms()

        while True:
            
            poll_motor_health()
            
            debug_wheel_count()
            
            poll_mqtt()

            if connection_lost:
                raise RuntimeError("MQTT connection lost")

            poll_telemetry()

            if connection_lost:
                raise RuntimeError("MQTT telemetry failure")

            poll_proximity()
            
            if connection_lost:
                raise RuntimeError("MQTT connection lost")

            poll_motor_health_publish()
            
            if connection_lost:
                raise RuntimeError("MQTT connection lost")
            
            # Reset retry counters only after five minutes
            # of stable operation.
            if time.ticks_diff(
                time.ticks_ms(), connected_since
            ) >= 300000:

                reconnect_attempts = 0
                reconnect_delay = RECONNECT_INITIAL_DELAY

            time.sleep_ms(20)
            
    except KeyboardInterrupt:
        wheel_monitor.shutdown()
        raise

    except Exception as error:

        reconnect_attempts += 1

        print("\n========== CONNECTION ERROR ==========")

        print("[ERROR]", error)

        print("[RECOVERY] Attempt:", reconnect_attempts)

        print(
            "[RECOVERY] Retrying in",
            reconnect_delay,
            "seconds"
        )

        monitored_sleep_ms(reconnect_delay * 1000)

        reconnect_delay = min(
            reconnect_delay * 2,
            RECONNECT_MAX_DELAY
        )