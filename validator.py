import sys
import json
from datetime import datetime, timezone

PASS = "PASS"
FAIL = "FAIL"

def validate(line):
    line = line.strip()
    if not line:
        return None
    
    fields = line.split(",")
    errors = []

    if len(fields) != 6:
        return {"raw": line, "status": FAIL, "errors": ["Wrong field count"]}
    
    msg_type, icao, lat, lon, alt, ts = fields

    if msg_type != "ADSB":
        errors.append(f"Bad type: {msg_type}")

    if len(icao) != 6 or not icao[0].isalpha():
        errors.append(f"Bad ICAO: {icao}")
    try:
        lat = float(lat)
        if not (-90.0 <= lat <= 90.0):
            errors.append(f"Lat out of range: {lat}")
    except ValueError:
        errors.append(f"Lat not a number: {lat}")

    try:
        lon = float(lon)
        if not (-180.0 <= lon <= 180.0):
            errors.append(f"Lon out of range: {lon}")
    except ValueError:
        errors.append(f"Lon not a number: {lon}")
    
    try:
        alt = int(alt)
        if not (0 <= alt <= 45000):
            errors.append(f"Alt out of range: {alt}")
    except ValueError:
        errors.append(f"Alt not a number: {alt}")

    try:
        ts = int(ts)
        if ts <= 0:
            errors.append(f"Bad timestamp: {ts}")
    except ValueError:
        errors.append(f"Timestamp not a number: {ts}")

    status = FAIL if errors else PASS
    return {"raw": line, "status": status, "errors": errors}

def main():
    results = []
    for line in sys.stdin:
        result = validate(line)
        if result is None:
            continue
        results.append(result)
        status = result["status"]
        errors = " | ".join(result["errors"]) if result["errors"] else "OK"
        print(f"[{status}] {result['raw'][:60]} => {errors}")

    total = len(results)
    passed = sum(1 for r in results if r["status"] == PASS)
    failed = total - passed

    print(f"\nSummary: {passed}/{total} passed")

    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": {"total": total, "passed": passed, "failed": failed},
        "results": results
    }

    with open("report.json", "w") as f:
        json.dump(report, f, indent=2)

    print(f"Report written to report.json")

if __name__ == "__main__":
    main()