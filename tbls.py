from lcd_api import LcdApi
from pico_i2c_lcd import I2cLcd
from machine import Pin,I2C,Timer,WDT
import time,sys,uos,ubinascii,machine

ID = machine.unique_id()
cpuserial1 = ubinascii.hexlify(ID).decode('utf-8')
print(cpuserial1)

I2C_ADDR = 0x27
I2C_NUM_ROWS = 2
I2C_NUM_COLS = 16
wdt = WDT(timeout=8300)

BOARD_CONFIGS = (
    {
        "name": "pi_pico",
        "serial": "e660c0d1c7511d2f",
        "i2c_id": 0,
        "sda": 20,
        "scl": 21,
        "button_up": 9,
        "button_dn": 10,
        "button_menu": 13,
        "button_enter": 14,
        "button_test": 22,
        "sensor": 18,
        "sensor1": 19,
        "relay": 17,
        "led": 25,
    },
    {
        "name": "waveshare_rp2040",
        "serial": "e6632891e3633e28",
        "i2c_id": 1,
        "sda": 26,
        "scl": 27,
        "button_up": 15,
        "button_dn": 14,
        "button_menu": 13,
        "button_enter": 12,
        "button_test": 8,
        "sensor": 11,
        "sensor1": 10,
        "relay": 0,
        "led": 16,
    },
)

def init_board():
    for cfg in BOARD_CONFIGS:
        try:
            probe_i2c = I2C(
                cfg["i2c_id"],
                sda=machine.Pin(cfg["sda"]),
                scl=machine.Pin(cfg["scl"]),
                freq=400000,
            )
            if I2C_ADDR in probe_i2c.scan():
                print("Board profile:", cfg["name"])
                return cfg, probe_i2c
        except Exception as e:
            print("Board probe failed:", cfg["name"], e)

    fallback = BOARD_CONFIGS[0]
    print("Board profile: fallback", fallback["name"])
    fallback_i2c = I2C(
        fallback["i2c_id"],
        sda=machine.Pin(fallback["sda"]),
        scl=machine.Pin(fallback["scl"]),
        freq=400000,
    )
    return fallback, fallback_i2c

BOARD_CFG, i2c = init_board()
AUTHORIZED_SERIALS = tuple(cfg["serial"] for cfg in BOARD_CONFIGS)

lcd = I2cLcd(i2c, I2C_ADDR, I2C_NUM_ROWS, I2C_NUM_COLS)    
Button_Up = Pin(BOARD_CFG["button_up"], Pin.IN, Pin.PULL_UP)
Button_Dn = Pin(BOARD_CFG["button_dn"], Pin.IN, Pin.PULL_UP)
Button_Menu = Pin(BOARD_CFG["button_menu"], Pin.IN, Pin.PULL_UP)
Button_Enter = Pin(BOARD_CFG["button_enter"], Pin.IN, Pin.PULL_UP)
Button_Test = Pin(BOARD_CFG["button_test"], Pin.IN, Pin.PULL_UP)
sensor = Pin(BOARD_CFG["sensor"], Pin.IN, pull=Pin.PULL_UP)
sensor1 = Pin(BOARD_CFG["sensor1"], Pin.IN, pull=Pin.PULL_UP)
Relay = Pin(BOARD_CFG["relay"], Pin.OUT)
Relay.off()
LEDSYS = Pin(BOARD_CFG["led"], Pin.OUT)
isShowingMenu = 0
count = 1
sensorA = 0
sensorB = False
menu = 0
flag = 0
seconds1 = 0
seconds2 = 0
seconds3 = 0
# --- ADD THESE LINES FOR TIMEOUT ---
last_activity_time = time.ticks_ms()
BACKLIGHT_TIMEOUT_MS = 60000 # 60 seconds
is_backlight_on = True
# -----------------------------------
lcd.clear()
lcd.putstr("WELCOME TO TBLS\n LAKSHMI MEERUT") 
time.sleep(2)  

def toggleMenu(Pin):
    global isShowingMenu
    if (isShowingMenu == 0):
        isShowingMenu = 1
    else:
        isShowingMenu = 0

