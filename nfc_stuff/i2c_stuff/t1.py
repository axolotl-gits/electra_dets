import smbus
import time

# Define the I2C address and bus
PN532_I2C_ADDRESS = 0x24
bus = smbus.SMBus(1)  # Use bus 1 for Raspberry Pi

def pn532_who_am_i():
    try:
        # Try reading the WhoAmI register
        bus.write_byte(PN532_I2C_ADDRESS, 0x05)  # Datasheet: page 42
        time.sleep(0.1)
        data = bus.read_byte(PN532_I2C_ADDRESS)
        print(f"PN532 WhoAmI: {data}")
    except Exception as e:
        print(f"Error: {e}")

def main():
    pn532_who_am_i()

if __name__ == "__main__":
    main()
