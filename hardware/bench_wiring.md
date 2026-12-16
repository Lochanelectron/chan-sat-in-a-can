# CHAN-CORE avionics bench wiring — Rev 0.3
Scope: USB-powered sensor acquisition, no RF transmissions, no battery, no recovery hardware. Check exact Heltec V3 board and breakout revisions before connecting; the manufacturer designates GPIO 1/2/4/5/6/7 as available on V3. This is not a released carrier PCB.
## Connections
See bench_pinmap.csv. BMP390 and ICM20948 share I2C on GPIO4/5; BMP280 uses the second ESP32-S3 I2C controller on GPIO1/2 to isolate bus faults during experiments. GNSS UART TX connects to GPIO6, receive-only is sufficient. GPIO7 may connect to GNSS RX if the exact breakout supports 3.3 V logic. Never use 5 V logic. Use breakout boards with appropriate regulators/level compatibility, not bare ICs. Check their actual supply requirement. If the 3V3 rail cannot supply the measured load, use an appropriately regulated bench supply with common ground and prevent backfeed. Do not connect USB and external supplies to the same rail indiscriminately.
I2C address expectation: BMP390 0x76/0x77, BMP280 0x76/0x77 (separate buses), ICM20948 0x68/0x69. Verify onboard pull-ups and bus idle voltage; avoid excessive parallel pull-ups. Keep wiring short. Do not reuse GPIO33–38 or internal radio/OLED pins from older concept sketches.
## Bench sequence
1. Disconnect all power, recovery hardware, battery and RF peripheral accessories. Confirm each breakout model and voltage; inspect for shorts.
2. Power Heltec via USB alone, upload synthetic environment, observe sequence and serial output.
3. Disconnect power before each addition: primary pressure sensor, IMU, secondary pressure sensor, then GNSS. Re-run acquisition after each addition.
4. Use the live USB logger; confirm stable stationary readings, pressure comparison and GNSS freshness (only with clear sky in a safe stationary test).
5. Power off and disconnect one sensor, reboot, confirm null fields rather than synthetic values; reconnect and repeat.
6. Record current, 3.3 V rail and exact breakout part/revision. Stop on heating, resets or abnormal rail voltage.
## Sources
- https://github.com/HelTecAutomation/HeltecWiKi/blob/main/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/Pin-diagram-guidance.md
- https://heltec.org/project/wifi-lora-32-v3
- https://adafruit.github.io/Adafruit_BMP3XX/html/class_adafruit___b_m_p3_x_x.html
- https://adafruit.github.io/Adafruit_ICM20X/html/class_adafruit___i_c_m20948.html
- https://github.com/mikalhart/TinyGPSPlus
MAX-M10S factory serial defaults are 9600 8N1; actual vendor breakout may differ. No receiver configuration is written.
