import time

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
127
AT+CMQTTCONNECT=0,"tcp://ec2-43-204-87-61.ap-south-1.compute.amazonaws.com:8883",60,1,"pico001","YOUR_EXISTING_MQTT_PASSWORD"
+CMQTTCONNECT: 0,31

ERROR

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
b'\r\n+MSTK: 11, "D03781030140038202818205003501033902058E4707064A494F4E45540D000D003C030271F53E115724050200086001000049004400080240"\r\n\r\n+MSTK: 11, "D04C810301430182028121B641160301003C010000380303200BC0DC86BF69D81E522B3D01F7D3692E13C9A78B58299925403621009732CF00000A008C008B002C00AE00B001000'
107
AT+CMQTTCONNECT=0,"tcp://ec2-43-204-87-61.ap-south-1.compute.amazonaws.com:8883",60,1,"pico001","TBLS@2#"
OK

+CMQTTCONNECT: 0,0

>>> 



# then subscribe to the topic 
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






# send exact topic bytes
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




#subscribe to the topic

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