# Internal hackathon | CHAN-NAV
Concept review based on the supplied UVCE MARVEL two-page IN-SPACe CANSAT problem statement. Branch preserves main's avionics and communications. This directory is an educational design review, not flight-ready hardware.
Run `python internal_hackathon/analysis.py` for vertical descent sensitivity and `python internal_hackathon/dashboard.py` for a local synthetic replay at http://127.0.0.1:8081. Open mechanical/concept.scad in OpenSCAD. No physical actuation, RF or target-directed flight control is implemented.
Read design.md and viva.md before presenting. All mass allocations and aerodynamic coefficients are assumptions to verify. The 300 g subsystem limit is separate from the assumed 1 kg total flight mass.
