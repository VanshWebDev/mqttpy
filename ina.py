from machine import I2C, Pin
import time

# Initialize I2C0 on GP0 (SDA) and GP1 (SCL)
i2c = I2C(1, scl=Pin(7), sda=Pin(6), freq=100000)

# INA260 default I2C address & registers
INA260_ADDR = 0x47740
REG_CURRENT = 0x01
REG_BUS_VOLTAGE = 0x02
REG_POWER = 0x03

def read_battery_voltage():
    data = i2c.readfrom_mem(INA260_ADDR, REG_BUS_VOLTAGE, 2)
    raw_val = (data[0] << 8) | data[1]
    # 1.25 mV per LSB
    return raw_val * 0.00125

def read_current_amps():
    data = i2c.readfrom_mem(INA260_ADDR, REG_CURRENT, 2)
    raw_val = (data[0] << 8) | data[1]
    # Convert unsigned 16-bit to signed 16-bit (handles negative/charging current)
    if raw_val > 32767:
        raw_val -= 65536
    # 1.25 mA per LSB -> divide by 1000 for Amps (0.00125 A)
    return raw_val * 0.00125

def read_power_watts():
    data = i2c.readfrom_mem(INA260_ADDR, REG_POWER, 2)
    raw_val = (data[0] << 8) | data[1]
    # 10 mW per LSB -> 0.01 W
    return raw_val * 0.01

def voltage_to_percentage(voltage):
    max_v = 4.2
    min_v = 3.0
    if voltage >= max_v:
        return 100.0
    elif voltage <= min_v:
        return 0.0
    else:
        return ((voltage - min_v) / (max_v - min_v)) * 100.0

print("Radhe Radhe! Starting Full Power Monitor...")

while True:
    try:
        voltage = read_battery_voltage()
        percentage = voltage_to_percentage(voltage)
        amps = read_current_amps()
        milliamps = amps * 1000.0
        watts = read_power_watts()
        
        print(f"V: {voltage:.3f}V ({percentage:.1f}%) | Current: {amps:.3f}A ({milliamps:.1f}mA) | Power: {watts:.2f}W")
    except Exception as e:
        print("Error reading from INA260:", e)
    
    time.sleep(2)

