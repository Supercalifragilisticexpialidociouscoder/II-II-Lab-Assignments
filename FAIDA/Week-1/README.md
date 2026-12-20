# Week 1 - Python Essentials: Files, APIs & JSON

**Aim:** Write a Python script that reads a CSV of student records, uses functions, lists and dictionaries to compute per-student totals and grades, fetches supplementary data from a public REST API (or a provided sample JSON file) using requests, parses the JSON response, and saves the combined result to a new JSON file.

## Files

- [`student_report.py`](student_report.py)
- [`students.csv`](students.csv)
- [`api_sample.json`](api_sample.json)
- [`student_results.json`](student_results.json)

## Output

**Run 1 - API unreachable, falls back to the sample JSON file**

![Run 1 - API unreachable, falls back to the sample JSON file](output/output_1.png)

**Run 2 - data fetched from a REST URL (HTTP 200) and the saved JSON output**

![Run 2 - data fetched from a REST URL (HTTP 200) and the saved JSON output](output/output_2.png)

## Observation

- The CSV is read with csv.DictReader into a list of dictionaries. Functions compute each student's total, percentage and grade. A student who fails any subject (below 40) gets grade F.
- requests.get() calls the REST API. raise_for_status() and the try/except handle network errors: in Run 1 the default API was unreachable, so the program fell back to the provided sample JSON file. In Run 2 the API URL returned HTTP 200 and the JSON was parsed with resp.json().
- The contact data is merged into each student record. The summary and all records are written to student_results.json with json.dump().
