# Telemetry Rescuer

A lightweight Python CLI tool that reads raw astronomical telemetry data, filters out corrupted or physically invalid entries, and separates the output into two structured JSON files.

## What It Does

- Reads pipe-delimited (`|`) telemetry records line by line using UTF-8 encoding.
- Validates each line through three checks:
  1. **Structure check:** Ensures exactly 4 fields (`name`, `type`, `distance`, `magnitude`).
  2. **Numeric check:** Safely converts distance and magnitude to `float` using `try/except ValueError`.
  3. **Physical check:** Rejects impossible distances (`<= 0` light-years).
- Exports clean objects to `rescued_catalog.json` and logs invalid lines with line numbers and reasons to `corrupted_report.json`.

## Project Files

- `main.py` — Main data cleaning and validation script.
- `telemetry` — Sample raw input file containing valid and corrupted signals.
- `rescued_catalog.json` — Output file with validated celestial objects.
- `corrupted_report.json` — Structured error report for quarantined lines.

## How to Run

```bash
py main.py
