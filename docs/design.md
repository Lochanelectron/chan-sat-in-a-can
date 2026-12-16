# CHAN-SAT — Preliminary Design Review 0.2
## Mission and constraints
Competition announcement: 1.0 kg ±0.05 kg; maximum diameter 150 mm, height 400 mm; deployment around 1,000 m ±100 m AGL, uncontrolled orientation; descent control opens at 600 m AGL; intact payload and telemetry. Detailed 2027 stream-specific rates, tolerance, ejection interface and steerable canopy permission are TBD. Do not treat a different stream's descent-rate requirements as binding.

## Architecture
Flight Heltec WiFi LoRa 32 V3 (ESP32-S3 / SX1262), BMP390 and independent BMP280 pressure sensing, IMU, MAX-M10S GNSS, microSD. Two identical ground terminals. Local browser clients communicate via a half-duplex airborne LoRa relay; the flight computer gives telemetry priority and logs independently. A 2S battery supplies separate regulated avionics and actuator branches; no 2S direct connection to the Heltec battery input.

## Controlled landing concept
A round canopy provides drag but not dependable lateral control. A commercially rated steerable ram-air canopy is the candidate. A surveyed, cleared landing area with an organizer-approved point, ground elevation and boundary is required. WGS84 GNSS coordinates describe the recovery point; the dashboard shows range, bearing, fix quality, history and touchdown error. GNSS ellipsoid height is distinct from MSL and launch-relative barometric AGL. The GPS target is not set and must not be invented. Steering authority, wind envelope, canopy compatibility, inflation from tumbling, brake travel and mechanical loads must be established by a qualified recovery specialist and controlled tests before implementing autonomous flight control. Safety and containment supersede point accuracy. Any loss of fix, unqualified wind, unsafe approach or actuator fault requires the approved safe recovery behavior. A powered actuator must never be required to keep the canopy open. No arbitrary remote retargeting.

Accuracy is a measured distribution, not a promise: propose a 25 m landing-radius research goal only after venue approval; record median, 90th percentile, worst error and safe-zone containment. Standard GNSS is not a centimetre-level system. A canopy cannot reach every point in every wind. An approved passive configuration remains the fallback if steering is not allowed.

## Communications
CHAN-LINK is a single-hop, three-node star with the CanSat as store-and-forward relay. No Internet or broadband claim. Time-shared receive and transmit, message IDs, destination ACK, TTL, duplicate suppression, rate limiting, bounded queues. Distinguish local relay acceptance from end-to-end receipt. Bench prototype uses an in-process packet relay; actual RF transport, schedule, authenticated framing and duty-cycle enforcement are open. No radio emissions without approved channel, power, bandwidth and airtime.
## Packaging
140 × 360 mm outer envelope, 5.54 L gross volume. Stack allocations from base: impact 40 mm, power 75 mm, avionics 80 mm, RF 45 mm, canopy 120 mm. Not release geometry. Packing volume, centre of gravity and load path need CAD review and measured fit. Separate GNSS and antenna from conductive structure. Barometers need verified static venting. Inspect all connectors and battery restraint.
## Budgets
BOM cap INR 24,300 including INR 1,500 reserve. Mass allocations 1,000 g including 20 g trim. Both are estimates, not purchase quotes or measured mass. Battery 7.4 V × 2.2 Ah = 16.28 Wh nominal, 70% allowance = 11.4 Wh; at 3 W average budget ~3.8 h, not including an unmeasured actuator duty cycle. Confirm 2 h endurance and transient load tests.
## Development stages
1. Requirements freeze and safe site approval.
2. Bench sensor logging and offline network test.
3. Carrier schematic and mechanical packaging; independent engineering review.
4. Qualified canopy and recovery tests under organizer supervision.
5. Integrated tests, flight readiness review and mission operations.
## Reference material
- https://www.inspace.gov.in/inspace?id=model_rocketry_cansat_competition_2027
- https://heltec.org/project/wifi-lora-32-v3
- https://github.com/HelTecAutomation/HeltecWiKi/blob/main/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/Pin-diagram-guidance.md
- https://ntrs.nasa.gov/citations/19940010380 (parafoil recovery research precedent, not a validated design for CHAN-SAT)