# def buttons() :
#     global count,menu,flag,wheels_count,Button_Menu,sensor,sensor1,sensorA
#     while True :
#         if sensor.value() == 1 and flag == 0:
#             print("sensor activate" + str(count) + " " + str(wheels_count))
#             count = count + 1
#             flag = 1
#         if sensor.value() == 0 :
#             flag = 0
#         if Button_Menu.value() == 0 and menu == 0:
#             print("menu pressed")
#             menu = 1
#             toggleMenu(Pin)

def sensor_act(pin) :
    global count,menu,flag,wheels_count,Button_Menu,sensor,sensorA,sensorB,seconds1,seconds2,seconds3,activate_duration,deactivate_duration
    # seconds1 = time.ticks_ms()
    #ttt = abs(seconds2 - seconds1)
    #  print("ttt : " + str(ttt))
    if (menu == 0):
        count = count + 1
    print("sensor activate  A   " + str(count) + " " + str(wheels_count))
    
sensor.irq(trigger=machine.Pin.IRQ_RISING, handler=sensor_act)

# def sensor_act1(pin) :
#     global count,menu,flag,wheels_count,Button_Menu,sensor1,sensorA,sensorB,seconds1,seconds2,seconds3,activate_duration,deactivate_duration
#     tt = seconds2 - seconds1
#     print("tt : " + str(tt))
#     if (int(tt) > int(activate_duration)):
#          sensorB = True
#          print("sensor activate B ")
#          seconds3 = time.time()

# sensor1.irq(trigger=machine.Pin.IRQ_RISING, handler=sensor_act1)

# def button_act(pin) :
#     #print("menu pressed")
#     global isShowingMenu,menu
#     menu = 1
#     if (isShowingMenu == 0):
#         isShowingMenu = 1
#     else:
#         isShowingMenu = 0

def getStrictString(string, reqLen):
    actLen = len(string)
    reqString = string
    if (reqLen - actLen == 3):
        reqString = '000' + reqString
    elif (reqLen - actLen == 2):
        reqString = '00' + reqString
    elif (reqLen - actLen == 1):
        reqString = '0' + reqString
    return reqString

def getStrictString1(string):
    actLen = len(string)
    reqString = string
    if (actLen == 3):
        reqString = reqString + "0"
    else :
        reqString = reqString
    return reqString

def getStrictString3(string,reqLen):
    actLen = len(string)
    reqString = string
    if (reqLen - actLen == 3):
        reqString = '000' + reqString
    elif (reqLen - actLen == 2):
        reqString = '00' + reqString
    elif (reqLen - actLen == 1):
        reqString = '0' + reqString
    return reqString

def save_to_file(filename, value):
    print(f"Saving {value} to {filename}")
    try:
        with open(filename, "w") as f:
            f.write(str(value))
            f.flush()
    except Exception as e:
        print("Error saving file:", e)
        lcd.clear()
        lcd.putstr(f"Error: {filename}")
        time.sleep(2)

