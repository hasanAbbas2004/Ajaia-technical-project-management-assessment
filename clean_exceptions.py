"""Clean a FreightWorks exception export and summarise it by event type.

Usage: python clean_exceptions.py [input.csv] [output.csv]

No record is dropped and no value is guessed. Anything uncertain is kept
and explained in the "warnings" column.
"""
import csv
import sys
from collections import Counter
from datetime import datetime

FIELDS = ["exception_id", "terminal", "event_type", "carrier_code", "event_ts"]
TERMINALS = {"t3": "Terminal 3", "terminal 3": "Terminal 3"}
NO_CARRIER = {"", "N/A", "NULL", "NONE", "-"}
TIMES = ["%H:%M:%S", "%H:%M", "%H:%M:%S%z", "%H:%M%z"]


# --- Normalization: each function returns (value, warnings) ---

def normalize_terminal(raw):
    name = TERMINALS.get(raw.lower())
    return (name, []) if name else (raw, [f"unknown terminal '{raw}', kept as is"])


def normalize_carrier(raw):
    if raw.upper() in NO_CARRIER:
        return "", ["missing carrier code" + (f" ('{raw}')" if raw else "") + ", left blank"]
    return raw.upper(), []


def parse_timestamp(raw, date_format):
    for time_format in TIMES:
        try:
            return datetime.strptime(raw.replace("T", " "), f"{date_format} {time_format}")
        except ValueError:
            pass
    return None


def normalize_timestamp(raw):
    formats = ["%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y"]
    readings = {ts for f in formats if (ts := parse_timestamp(raw, f))}
    if not readings:
        return raw, [f"invalid or incomplete timestamp '{raw}', kept as is"]
    ambiguous = len(readings) > 1
    ts = readings.pop()
    warnings = [] if ts.tzinfo else ["no timezone supplied, none assumed"]
    if ambiguous:
        return raw, [f"ambiguous timestamp '{raw}' (month/day or day/month), kept as is"] + warnings
    return ts.isoformat(), warnings


# --- Validation ---

def clean_record(row):
    extra = row.get(None)  # csv puts values beyond the last column here
    row = {f: (row[f] or "").strip() for f in FIELDS}
    terminal, terminal_warnings = normalize_terminal(row["terminal"])
    carrier, carrier_warnings = normalize_carrier(row["carrier_code"])
    event_ts, ts_warnings = normalize_timestamp(row["event_ts"])
    warnings = terminal_warnings + carrier_warnings + ts_warnings
    if not row["exception_id"]:
        warnings.append("missing exception id")
    if not row["event_type"]:
        warnings.append("missing event type")
    if extra:
        warnings.append(f"extra values not in any column: {extra}")
    event_type = row["event_type"].lower().replace(" ", "_")
    return {**row, "terminal": terminal, "event_type": event_type,
            "carrier_code": carrier, "event_ts": event_ts,
            "warnings": "; ".join(warnings)}


def clean_records(rows):
    cleaned = [clean_record(row) for row in rows]
    ids = Counter(r["exception_id"].upper() for r in cleaned)
    for r in cleaned:
        if r["exception_id"] and ids[r["exception_id"].upper()] > 1:
            r["warnings"] = "; ".join(filter(None, [r["warnings"], "duplicate exception id"]))
    return cleaned


# --- Summary ---

def count_by_event_type(records):
    return dict(Counter(r["event_type"] or "(missing)" for r in records))


def print_summary(records):
    print(f"Records processed: {len(records)}\n\nExceptions by event type")
    for event_type, count in count_by_event_type(records).items():
        print(f"  {event_type:<22} {count}")
    print(f"  {'TOTAL':<22} {len(records)}\n\nRecords not confidently cleaned")
    flagged = [r for r in records if r["warnings"]]
    for r in flagged:
        print(f"  {r['exception_id'] or '(no id)'}: {r['warnings']}")
    if not flagged:
        print("  none")


# --- Files ---

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        try:
            reader = csv.DictReader(f, strict=True)
            if sorted(reader.fieldnames or []) != sorted(FIELDS):
                sys.exit(f"{path}: expected columns {FIELDS}, found {reader.fieldnames}")
            return list(reader)
        except csv.Error as error:
            sys.exit(f"{path}: malformed CSV ({error})")


def write_csv(path, records):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, FIELDS + ["warnings"])
        writer.writeheader()
        writer.writerows(records)


if __name__ == "__main__":
    source = sys.argv[1] if len(sys.argv) > 1 else "exceptions.csv"
    target = sys.argv[2] if len(sys.argv) > 2 else "cleaned_exceptions.csv"
    cleaned = clean_records(read_csv(source))
    write_csv(target, cleaned)
    print_summary(cleaned)
    print(f"\nCleaned file: {target}")
