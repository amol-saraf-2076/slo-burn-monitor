"""Compare a short window and a long window using aligned minute buckets."""
from pathlib import Path
import json
from datetime import datetime, timedelta


def report(rows, target=0.999):
    if len(rows) != 60 or not 0 < target < 1:
        raise ValueError("Expected one hour and a fractional SLO")
    start = datetime.fromisoformat(rows[0]["minute"])
    if start.utcoffset() is None or start.second or start.microsecond:
        raise ValueError("Use aligned timestamps with UTC offsets")
    for i, r in enumerate(rows):
        if datetime.fromisoformat(r["minute"]) != start + timedelta(minutes=i):
            raise ValueError("Time gap")
        if not 0 <= r["errors"] <= r["requests"]:
            raise ValueError("Impossible counts")
    rates = {}
    for width in (5, 60):
        window = rows[-width:]
        total = sum(r["requests"] for r in window)
        if total == 0:
            return {"state": "no data"}
        rates[str(width)] = sum(r["errors"] for r in window) / total / (1-target)
    return {"state": "page" if min(rates.values()) > 14.4 else "observe", "burn": rates}


if __name__ == "__main__":
    print(json.dumps(report(json.loads(Path("minutes.json").read_text())), indent=2))
