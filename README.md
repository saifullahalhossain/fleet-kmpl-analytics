# fleet-kmpl-analytics

Python-based fleet KMPL, safety filtering, and driver performance analytics tool.

## Why True KMPL?
Simple monthly averages can distort driver rankings. This script calculates **True KMPL** (`Total Run / Total Fuel`), applies zero-division safety checks, separates vehicle/route baselines (`tanker` vs. `bobtail`, `long` vs. `short`), excludes accident-flagged records from reward eligibility, and separates below-baseline drivers for coaching.

## Project Structure
- `kmpl_analyzer.py` — Core KMPL calculation, eligibility filters, scoring, and coaching output.

## How to Run
```bash
python kmpl_analyzer.py
```
