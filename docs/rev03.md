# Rev 0.3 — USB avionics engineering increment
Rev 0.2 established simulation. Rev 0.3 adds real sensor acquisition source, a pin map based on Heltec's recommended GPIOs, dual I2C buses, a GNSS serial reader, local JSON validation and logging, a bench acceptance sheet and firmware build CI. Neither environment transmits RF or commands recovery. The earlier sketch remains selectable. This does not change the BOM or approve any flight hardware. Actual module selection, purchase quotes, 3V3 load checks, breakout pin verification and measured tests are required.
Run from root:
```sh
python -m unittest discover -s tests -v
python -m pip install -r ground/requirements-avionics.txt
python -m ground.serial_logger COM5 bench.ndjson
```
Replace COM5 with the actual port, e.g. /dev/ttyUSB0 on Linux. Output is exclusive-create; choose a fresh filename. The logger records coordinates locally and does not send them anywhere. Do not commit real bench logs to the public repository.
