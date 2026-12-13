"""Compute weighted marketing KPIs from a CSV, grouped by channel."""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Iterable

FIELDS = ('impressions', 'clicks', 'conversions', 'spend', 'revenue')
COUNTS = FIELDS[:3]


def load_campaigns(path: Path, delimiter: str = ',') -> list[dict]:
    with path.open(encoding='utf-8-sig', newline='') as file:
        reader = csv.DictReader(file, delimiter=delimiter, strict=True)
        required = {'channel', 'campaign', *FIELDS}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError('Required columns: ' + ', '.join(sorted(required)))
        if len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError('Duplicate column names.')
        rows = []
        for line, row in enumerate(reader, start=2):
            if None in row or any(row[key] is None for key in required):
                raise ValueError(f'Row {line}: incorrect number of fields.')
            record = {key: row[key].strip() for key in ('channel', 'campaign')}
            if not all(record.values()):
                raise ValueError(f'Row {line}: missing channel or campaign.')
            for key in FIELDS:
                try:
                    value = int(row[key]) if key in COUNTS else float(row[key])
                    if value < 0 or not math.isfinite(value):
                        raise ValueError
                except (ValueError, OverflowError):
                    raise ValueError(f'Row {line}: invalid {key}. Use nonnegative numbers and decimal points.') from None
                record[key] = value
            rows.append(record)
    return rows


def ratio(numerator, denominator, factor=1):
    return numerator / denominator * factor if denominator else None


def summarize(rows: Iterable[dict]) -> dict:
    totals = {key: 0 for key in FIELDS}
    for row in rows:
        for key in FIELDS:
            totals[key] += row[key]
    t = totals
    return {**t,
            'ctr_pct': ratio(t['clicks'], t['impressions'], 100),
            'cpc': ratio(t['spend'], t['clicks']),
            'cpa': ratio(t['spend'], t['conversions']),
            'conversion_rate_pct': ratio(t['conversions'], t['clicks'], 100),
            'roas': ratio(t['revenue'], t['spend'])}


def analyze(rows: list[dict]) -> dict:
    groups: dict[str, list] = {}
    for row in rows:
        groups.setdefault(row['channel'], []).append(row)
    return {'overall': summarize(rows),
            'channels': {name: summarize(group) for name, group in sorted(groups.items())}}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file', type=Path)
    parser.add_argument('--delimiter', default=',')
    args = parser.parse_args()
    try:
        if len(args.delimiter) != 1:
            raise ValueError('Delimiter must contain exactly one character.')
        print(json.dumps(analyze(load_campaigns(args.csv_file, args.delimiter)), indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(1, f'Error: {exc}\n')


if __name__ == '__main__':
    main()
