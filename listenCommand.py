import time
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