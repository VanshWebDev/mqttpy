import time

# Clear any old modem responses
while modem.any():
    modem.read()

# Send the command
modem.write(b'AT+CMQTTACCQ?\r\n')

# Read and print the response
start = time.ticks_ms()

while time.ticks_diff(time.ticks_ms(), start) < 3000:
    if modem.any():
        response = modem.read()
        if response:
            print(response.decode("utf-8", "replace"), end="")
    time.sleep_ms(50)

print("\nDone")
b'\r\n*ATREADY: 1\r\n\r\n+MSTK: 11, "D00D8103010500820281829902090A"\r\n\r\n+CPIN: READY\r\n\r\n+MSTK: 14\r\n\r\n+CGEV: EPS PDN ACT 1\r\n\r\n+CGEV: ME PDN ACT 8,1\r\n\r\nSMS DONE\r\n'
15
AT+CMQTTACCQ?
+CMQTTACCQ: 0,"",0
+CMQTTACCQ: 1,"",0

OK

Done
>>> import time

while modem.any():
    modem.read()

modem.write(b"AT+CMQTTSTART\r\n")

start = time.ticks_ms()
response = b""

while time.ticks_diff(time.ticks_ms(), start) < 5000:
    if modem.any():
        data = modem.read()
        if data:
            response += data
    time.sleep_ms(50)

print(response.decode("utf-8", "replace"))
b'\r\nPB DONE\r\n'
15
AT+CMQTTSTART
OK

+CMQTTSTART: 0

>>> while modem.any():
    modem.read()

modem.write(b'AT+CMQTTACCQ=0,"pico001",1\r\n')

start = time.ticks_ms()
response = b""

while time.ticks_diff(time.ticks_ms(), start) < 3000:
    if modem.any():
        data = modem.read()
        if data:
            response += data
    time.sleep_ms(50)

print(response.decode("utf-8", "replace"))

28
AT+CMQTTACCQ=0,"pico001",1
OK

>>> while modem.any():
    modem.read()

modem.write(b"AT+CMQTTACCQ?\r\n")

time.sleep_ms(500)

if modem.any():
    print(modem.read().decode("utf-8", "replace"))
    
15
AT+CMQTTACCQ?
+CMQTTACCQ: 0,"pico001",1
+CMQTTACCQ: 1,"",0

OK

>>> while modem.any():
    modem.read()

modem.write(b"AT+CMQTTSSLCFG=0,0\r\n")

start = time.ticks_ms()
response = b""

while time.ticks_diff(time.ticks_ms(), start) < 3000:
    if modem.any():
        data = modem.read()
        if data:
            response += data
    time.sleep_ms(50)

print(response.decode("utf-8", "replace"))

20
AT+CMQTTSSLCFG=0,0
OK

>>> import time

# Clear previous modem responses
while modem.any():
    modem.read()

command = (
    f'AT+CMQTTCONNECT=0,"tcp://ec2-43-204-87-61.ap-south-1.compute.amazonaws.com:8883",'
    f'60,1,"pico001","TBLS@2#"\r\n'
)

print("Connecting to AWS MQTT broker...")

modem.write(command.encode())

start = time.ticks_ms()
response = b""

while time.ticks_diff(time.ticks_ms(), start) < 120000:
    if modem.any():
        chunk = modem.read()

        if chunk:
            response += chunk

            # Wait for the final MQTT connection result.
            if b"+CMQTTCONNECT: 0," in response:
                break

    time.sleep_ms(50)

output = response.decode("utf-8", "replace")
output = output.replace("TBLS@2#", "<redacted>")
print(output)
b'\r\n+MSTK: 11, "D03781030140038202818205003501033902058E4707064A494F4E45540D000D003C030271F53E115724050200086001000049004400080240"\r\n\r\n+MSTK: 11, "D04C810301430182028121B641160301003C01000038030342769C1DFF729AF3D099919CD56AAC88C1F8440F56D04AFC0930578981756B7500000A008C008B002C00AE00B001000'
Connecting to AWS MQTT broker...
107
AT+CMQTTCONNECT=0,"tcp://ec2-43-204-87-61.ap-south-1.compute.amazonaws.com:8883",60,1,"pico001","<redacted>"
OK