def startTracker():
    global isShowingMenu,count,menu,wheels_count,Button_Menu,Button_Test,sensor,sensor1,sensorA,sensorB,seconds1,seconds2,deactivate_duration,activate_duration,conversion1,conversion_factor,sensor_temp
    try:
        file = open("wheels.txt")
        wheels_count = file.read()
        file.close()
        file1 = open("pump.txt")
        pump_duration = file1.read()
        file1.close()
        file2= open("deactivate.txt")
        deactivate_duration = file2.read()
        file2.close()
        file3= open("activate.txt")
        activate_duration = file3.read()
        file3.close()
        file4= open("test.txt")
        test_duration = file4.read()
        file4.close()
        print("wheels count : " + wheels_count + " pump duration:" + pump_duration  + " deactivate duration:" + deactivate_duration  + " active duration:" + activate_duration)
    except Exception as e:
        Relay.off()
        print(e)
        lcd.clear()
        lcd.putstr("Contact Support")
        print("error in reading file")
    Relay.off()
    lcd.clear()
    seconds2 = time.ticks_ms()
    while True:
        wdt.feed()
        seconds1 = time.ticks_ms()
        # if sensor.value() == 1 and menu == 0:
        #     tt = abs(seconds2-seconds1)
        #     print("time diff : ", tt)
        #     seconds2 = seconds1
        #     if abs(tt) > int(deactivate_duration):
        #         print("sensor activate" + str(count) + " " + str(wheels_count))
        #         count = count + 1
        global last_activity_time, is_backlight_on
        if Button_Menu.value() == 0 or Button_Test.value() == 0 or Button_Up.value() == 0 or Button_Dn.value() == 0 or Button_Enter.value() == 0:
            last_activity_time = time.ticks_ms()
            if not is_backlight_on:
                lcd.backlight_on()
                is_backlight_on = True
                time.sleep(0.2) # Prevent the wake-up press from triggering a menu action
                continue 

        # Turn off backlight if timeout is reached
        if is_backlight_on and time.ticks_diff(time.ticks_ms(), last_activity_time) > BACKLIGHT_TIMEOUT_MS:
            lcd.backlight_off()
            is_backlight_on = False
        # -------------------------------
        if Button_Menu.value() == 0 and menu == 0:
            print("menu pressed")
            menu = 1
            toggleMenu(Pin)
        if Button_Test.value() == 0 and menu == 0:
            menu = 1
            lcd.clear()
            lcd.putstr("TEST PUMP")
            Relay.on()
            time.sleep(float(test_duration))
            Relay.off()
            menu = 0
            lcd.clear()
        if(isShowingMenu == 0):
            try:
                reading = 4
                pD = ("Pump : " + str(getStrictString1(str(pump_duration))) + " sec")
                wC = ("Wheels:" + str(getStrictString(str(int(wheels_count)-int(count)),3)) + " V:" + str(getStrictString(str(int(reading)),2)))
                lcd.move_to(0,0)
                lcd.putstr(pD)
                lcd.move_to(0,1)
                lcd.putstr(wC)
                Relay.off()
                if (int(wheels_count) <= int(count)) :
                    print("############")
                    lcd.clear()
                    menu = 1
                    count = 0
                    sensorA = 0
                    print("@@@@@@@@@@@@")
                    lcd.move_to(0,0)
                    lcd.putstr("Pump Started")
                    Relay.on()
                    time.sleep(float(pump_duration))
                    menu = 0
                    Relay.off()
                    lcd.clear()
            except Exception as e:
                print(e)
                lcd.clear()
                Relay.off()
                lcd.putstr("Contact Support")

        else:
            Relay.off()
            lcd.clear()
            print('Wheels setting')
            lcd.move_to(0,0)
            lcd.putstr('SET Wheels Frq :')
            while 1:
                wdt.feed()
                lcd.move_to(0,1)
                wheels_count = str(wheels_count)
                lcd.putstr(str(getStrictString(str(wheels_count),3)))
                if Button_Up.value() == 0:
                    wheels_count = int(wheels_count)
                    if wheels_count <= 99 :
                        wheels_count = wheels_count + 1
                        time.sleep(0.10)
                if Button_Dn.value() == 0:
                    wheels_count = int(wheels_count)
                    if wheels_count >= 2 :
                        wheels_count = wheels_count - 1
                        time.sleep(0.10)
                if Button_Enter.value() == 0:
                    try:
                        print("enter pressed")
                        menu = 0
                        lcd.clear()
                        lcd.move_to(0,0)
                        lcd.putstr("Saved")
                        time.sleep(1)
                        break
                    except Exception as e:
                        print(e)
                        lcd.clear()
                        lcd.putstr("Contact Support")
                        print("error in reading file")

            lcd.clear()
            print('pump setting')
            lcd.move_to(0,0)
            lcd.putstr("Time Duration:")

            while 1:
                wdt.feed()
                lcd.move_to(0,1)
                pump_duration = str(pump_duration)
                lcd.putstr(str(getStrictString1(str(pump_duration))))
                if Button_Up.value() == 0:
                    pump_duration = float(pump_duration)
                    if pump_duration <= 6.95 :
                        pump_duration = round(pump_duration + 0.05, 2)
                        time.sleep(0.10)
                if Button_Dn.value() == 0:
                    pump_duration = float(pump_duration)
                    if pump_duration >= 0.05 :
                        pump_duration = round(pump_duration - 0.05, 2)
                        time.sleep(0.10)
                if Button_Enter.value() == 0:
                    print("enter pressed")
                    lcd.clear()
                    lcd.putstr("Saved")
                    menu = 0
                    time.sleep(1)
                    break
            lcd.clear()
            print('deactive time setting')
            lcd.move_to(0,0)
            lcd.putstr("Deactive Period:")

            while 1:
                wdt.feed()
                lcd.move_to(0,1)
                deactivate_duration = str(deactivate_duration)
                lcd.putstr(str(getStrictString3(str(deactivate_duration),4)))
                if Button_Up.value() == 0:
                    deactivate_duration = int(deactivate_duration)
                    print(deactivate_duration)
                    if int(deactivate_duration) < int(1800) :
                        deactivate_duration = deactivate_duration + 1
                        time.sleep(0.10)
                if Button_Dn.value() == 0:
                    deactivate_duration = int(deactivate_duration)
                    if deactivate_duration >= 1 :
                        deactivate_duration = deactivate_duration - 1
                        time.sleep(0.10)
                if Button_Enter.value() == 0:
                    print("enter pressed")
                    lcd.clear()
                    lcd.putstr("Saved")
                    menu = 0
                    time.sleep(1)
                    break

            lcd.clear()
            print('active time setting')
            lcd.move_to(0,0)
            lcd.putstr("Active Period:")

            while 1:
                wdt.feed()
                lcd.move_to(0,1)
                activate_duration = str(activate_duration)
                #lcd.putstr((str(activate_duration)))
                lcd.putstr(str(getStrictString3(str(activate_duration),4)))
                if Button_Up.value() == 0:
                    activate_duration = int(activate_duration)
                    if int(activate_duration) <= int(1800) :
                        activate_duration = activate_duration + 1
                        time.sleep(0.10)
                if Button_Dn.value() == 0:
                    activate_duration = int(activate_duration)
                    if activate_duration >= 1 :
                        activate_duration = activate_duration - 1
                        time.sleep(0.10)
                if Button_Enter.value() == 0:
                    print("enter pressed")
                    lcd.clear()
                    lcd.putstr("Saved")
                    menu = 0
                    time.sleep(1)
                    break

            
            lcd.clear()
            print('active TEST setting')
            lcd.move_to(0,0)
            lcd.putstr("TEST Period:")

            while 1:
                wdt.feed()
                lcd.move_to(0,1)
                test_duration = str(test_duration)
                #lcd.putstr((str(activate_duration)))
                lcd.putstr(str(getStrictString3(str(test_duration),4)))
                if Button_Up.value() == 0:
                    test_duration = int(test_duration)
                    if int(test_duration) <= int(8) :
                        test_duration = test_duration + 1
                        time.sleep(0.10)
                if Button_Dn.value() == 0:
                    test_duration = int(test_duration)
                    if test_duration >= 1 :
                        test_duration = test_duration - 1
                        time.sleep(0.10)
                if Button_Enter.value() == 0:
                    print("enter pressed")
                    lcd.clear()
                    lcd.putstr("Saved")
                    menu = 0
                    time.sleep(1)
                    break
            save_to_file("wheels.txt", wheels_count)
            save_to_file("pump.txt", pump_duration)
            save_to_file("deactivate.txt", deactivate_duration)
            save_to_file("activate.txt", activate_duration)
            save_to_file("test.txt", test_duration)
            lcd.clear()
            lcd.move_to(0,0)
            lcd.putstr("SUCCESS")
            lcd.move_to(0,1)
            lcd.putstr("DETAILS UPDATED")
            isShowingMenu = 0
            menu = 0
            time.sleep(3)
            lcd.clear()

def getserial():
    ID = machine.unique_id()
    cpuserial1 = ubinascii.hexlify(ID).decode('utf-8')
    print("CPU_SERIAL : ",cpuserial1)
    if cpuserial1 in AUTHORIZED_SERIALS:
        LEDSYS.on()
        print("pass")
        pass
    else:
        LEDSYS.off()
        lcd.clear()
        lcd.putstr("PIRATED SOFTWARE") 
        print ("Unauthorised access to software!")
        time.sleep(1)
        sys.exit() 

# getserial()
startTracker()