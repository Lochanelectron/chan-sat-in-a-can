# CHAN-SAT | CAN-7USAT 2027
**Revision 0.2 — preliminary engineering / bench prototype; NOT flight qualified.**

A 1 kg, 140 mm × 360 mm ESP32-S3 CanSat for a Starlink-inspired offline messaging relay, telemetry and GPS-referenced recovery. Proposed stretch objective: controlled landing in a surveyed, organizer-approved recovery zone using a steerable ram-air parafoil. No real target coordinates are included; steering and release hardware are not enabled by this repository.

## Start here
- [Engineering design](docs/design.md)
- [Requirements and verification](docs/verification.md)
- [Interfaces and hardware](hardware/interfaces.md)
- [BOM](hardware/bom.csv) and [mass budget](hardware/mass.csv)
- [Mechanical envelope](mechanical/envelope.scad)
- [Flight computer bench firmware](firmware/README.md)
- [Ground station and communication prototype](ground/README.md)

## Run the bench prototype
Python 3.10+; no third-party dependencies.
```sh
python -m unittest discover -s tests -v
python -m ground.demo
python -m ground.dashboard
```
Open http://127.0.0.1:8080 for the local demonstration. The displayed positions and packets are synthetic. No RF transmitter, motor, or release is connected.

## Release gates
Organizer approval of parafoil, actual launcher interface, radio allocation, surveyed recovery site, qualified canopy and independent recovery safety review are mandatory before flight. Flight firmware, KiCad routing, load tests and physical qualification remain open. Do not treat this as a flight-ready design.
