"""
FAI & DA Lab - Week 1 : Python Essentials - Files, APIs & JSON
1. Read student records from a CSV file.
2. Use functions, lists and dictionaries to compute totals, percentage and grade.
3. Fetch supplementary contact data from a public REST API using requests
   (falls back to the provided sample JSON file if the API is unreachable).
4. Parse the JSON, merge it with the results and save everything to a new JSON file.
"""
import csv
import json
import sys
from datetime import datetime

import requests

CSV_FILE = "students.csv"
API_URL = "https://jsonplaceholder.typicode.com/users"   # public REST API
if len(sys.argv) > 1:                                      # optional: other API URL
    API_URL = sys.argv[1]
SAMPLE_JSON = "api_sample.json"
OUTPUT_FILE = "student_results.json"
SUBJECTS = ["FAI", "OS", "CN", "DBMS", "MATHS"]
PASS_MARK = 40


def read_students(path):
    """Read the CSV file and return a list of dictionaries (one per student)."""
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        students = []
        for row in reader:
            row["marks"] = {s: int(row.pop(s)) for s in SUBJECTS}
            students.append(row)
    return students


def grade(percent, marks):
    """Return a letter grade. Failing any subject gives grade F."""
    if min(marks.values()) < PASS_MARK:
        return "F"
    for cutoff, g in [(90, "O"), (80, "A+"), (70, "A"), (60, "B+"), (50, "B")]:
        if percent >= cutoff:
            return g
    return "C"


def compute_results(students):
    """Add total, percentage and grade to every student record."""
    for s in students:
        total = sum(s["marks"].values())
        s["total"] = total
        s["percentage"] = round(total / len(SUBJECTS), 2)
        s["grade"] = grade(s["percentage"], s["marks"])
    return students


def fetch_contacts():
    """GET contact details from the REST API; use the sample JSON if offline."""
    try:
        resp = requests.get(API_URL, timeout=5)
        resp.raise_for_status()                 # error for 4xx / 5xx
        data = resp.json()                       # parse JSON body
        source = f"REST API ({API_URL}) - HTTP {resp.status_code}"
    except requests.RequestException as e:
        print(f"! API request failed ({type(e).__name__}), using {SAMPLE_JSON}")
        with open(SAMPLE_JSON) as f:
            data = json.load(f)
        source = f"sample file {SAMPLE_JSON}"
    contacts = {u["id"]: {"email": u["email"], "phone": u["phone"],
                          "city": u["address"]["city"]} for u in data}
    return contacts, source


def subject_toppers(students):
    """Dictionary: subject -> {name, marks} of the topper."""
    toppers = {}
    for sub in SUBJECTS:
        best = max(students, key=lambda s: s["marks"][sub])
        toppers[sub] = {"name": best["name"], "marks": best["marks"][sub]}
    return toppers


def main():
    students = compute_results(read_students(CSV_FILE))
    print(f"Read {len(students)} student records from {CSV_FILE}\n")

    print(f"{'Roll No':<14}{'Name':<15}" + "".join(f"{s:>6}" for s in SUBJECTS)
          + f"{'Total':>7}{'%':>7}{'Grade':>7}")
    print("-" * 85)
    for s in students:
        print(f"{s['roll_no']:<14}{s['name']:<15}"
              + "".join(f"{s['marks'][m]:>6}" for m in SUBJECTS)
              + f"{s['total']:>7}{s['percentage']:>7}{s['grade']:>7}")

    contacts, source = fetch_contacts()
    print(f"\nFetched {len(contacts)} contact records from {source}")
    for i, s in enumerate(students, start=1):          # merge by position / id
        s["contact"] = contacts.get(i, {})

    grades = {}
    for s in students:
        grades[s["grade"]] = grades.get(s["grade"], 0) + 1
    ranked = sorted(students, key=lambda s: s["total"], reverse=True)
    summary = {
        "class_average": round(sum(s["percentage"] for s in students) / len(students), 2),
        "pass_count": sum(1 for s in students if s["grade"] != "F"),
        "grade_distribution": dict(sorted(grades.items())),
        "top_3": [s["name"] for s in ranked[:3]],
        "subject_toppers": subject_toppers(students),
    }
    print("\nClass summary:")
    for k in ["class_average", "pass_count", "grade_distribution", "top_3"]:
        print(f"  {k:<19}: {summary[k]}")
    print("  subject toppers    :")
    for sub, t in summary["subject_toppers"].items():
        print(f"      {sub:<6} {t['name']:<14} {t['marks']}")

    result = {"generated_at": datetime.now().isoformat(timespec="seconds"),
              "contact_source": source, "summary": summary, "students": students}
    with open(OUTPUT_FILE, "w") as f:
        json.dump(result, f, indent=2)
    print(f"\nSaved combined results to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
