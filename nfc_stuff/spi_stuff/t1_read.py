import board, digitalio, adafruit_pn532.spi as PN532_SPI
import time

spi = board.SPI()
cs = digitalio.DigitalInOut(board.D8)
cs.direction = digitalio.Direction.OUTPUT
cs.value = True

pn = PN532_SPI.PN532_SPI(spi, cs)

print("Firmware:", pn.firmware_version)

while True:
    # wait for a tag (timeout in seconds)
    uid = pn.read_passive_target(timeout=0.5)
    if uid:
        print("Tag UID:", [hex(x) for x in uid])
    time.sleep(0.1)
