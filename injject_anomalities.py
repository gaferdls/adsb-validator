import sys
import random

CORRUPTIONS = [
    lambda f: [*f[:0], "XXXX",   *f[1:]],   # Bad type
    lambda f: [*f[:2], "999.99", *f[3:]],   # Lat out of range
    lambda f: [*f[:3], "-999.99",*f[4:]],   # Lon out of range
    lambda f: [*f[:4], "99999",  *f[5:]],   # Alt too high
    lambda f: [*f[:1], "1234",   *f[2:]],   # Bad ICAO
]

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    fields = line.split(",")
    if len(fields) == 6:
        fields = random.choice(CORRUPTIONS)(fields)
    print(",".join(fields))