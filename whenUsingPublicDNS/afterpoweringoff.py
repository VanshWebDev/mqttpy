MicroPython v1.29.0 on 2026-08-24; Raspberry Pi Pico with RP2040

Type "help()" for more information.

>>> from machine import UART, Pin
import time

modem = UART(
    0,
    baudrate=115200,
    tx=Pin(0),
    rx=Pin(1),
    timeout=1000
)

time.sleep(1)

while modem.any():
    modem.read()

modem.write(b"AT\r\n")
time.sleep(1)

while modem.any():
    print(modem.read())
4
b'AT\r\r\nOK\r\n'
>>> modem.write(b'AT+CMQTTSTART\r\n')
time.sleep(2)

while modem.any():
    print(modem.read())
15
b'AT+CMQTTSTART\r\r\nOK\r\n\r\n+CMQTTSTART: 0\r\n'
>>> modem.write(b'AT+CMQTTACCQ=0,"TBLS00001",1\r\n')
Traceback (most recent call last):
  File "<stdin>", line 8
SyntaxError: invalid syntax
>>> modem.write(b'AT+CMQTTSTART\r\n')
time.sleep(2)

while modem.any():
    print(modem.read())
15
b'\r\n+MSTK: 11, "D03781030140038202818205003501033902058E4707064A494F4E45540D000D003C030271F53E115724050200086001000049004400080240"\r\n\r\n+MSTK: 11, "D04C810301430182028121B641160301003C0100003803034ABC3E4FD4999E1DE9939B32A2923352699A174DADD1F805CDBC5E287F3F9EB200000A008C008B002C00AE00B001000'
>>> modem.write(b'AT+CMQTTACCQ=0,"TBLS00001",1\r\n')
------------------------------------------------------------------------------------

time.sleep(1)

while modem.any():
    print(modem.read())
Traceback (most recent call last):
  File "<stdin>", line 2
SyntaxError: invalid syntax
>>> modem.write(b'AT+CMQTTACCQ=0,"TBLS00001",1\r\n')
------------------------------------------------------------------------------------

time.sleep(1)

while modem.any():
    print(modem.read())
Traceback (most recent call last):
  File "<stdin>", line 2
SyntaxError: invalid syntax
>>> modem.write(b'AT+CMQTTACCQ=0,"TBLS00001",1\r\n')

time.sleep(1)

while modem.any():
    print(modem.read())
30
b'AT+CMQTTACCQ=0,"TBLS00001",1\r\r\nERROR\r\n'
>>> from machine import UART, Pin
import time
modem = UART(0, baudrate=115200, tx=Pin(0), rx=Pin(1), timeout=1000)

modem.write(b"AT\r\n")
print(modem.read())

4
b'AT\r\r\nOK\r\n'
>>> modem.write(b'AT+CMQTTSTART\r\n')
time.sleep(3)

while modem.any():
    print(modem.read())
15
b'AT+CMQTTSTART\r\r\nERROR\r\n'
>>> modem.write(b'AT+CMQTTACCQ=0,"TBLS00001",1\r\n')
time.sleep(2)

while modem.any():
    print(modem.read())
30
b'AT+CMQTTACCQ=0,"TBLS00001",1\r\r\nERROR\r\n'
>>> import time

broker = "ec2-43-204-87-61.ap-south-1.compute.amazonaws.com"
mqtt_password = "TBLS@2#"

cmd = (
    f'AT+CMQTTCONNECT=0,"tcp://{broker}:8883",'
    f'60,1,"pico001","{mqtt_password}"\r\n'
)

while modem.any():
    modem.read()

modem.write(cmd.encode())

start = time.ticks_ms()
response = b""

while time.ticks_diff(time.ticks_ms(), start) < 120000:
    if modem.any():
        chunk = modem.read()
        if chunk:
            response += chunk

            if (
                b"+CMQTTCONNECT:" in response
                or b"+CME ERROR:" in response
            ):
                break

    time.sleep_ms(50)

print(response.decode("utf-8", "replace"))
107
AT+CMQTTCONNECT=0,"tcp://ec2-43-204-87-61.ap-south-1.compute.amazonaws.com:8883",60,1,"pico001","TBLS@2#"
OK

+CMQTTCONNECT: 0,0

>>> # then subscribe to the topic 
import time

while modem.any():
    modem.read()

modem.write(b"AT+CMQTTSUBTOPIC=0,24,2\r\n")

start = time.ticks_ms()
response = b""

while time.ticks_diff(time.ticks_ms(), start) < 10000:
    if modem.any():
        chunk = modem.read()
        if chunk:
            response += chunk

            if b">" in response:
                break

    time.sleep_ms(50)

print(response.decode("utf-8", "replace"))
25
AT+CMQTTSUBTOPIC=0,24,2
>
>>> # send exact topic bytes
import time

topic = b"tb/TBLS00001/led/command"
print("Topic length:", len(topic))

modem.write(topic)

time.sleep(2)

response = b""
while modem.any():
    data = modem.read()
    if data:
        response += data

print(response.decode("utf-8", "replace"))
Topic length: 24
24

OK

>>> 
import time

while modem.any():
    modem.read()

modem.write(b"AT+CMQTTSUB=0,0\r\n")

start = time.ticks_ms()
response = b""

while time.ticks_diff(time.ticks_ms(), start) < 15000:
    if modem.any():
        chunk = modem.read()
        if chunk:
            response += chunk

            if (
                b"+CMQTTSUB:" in response
                or b"+CME ERROR:" in response
            ):
                break

    time.sleep_ms(50)

print(response.decode("utf-8", "replace"))
17
AT+CMQTTSUB=0,0
OK

+CMQTTSUB: 0,0

>>> import time
from machine import Pin

# External LED connected to GP15 through a resistor.
led = Pin(15, Pin.OUT, value=0)

# Buffer incoming UART data. MQTT notifications can arrive
# in multiple UART reads.
rx_buffer = b""

print("TBLS LED controller running.")
print("Waiting for MQTT commands...")

while True:
    if modem.any():
        chunk = modem.read()

        if chunk:
            rx_buffer += chunk

            # Ignore spaces and line breaks when matching JSON.
            compact = (
                rx_buffer
                .replace(b" ", b"")
                .replace(b"\r", b"")
                .replace(b"\n", b"")
            )

            if b'"command":"LED_ON"' in compact:
                led.value(1)
                print("LED ON: MQTT command received.")
                rx_buffer = b""

            elif b'"command":"LED_OFF"' in compact:
                led.value(0)
                print("LED OFF: MQTT command received.")
                rx_buffer = b""

            # Prevent unrelated modem notifications from
            # allowing the buffer to grow indefinitely.
            elif len(rx_buffer) > 1024:
                rx_buffer = rx_buffer[-256:]

    time.sleep_ms(20)
TBLS LED controller running.
Waiting for MQTT commands...
LED OFF: MQTT command received.
LED OFF: MQTT command received.
LED ON: MQTT command received.

