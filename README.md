# ADS-B Message Validator

A systems-level validation pipeline simulating ADS-B aviation message processing — the type of structured data validation used in TCAS/collision avoidance systems.

## What It Does

- C program generates ADS-B messages (aircraft ID, lat/lon, altitude, timestamp)
- Python validator parses each message, checks all fields against spec, flags anomalies
- Anomaly injector corrupts messages to verify validator catches failures
- Results written to a structured JSON report with pass/fail traceability

## Pipeline

## Run It

Requires Docker.

```bash
docker build -t adsb-validator .
docker run --rm -v $(pwd):/app adsb-validator \
  sh -c "./generator | python3 inject_anomalies.py | python3 validator.py"
cat report.json
```

## Validation Rules

| Field     | Rule                        |
|-----------|-----------------------------|
| Type      | Must be `ADSB`              |
| ICAO      | 6 chars, starts with letter |
| Latitude  | -90.0 to 90.0               |
| Longitude | -180.0 to 180.0             |
| Altitude  | 0 to 45,000 ft              |
| Timestamp | Positive integer            |

## Files

| File                  | Purpose                        |
|-----------------------|--------------------------------|
| `generator.c`         | ADS-B message generator (C)    |
| `validator.py`        | Field validator + JSON report  |
| `inject_anomalies.py` | Fault injection for testing    |
| `Dockerfile`          | Debian Linux container         |
