>>> modem.write(b'AT+CMQTTSTART\r\n')
time.sleep(2)

while modem.any():
    print(modem.read())
15
b'AT+CMQTTSTART\r\r\nOK\r\n\r\n+CMQTTSTART: 0\r\n'
>>> modem.write(b'AT+CMQTTACCQ=0,"TBLS00001",1\r\n')
------------------------------------------------------------------------------------

time.sleep(1)

while modem.any():
    print(modem.read())
30
b'AT+CMQTTACCQ=0,"TBLS00001",1\r\r\nOK\r\n'
>>> modem.write(b'AT+CMQTTSSLCFG=0,0\r\n')
------------------------------------------------------------------------------------

time.sleep(1)

while modem.any():
    print(modem.read())
20
b'AT+CMQTTSSLCFG=0,0\r\r\nOK\r\n'
>>> modem.write(b'AT+CMQTTCONNECT=0,"tcp://43.204.87.61:8883",60,1,"pico001","TBLS@2#"\r\n')
------------------------------------------------------------------------------------

time.sleep(5)

while modem.any():
    print(modem.read())
70
b'AT+CMQTTCONNECT=0,"tcp://43.204.87.61:8883",60,1,"pico001","TBLS@2#"\r\r\nOK\r\n\r\n+CMQTTCONNECT: 0,0\r\n'
>>> modem.write(b'AT+CMQTTSUB=0,24,1\r\n')
------------------------------------------------------------------------------------

time.sleep(1)

while modem.any():
    print(modem.read())
20
b'AT+CMQTTSUB=0,24,1\r\r\n>'
>>> modem.write(b'tb/TBLS00001/led/command')
------------------------------------------------------------------------------------

time.sleep(1)

while modem.any():
    print(modem.read())
24
b'\r\nOK\r\n\r\n+CMQTTSUB: 0,0\r\n'
------------------------------------------------------------------------------------

    >>> from machine import UART, Pin
    import time


    modem = UART(
        0,
        baudrate=115200,
        tx=Pin(0),
        rx=Pin(1),
        timeout=1000
    )


    led = Pin(15, Pin.OUT)
    led.value(0)


    def handle_mqtt_message(data):

        text = data.decode("utf-8", "ignore")

        print("\n========== MQTT DATA ==========")
        print(text)
        print("================================")

        if '{"command":"LED_ON"}' in text:
            led.value(1)
            print("LED -> ON")

        elif '{"command":"LED_OFF"}' in text:
            led.value(0)
            print("LED -> OFF")


    print("Pico MQTT LED Controller Started")

    while True:

        if modem.any():

            data = modem.read()

            if data:
                handle_mqtt_message(data)

        time.sleep(0.1)

# Pico MQTT LED Controller Started

# ========== MQTT DATA ==========

# +CMQTTRXSTART: 0,24,20
# +CMQTTRXTOPIC: 0,24
# tb/TBLS00001/led/command
# +CMQTTRXPAYLOAD: 0,20
# {"command":"LED_ON"}
# +CMQTTRXEND: 0

# ================================
# LED -> ON

# ========== MQTT DATA ==========

# +CMQTTRXSTART: 0,24,21
# +CMQTTRXTOPIC: 0,24
# tb/TBLS00001/led/command
# +CMQTTRXPAYLOAD: 0,21
# {"command":"LED_Off"}
# +CMQTTRXEND: 0

# ================================

# ========== MQTT DATA ==========

# +CMQTTRXSTART: 0,24,21
# +CMQTTRXTOPIC: 0,24
# tb/TBLS00001/led/command
# +CMQTTRXPAYLOAD: 0,21
# {"command":"LED_OFF"}
# +CMQTTRXEND: 0

# ================================
# LED -> OFF