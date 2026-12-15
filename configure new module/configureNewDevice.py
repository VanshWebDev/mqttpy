from machine import UART, Pin
import time

# Pico UART0: TX = GP0, RX = GP1
modem = UART(
    0,
    baudrate=115200,
    tx=Pin(0),
    rx=Pin(1),
    timeout=1000
)

time.sleep(8)  # Allow the modem to boot

commands = [
    "AT",
    "ATI",
    "AT+CPIN?",
    "AT+CSQ",
    "AT+CEREG?",
    "AT+CGDCONT?",
    "AT+CCERTLIST"
]

for cmd in commands:
    while modem.any():
        modem.read()

    print("\n>>>", cmd)
    modem.write((cmd + "\r\n").encode())
    time.sleep(2)

    response = modem.read()
    print(response.decode() if response else "No response")



# * Next step: Verify mobile internet

from machine import UART, Pin
import time

modem = UART(0, baudrate=115200,
             tx=Pin(0), rx=Pin(1), timeout=1000)

def send_at(command, wait=3):
    while modem.any():
        modem.read()

    print("\n>>>", command)
    modem.write((command + "\r\n").encode())

    response = b""
    for _ in range(wait * 10):
        if modem.any():
            data = modem.read()
            if data:
                response += data
        time.sleep_ms(100)

    text = response.decode("utf-8", "replace")
    print(text if text else "No response")
    return text

send_at("AT+CGATT?")
send_at("AT+HTTPINIT", 10)
send_at('AT+HTTPPARA="URL","http://httpbin.org/get"')
result = send_at("AT+HTTPACTION=0", 15)

if "+HTTPACTION: 0,200," in result:
    send_at("AT+HTTPREAD", 5)

send_at("AT+HTTPTERM")


# * Next step: check http response

from machine import UART, Pin
import time

modem = UART(0, baudrate=115200,
             tx=Pin(0), rx=Pin(1), timeout=1000)

def send_at(command, wait=3):
    while modem.any():
        modem.read()

    print("\n>>>", command)
    modem.write((command + "\r\n").encode())

    response = b""
    for _ in range(wait * 10):
        if modem.any():
            data = modem.read()
            if data:
                response += data
        time.sleep_ms(100)

    text = response.decode("utf-8", "replace")
    print(text if text else "No response")
    return text

send_at("AT+CGATT?")
send_at("AT+HTTPINIT", 10)
send_at('AT+HTTPPARA="URL","http://httpbin.org/get"')
result = send_at("AT+HTTPACTION=0", 15)

if "+HTTPACTION: 0,200," in result:
    send_at("AT+HTTPREAD=0,254", 10)

send_at("AT+HTTPTERM")


# * Next step: Upload certificate in chunks
from machine import UART, Pin
import time

modem = UART(
    0,
    baudrate=115200,
    tx=Pin(0),
    rx=Pin(1),
    timeout=5000
)

CERT = """-----BEGIN CERTIFICATE-----
MIIFazCCA1OgAwIBAgIRAIIQz7DSQONZRGPgu2OCiwAwDQYJKoZIhvcNAQELBQAw
TzELMAkGA1UEBhMCVVMxKTAnBgNVBAoTIEludGVybmV0IFNlY3VyaXR5IFJlc2Vh
cmNoIEdyb3VwMRUwEwYDVQQDEwxJU1JHIFJvb3QgWDEwHhcNMTUwNjA0MTEwNDM4
WhcNMzUwNjA0MTEwNDM4WjBPMQswCQYDVQQGEwJVUzEpMCcGA1UEChMgSW50ZXJu
ZXQgU2VjdXJpdHkgUmVzZWFyY2ggR3JvdXAxFTATBgNVBAMTDElTUkcgUm9vdCBY
MTCCAiIwDQYJKoZIhvcNAQEBBQADggIPADCCAgoCggIBAK3oJHP0FDfzm54rVygc
h77ct984kIxuPOZXoHj3dcKi/vVqbvYATyjb3miGbESTtrFj/RQSa78f0uoxmyF+
0TM8ukj13Xnfs7j/EvEhmkvBioZxaUpmZmyPfjxwv60pIgbz5MDmgK7iS4+3mX6U
A5/TR5d8mUgjU+g4rk8Kb4Mu0UlXjIB0ttov0DiNewNwIRt18jA8+o+u3dpjq+sW
T8KOEUt+zwvo/7V3LvSye0rgTBIlDHCNAymg4VMk7BPZ7hm/ELNKjD+Jo2FR3qyH
B5T0Y3HsLuJvW5iB4YlcNHlsdu87kGJ55tukmi8mxdAQ4Q7e2RCOFvu396j3x+UC
B5iPNgiV5+I3lg02dZ77DnKxHZu8A/lJBdiB3QW0KtZB6awBdpUKD9jf1b0SHzUv
KBds0pjBqAlkd25HN7rOrFleaJ1/ctaJxQZBKT5ZPt0m9STJEadao0xAH0ahmbWn
OlFuhjuefXKnEgV4We0+UXgVCwOPjdAvBbI+e0ocS3MFEvzG6uBQE3xDk3SzynTn
jh8BCNAw1FtxNrQHusEwMFxIt4I7mKZ9YIqioymCzLq9gwQbooMDQaHWBfEbwrbw
qHyGO0aoSCqI3Haadr8faqU9GY/rOPNk3sgrDQoo//fb4hVC1CLQJ13hef4Y53CI
rU7m2Ys6xt0nUW7/vGT1M0NPAgMBAAGjQjBAMA4GA1UdDwEB/wQEAwIBBjAPBgNV
HRMBAf8EBTADAQH/MB0GA1UdDgQWBBR5tFnme7bl5AFzgAiIyBpY9umbbjANBgkq
hkiG9w0BAQsFAAOCAgEAVR9YqbyyqFDQDLHYGmkgJykIrGF1XIpu+ILlaS/V9lZL
ubhzEFnTIZd+50xx+7LSYK05qAvqFyFWhfFQDlnrzuBZ6brJFe+GnY+EgPbk6ZGQ
3BebYhtF8GaV0nxvwuo77x/Py9auJ/GpsMiu/X1+mvoiBOv/2X/qkSsisRcOj/KK
NFtY2PwByVS5uCbMiogziUwthDyC3+6WVwW6LLv3xLfHTjuCvjHIInNzktHCgKQ5
ORAzI4JMPJ+GslWYHb4phowim57iaztXOoJwTdwJx4nLCgdNbOhdjsnvzqvHu7Ur
TkXWStAmzOVyyghqpZXjFaH3pO3JLF+l+/+sKAIuvtd7u+Nxe5AW0wdeRlN8NwdC
jNPElpzVmbUq4JUagEiuTDkHzsxHpFKVK7q4+63SM1N95R1NbdWhscdCb+ZAJzVc
oyi3B43njTOQ5yOf+1CceWxG1bQVs5ZufpsMljq4Ui0/1lvh+wjChP4kqKOJ2qxq
4RgqsahDYVvTH9w7jXbyLeiNdd8XM2w9U/t7y0Ff/9yi0GE44Za4rF2LN9d11TPA
mRGunUHBcnWEvgJBQl9nJEiU0Zsnvgc/ubhPgXRR4Xq37Z0j4r7g1SgEEzwxA57d
emyPxgcYxn/eR44/KJ4EBs+lVDR3veyJm+kXQ99b21/+jh5Xos1AnX5iItreGCc=
-----END CERTIFICATE-----
"""

