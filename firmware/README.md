# ESP32-S3 bench firmware
Two environments, both non-actuating and no RF transmission:
- heltec_v3_bench: original synthetic USB telemetry.
- heltec_v3_avionics: real BMP390/BMP280/ICM20948 and UART GNSS acquisition; one JSON record per second. Missing or stale values are null. Raw pressure in Pa, acceleration in m/s², gyro rad/s, magnetic field µT, GNSS GGA altitude MSL (not AGL). This is diagnostic sampling, not flight-rate acquisition or sensor fusion. GNSS position freshness is not a guarantee of fix accuracy. No recovery logic or hardware output. Sensor initialization is performed at boot; reconnect only while powered off and reboot. 
See ../hardware/bench_wiring.md before wiring. Check exact revision and breakout logic levels.
```sh
cd firmware
pio run -e heltec_v3_avionics
pio run -e heltec_v3_avionics -t upload
pio device monitor -b 115200
```
Close device monitor before opening host logger. The PlatformIO platform is pinned, library versions are not yet locked; record resolved versions from the first successful build. Physical test and current characterization remain open.
