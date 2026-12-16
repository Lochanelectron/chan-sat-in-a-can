# Rev 0.3 bench acceptance record (unexecuted hardware tests)
Record operator, date, exact PCB and breakout IDs, firmware commit, bench conditions, supply voltage, measured current, results and raw log path (local, not public).
| Test | Proposed pass criterion | Status |
|---|---|---|
| Build synthetic and acquisition environments | both compile | CI requested |
| USB telemetry | valid JSON, increasing sequence, one record/s nominal | Open |
| Pressure sensors | plausible Pa and stable readings; compare with reference instrument | Open |
| IMU | stationary acceleration magnitude near 9.81 m/s², gyro near zero after calibration | Open |
| GNSS | valid fresh fix under open sky, MSL datum identified, no stale position output | Open |
| Sensor unplug at power-off | missing fields null on reboot, other bus still readable | Open |
| 30 min stationary soak | no unexpected resets, record count and rejected lines reported | Open |
| Supply | measure rail and current; no heating or brownout | Open |
No flight actions, no RF, no drop tests. Test logs may contain real coordinates; do not publish without removing them. Do not interpret pressure agreement as an independent safety-certified recovery trigger.
