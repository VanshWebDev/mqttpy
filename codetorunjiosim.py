import time
from machine import UART

uart = UART(0, baudrate=115200, tx=0, rx=1)
time.sleep(1)


def run_cmd(cmd, delay=2.0):
  print(f"\nSending: {cmd}")
  uart.write(cmd + b"\r\n")
  time.sleep(delay)
  response = b""
  while uart.any():
    response += uart.read()
  print("Response:", response)


# 1. Basic test
run_cmd(b"AT")

# 2. Configure Jio Postpaid Dual-Stack Contexts
run_cmd(b'AT+CGDCONT=1,"IPV4V6","jionet"')
run_cmd(b'AT+CGDCONT=2,"IPV4V6","ims"')

# 3. Set LTE Mode & Trigger Radio Cycle
run_cmd(b"AT+CNMP=38")
run_cmd(b"AT+CFUN=0")
time.sleep(1)
run_cmd(b"AT+CFUN=1")

# 4. Request Network Attach
run_cmd(b"AT+COPS=0")

print("\nWaiting 8 seconds for tower handshake...")
time.sleep(8)

# 5. Verify Registration
run_cmd(b"AT+CEREG?")
run_cmd(b"AT+CPSI?")
run_cmd(b"AT+CGPADDR")