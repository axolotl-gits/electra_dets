# electra_dets
scripts, configs, details, etc. for my electronics projects

# Prerequisites for NFC:
 - Enable SPI and I2C interface in Raspberrypi using `sudo raspi-config`.
 - Select either SPI or I2C mode on PN532 module using tiny toggles on the module.

## Wiring for SPI:
| Toggles on PN532 | |
|--------|-------|
| Signal | State |
| SEL0   | L     |
| SEL1   | H     |

![Raspberry Pi pin figure](http://wiki.sunfounder.cc/images/5/50/Raspberry.jpg)

| PN532 Pin | Raspberry Pi Pin |
|-----------|----------------------------|
| 3.3V or VCC| 3.3V (Pin 2 or Pin 4)        |
| GND       | GND (Pin 6)                |
| SCK       | SCK (GPIO 11, Pin 23)               |
| MISO      | MISO (GPIO 10, Pin 21)              |
| MOSI      | MOSI (GPIO 9, Pin 19)              |
| SS or NSS | CE0 (GPIO 8, Pin 24)               |

## Wiring for I2C:
| Toggles on PN532 | |
|--------|-------|
| Signal | State |
| SEL0   | H     |
| SEL1   | L     |

![Raspberry Pi pin figure](http://wiki.sunfounder.cc/images/5/50/Raspberry.jpg)

| PN532 Pin | Raspberry Pi Pin |
|-----------|----------------------------|
| 3.3V or VCC  | 3.3V (Pin 2 or Pin 4)        |
| GND       | GND (Pin 6)                |
| SDA       | SDA (GPIO 2, Pin 3)               |
| SCL      | MOSI (GPIO 3, Pin 5)              |