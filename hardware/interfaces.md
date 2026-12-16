# Hardware interface control (concept; not released for fabrication)
| Interface | Requirement |
|---|---|
| Flight MCU | Heltec V3; integrated SX1262; exact revision checked against schematic |
| Pressure / IMU | 3.3 V I2C; verify addresses/pull-ups; independent pressure cross-check |
| GNSS | 3.3 V compatible UART; validate fix age, hAcc and altitude datum |
| microSD | 3.3 V compatible SPI, separate chip select; no blocking recovery task |
| Power | protected 2S, fused master switch, separate regulated avionics and actuator branches, common reference, check USB backfeed |
| Antennas | matched band; no transmission without antenna and authorization |
| Recovery | isolated power branch; physically disconnected during bench firmware test; status feedback and independent safety review |
| Ground nodes | USB-powered Heltec V3, phone/laptop client |

Do not reuse unverified GPIO numbers from the initial chat. Create a pin matrix after receiving exact board revision, then check boot strap, internal radio/OLED and USB reservations. KiCad schematic and PCB are not yet created; review power, fuse sizing, return currents, connector locking, vibration and test points before fabrication.