+CMQTTCONNECT: 0,0

>>> import time

topic = "tb/TBLS00001/led/command"


def read_response(timeout_ms=5000, stop_markers=None):
    start = time.ticks_ms()
    response = b""

    while time.ticks_diff(time.ticks_ms(), start) < timeout_ms:
        if modem.any():
            chunk = modem.read()

            if chunk:
                response += chunk

                if stop_markers and any(
                    marker in response for marker in stop_markers
                ):
                    break

        time.sleep_ms(50)

    return response


# Step 1: Ask the modem to accept the subscription topic.
while modem.any():
    modem.read()

cmd = f"AT+CMQTTSUBTOPIC=0,{len(topic)},1\r\n"
modem.write(cmd.encode())

response = read_response(
    5000, [b">", b"ERROR"]
)
print(response.decode("utf-8", "replace"))

# Step 2: Send the topic only after the modem shows its prompt.
if b">" in response:
    modem.write(topic.encode())

    response = read_response(
        5000, [b"OK", b"ERROR"]
    )
    print(response.decode("utf-8", "replace"))

    # Step 3: Subscribe after topic input succeeds.
    if b"OK" in response and b"ERROR" not in response:
        while modem.any():
            modem.read()

        modem.write(b"AT+CMQTTSUB=0\r\n")

        response = read_response(
            10000, [b"+CMQTTSUB: 0,0", b"ERROR"]
        )
        print(response.decode("utf-8", "replace"))
else:
    print("Topic input failed. Do not continue yet.")
25
AT+CMQTTSUBTOPIC=0,24,1
>
24

OK

15
AT+CMQTTSUB=0
OK

+CMQTTSUB: 0,0

>>> import time
import json
from machine import Pin

# For the Pico's onboard LED.
# If you're using an external LED, use the GPIO pin
# from your existing working LED test instead.
led = Pin(15, Pin.OUT)
led.value(0)

COMMAND_TOPIC = "tb/TBLS00001/led/command"

rx_buffer = b""
current_topic = ""
expecting_topic = False
expecting_payload = False


def process_line(raw_line):
    global current_topic
    global expecting_topic
    global expecting_payload

    line = raw_line.strip()

    if not line:
        return

    # A new MQTT message is starting.
    if line.startswith(b"+CMQTTRXSTART:"):
        current_topic = ""
        expecting_topic = False
        expecting_payload = False
        return

    # The topic follows this notification on the next line.
    if line.startswith(b"+CMQTTRXTOPIC:"):
        expecting_topic = True
        return

    if expecting_topic:
        current_topic = line.decode("utf-8", "replace")
        expecting_topic = False
        return

    # The JSON payload follows this notification.
    if line.startswith(b"+CMQTTRXPAYLOAD:"):
        expecting_payload = True
        return

    if expecting_payload:
        expecting_payload = False

        if current_topic != COMMAND_TOPIC:
            print("Ignored unexpected topic:", current_topic)
            return

        try:
            payload = json.loads(
                line.decode("utf-8", "replace")
            )

            command = payload.get("command")

            if command == "LED_ON":
                led.value(1)
                print("LED switched ON")

            elif command == "LED_OFF":
                led.value(0)
                print("LED switched OFF")

            else:
                print("Unknown command:", command)

        except Exception as error:
            print("Payload processing error:", error)


print("Listening for TBLS commands...")

try:
    while True:
        if modem.any():
            data = modem.read()

            if data:
                rx_buffer += data

                # Keep incomplete lines until more bytes arrive.
                while b"\n" in rx_buffer:
                    raw_line, rx_buffer = rx_buffer.split(
                        b"\n", 1
                    )
                    process_line(raw_line)

        time.sleep_ms(10)

except KeyboardInterrupt:
    print("Listener stopped.")
Listening for TBLS commands...
LED switched ON
LED switched OFF
LED switched ON
LED switched OFF
LED switched ON
LED switched OFF