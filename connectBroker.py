# 1 step
from machine import UART, Pin
import time
modem = UART(0, baudrate=115200, tx=Pin(0), rx=Pin(1), timeout=1000)

modem.write(b"AT\r\n")
print(modem.read())


# 2 step
modem.write(b'AT+CMQTTSTART\r\n')
time.sleep(3)

while modem.any():
    print(modem.read())
    
    
# 3 step
modem.write(b'AT+CMQTTACCQ=0,"TBLS00001",1\r\n')
time.sleep(2)

while modem.any():
    print(modem.read())
    
    

# 4 step
modem.write(b'AT+CMQTTSSLCFG=0,0\r\n')
time.sleep(2)

while modem.any():
    print(modem.read())
    
    

# 5 step
modem.write(b'AT+CMQTTCONNECT=0,"tcp://43.204.87.61:8883",60,1,"pico001","TBLS@2#"\r\n')
time.sleep(10)

while modem.any():
    print(modem.read())
    
    
# 6 step
modem.write(b'AT+CMQTTSUBTOPIC=0,24,2\r\n')
time.sleep(2)

while modem.any():
    print(modem.read())
    
    
#e 7 step
    modem.write(b'tb/TBLS00001/led/command')
    time.sleep(2)

    while modem.any():
        print(modem.read())
    
    
# 8 step 
modem.write(b'AT+CMQTTSUB=0,0\r\n')
time.sleep(3)

while modem.any():
    print(modem.read())