cert_bytes = CERT.encode("utf-8")

print("Certificate bytes:", len(cert_bytes))

if len(cert_bytes) != 1939:
    print("ERROR: Certificate must be exactly 1939 bytes")
else:

    # Clear UART buffer
    while modem.any():
        modem.read()

    print('>> AT+CCERTDOWN="isrgrootx1.pem",1939')

    modem.write(b'AT+CCERTDOWN="isrgrootx1.pem",1939\r\n')

    time.sleep(2)

    response = modem.read()

    print("Prompt:", response)

    if response and b">" in response:

        print("Sending certificate in chunks...")

        chunk_size = 256

        for start in range(0, len(cert_bytes), chunk_size):

            end = min(start + chunk_size, len(cert_bytes))

            chunk = cert_bytes[start:end]

            modem.write(chunk)

            print(
                "Sent:",
                end,
                "/",
                len(cert_bytes)
            )

            # Small pause between chunks
            time.sleep_ms(100)

        print("All certificate bytes sent.")
        print("Waiting for modem...")

        start_time = time.ticks_ms()

        while time.ticks_diff(time.ticks_ms(), start_time) < 120000:

            if modem.any():

                response = modem.read()

                print("MODEM:", response)

                if b"OK" in response:
                    print("CERTIFICATE UPLOAD SUCCESS")
                    break

                if b"ERROR" in response:
                    print("CERTIFICATE UPLOAD FAILED")
                    break

            time.sleep_ms(100)

        else:
            print("TIMEOUT")

    else:
        print("ERROR: No > prompt")




# *Verify the certificate and configure TLS

from machine import UART, Pin
import time

modem = UART(
    0,
    baudrate=115200,
    tx=Pin(0),
    rx=Pin(1),
    timeout=1000
)

def send_at(command, timeout_ms=10000):
    while modem.any():
        modem.read()

    print("\n>>>", command)
    modem.write((command + "\r\n").encode())

    response = bytearray()
    start = time.ticks_ms()

    while time.ticks_diff(time.ticks_ms(), start) < timeout_ms:
        if modem.any():
            data = modem.read()
            if data:
                response.extend(data)

                if b"\r\nOK\r\n" in response:
                    break
                if b"\r\nERROR\r\n" in response:
                    break

        time.sleep_ms(20)

    result = bytes(response)
    print(result.decode("utf-8", "replace"))
    return result


# 1. Verify certificate storage.
listing = send_at("AT+CCERTLIST")

if b"isrgrootx1.pem" not in listing:
    raise RuntimeError(
        "Certificate not found. Stop here and check the upload."
    )

print("\nCertificate found. Configuring TLS...")

# 2. Configure SSL context 0.
tls_commands = [
    'AT+CSSLCFG="sslversion",0,4',
    'AT+CSSLCFG="authmode",0,1',
    'AT+CSSLCFG="cacert",0,"isrgrootx1.pem"',
    'AT+CSSLCFG="enableSNI",0,1',
]

for command in tls_commands:
    result = send_at(command)

    if b"\r\nOK\r\n" not in result or b"\r\nERROR\r\n" in result:
        raise RuntimeError("TLS configuration failed at: " + command)

print("\nTLS configuration commands accepted.")

# 3. Read back the configured SSL contexts.
send_at("AT+CSSLCFG?")
