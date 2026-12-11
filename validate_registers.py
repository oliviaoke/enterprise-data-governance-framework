#!/usr/bin/env python3
"""Basic quality checks for the synthetic portfolio governance registers.

Run from the repository root:
    python scripts/validate_registers.py
No third-party dependencies are required.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ALLOWED_CLASSIFICATIONS = {"Public", "Internal", "Confidential", "Sensitive", "Restricted"}

def read_csv(name):
    path = DATA / name
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))

def check_required(rows, fields, label):
    failures = []
    for line_no, row in enumerate(rows, start=2):
        for field in fields:
            if not row.get(field, "").strip():
                failures.append(f"{label} row {line_no}: missing {field}")
    return failures

def check_unique(rows, field, label):
    seen, failures = set(), []
    for line_no, row in enumerate(rows, start=2):
        value = row.get(field, "").strip()
        if value in seen:
            failures.append(f"{label} row {line_no}: duplicate {field}={value}")
        seen.add(value)
    return failures

def main():
    cdes = read_csv("critical-data-elements.csv")
    assets = read_csv("data-classification-register.csv")
    owners = read_csv("data-ownership-register.csv")
    rules = read_csv("data-quality-rules.csv")

    failures = []
    failures += check_required(
        cdes,
        ["CDE_ID", "Business_Domain", "Data_Element", "Business_Definition",
         "Classification", "Data_Owner", "Data_Steward", "Classification_Rationale"],
        "CDE register",
    )
    failures += check_unique(cdes, "CDE_ID", "CDE register")
    failures += check_required(
        assets,
        ["Asset_ID", "Data_Asset", "Classification", "Data_Owner", "System_of_Record"],
        "Asset register",
    )
    failures += check_unique(assets, "Asset_ID", "Asset register")
    failures += check_required(
        owners,
        ["Business_Domain", "Accountable_Data_Owner", "Operational_Data_Steward"],
        "Ownership register",
    )
    failures += check_unique(owners, "Business_Domain", "Ownership register")
    failures += check_required(
        rules,
        ["Rule_ID", "Quality_Dimension", "Rule_Statement", "Test_Logic", "Rule_Owner"],
        "Quality rules",
    )
    failures += check_unique(rules, "Rule_ID", "Quality rules")

    for line_no, row in enumerate(cdes, start=2):
        if row["Classification"] not in ALLOWED_CLASSIFICATIONS:
            failures.append(
                f"CDE register row {line_no}: invalid classification {row['Classification']}"
            )
    for line_no, row in enumerate(assets, start=2):
        if row["Classification"] not in ALLOWED_CLASSIFICATIONS:
            failures.append(
                f"Asset register row {line_no}: invalid classification {row['Classification']}"
            )

    print("ENTERPRISE DATA GOVERNANCE REGISTER VALIDATION")
    print("=" * 48)
    print(f"CDE records: {len(cdes)}")
    print(f"Data assets: {len(assets)}")
    print(f"Ownership domains: {len(owners)}")
    print(f"Data quality rules: {len(rules)}")
    if failures:
        print(f"\nRESULT: FAIL ({len(failures)} issue(s))")
        for item in failures:
            print(f"- {item}")
        return 1
    print("\nRESULT: PASS")
    print("Required fields, unique identifiers and classification values passed.")
    print("Note: these checks validate register structure, not business correctness.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
