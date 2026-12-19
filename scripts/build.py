"""Build UK average weekly earnings (AWE), whole economy, seasonally adjusted, monthly since 2000, in cash and in
real terms, from the Office for National Statistics time series (dataset EMP):
https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/timeseries/<cdid>/emp/data
Writes data/weekly-earnings.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/timeseries/{}/emp/data"
SERIES = {  # ONS series id -> (column, expected title)
    "KAB9": ("total_pay", "AWE: Whole Economy Level (£): Seasonally Adjusted Total Pay Excluding Arrears"),
    "KAI7": ("regular_pay", "AWE: Whole Economy Level (£): Seasonally Adjusted Regular Pay Excluding Arrears"),
    "A3WX": ("real_total_pay", "AWE: Whole Economy Real Terms Level (£): Seasonally Adjusted Total Pay"),
    "A2FC": ("real_regular_pay", "AWE: Whole Economy Real Terms Level (£): Seasonally Adjusted Regular Pay"),
}


def main():
    vals = {}
    for cdid, (col, title) in SERIES.items():
        d = json.loads(urllib.request.urlopen(urllib.request.Request(URL.format(cdid.lower()), headers={"User-Agent": UA}), timeout=60).read())
        assert d["description"]["title"] == title, (cdid, d["description"]["title"])
        for m in d["months"]:
            month = datetime.strptime(m["date"], "%Y %b").strftime("%Y-%m")
            vals.setdefault(month, {})[col] = str(int(m["value"])) if m["value"].strip().isdigit() else ""
    months = sorted(vals)
    assert months[0] == "2000-01" and len(months) > 300, (months[0], len(months))
    cols = [c for c, _ in SERIES.values()]
    with open(ROOT / "data" / "weekly-earnings.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month"] + cols)
        for m in months:
            w.writerow([m] + [vals[m].get(c, "") for c in cols])
    print(f"{len(months)} months, {months[0]} to {months[-1]}")


if __name__ == "__main__":
    main()
