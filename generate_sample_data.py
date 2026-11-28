"""Generates data/sample_data.csv, data/sample_data.json and data/legacy_with_errors.csv."""
import csv
import json
import random

random.seed(76)
ROUTES = {
    "Campus Gate to Hostel": ["Main Gate", "Library Underpass", "Hostel Lane Corner"],
    "Metro Station to Market": ["Station Exit B", "Market Crossing", "Old Bridge"],
    "Park Walkway": ["Park Entrance", "Lake Trail", "Back Gate"],
    "School Road": ["Bus Stop 4", "School Crossing", "Canal Bend"],
}
ISSUES = {
    "Poor Lighting": ["Streetlights not working after dark", "Very dim lighting near the entrance"],
    "Broken Pavement": ["Large cracks and uneven slabs on the footpath", "Open manhole cover with no marking"],
    "Heavy Traffic": ["No pedestrian signal and fast vehicles", "Vehicles block the crossing at peak hours"],
    "Harassment": ["Group loitering and catcalling in the evening", "Reported following by a stranger"],
    "Isolated Area": ["Deserted stretch with no shops open late", "No people or help point after 8 pm"],
    "Stray Animals": ["Aggressive stray dogs near the path", "Pack of strays chasing cyclists"],
    "Construction": ["Debris and open trench on walkway", "Scaffolding forcing pedestrians onto the road"],
    "Other": ["Waterlogging after rain makes the path unsafe", "Overgrown bushes hiding the path"],
}
NAMES = ["Asha", "Ravi", "Meera", "Imran", "Sara", "Kiran", "Anonymous", "Dev", "Priya", ""]
STATUSES = ["Open", "In Review", "Resolved", "Resolved", "Resolved"]

rows = []
for i in range(1, 41):
    route = random.choice(list(ROUTES))
    cat = random.choice(list(ISSUES))
    month, day = random.choice([(9, 1), (10, 1), (10, 2), (11, 1), (11, 1)])[0], random.randint(1, 28)
    if month == 11:
        day = random.randint(1, 23)
    rows.append({
        "date": f"2026-{month:02d}-{day:02d}", "route": route,
        "location": random.choice(ROUTES[route]), "category": cat,
        "severity": random.choice([1, 1, 2, 2, 2, 3, 3, 3, 4, 5]),
        "description": random.choice(ISSUES[cat]),
        "reporter": random.choice(NAMES) or "Anonymous", "status": random.choice(STATUSES),
    })
# Boundary / edge cases
rows[0].update(severity=1, description="Minor: faded zebra crossing paint")
rows[1].update(severity=5, status="Open", description="Critical: exposed live wire hanging at head height")
rows[2].update(description="x" * 300, severity=3)                   # max-length description
rows[3].update(date="2026-11-23", status="Open", severity=4)         # recent high severity
# Hotspot: three unresolved reports at one location
for k in (4, 5, 6):
    rows[k].update(route="Campus Gate to Hostel", location="Library Underpass", status="Open")
rows.sort(key=lambda r: r["date"])
for n, r in enumerate(rows, 1):
    r["id"] = n

fields = ["id", "date", "route", "location", "category", "severity", "description", "reporter", "status"]
with open("data/sample_data.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)
with open("data/sample_data.json", "w", encoding="utf-8") as fh:
    json.dump({"version": 1, "records": rows}, fh, indent=2)

bad = [
    ["date", "route", "location", "category", "severity", "description", "reporter", "status"],
    ["2026-11-01", "School Road", "Bus Stop 4", "Poor Lighting", "3", "Light flickers at night", "Asha", "Open"],
    ["2026/11/01", "School Road", "Bus Stop 4", "Poor Lighting", "3", "Bad date format", "Asha", "Open"],
    ["2026-11-02", "Park Walkway", "Lake Trail", "Poor Lighting", "9", "Severity out of range", "Ravi", "Open"],
    ["2026-11-03", "Park Walkway", "Lake Trail", "Unknown", "2", "Invalid category here", "Ravi", "Open"],
    ["2026-11-04", "", "Lake Trail", "Other", "2", "Blank route name", "Ravi", "Open"],
    ["2027-01-01", "Park Walkway", "Back Gate", "Other", "2", "Date is in the future", "Ravi", "Open"],
    ["2026-11-05", "Park Walkway", "Back Gate", "Other", "abc", "Non-numeric severity", "", "Open"],
]
with open("data/legacy_with_errors.csv", "w", newline="", encoding="utf-8") as fh:
    csv.writer(fh).writerows(bad)
print(f"Wrote {len(rows)} sample rows and a 7-row legacy file with 6 deliberate errors.")
