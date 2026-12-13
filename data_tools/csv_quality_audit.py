"""Auditoria exploratória de qualidade de arquivos CSV."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def audit(path: Path, delimiter: str = ",") -> dict:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, delimiter=delimiter, strict=True)
        header = next(reader, None)
        if not header or any(not name.strip() for name in header):
            raise ValueError("Cabeçalho vazio ou com nomes ausentes.")
        header = [name.strip() for name in header]
        if len(header) != len(set(header)):
            raise ValueError("Cabeçalho contém nomes duplicados.")
        missing = Counter({name: 0 for name in header})
        seen = set()
        total = malformed = duplicates = 0
        for row in reader:
            total += 1
            if len(row) != len(header):
                malformed += 1
                continue
            key = tuple(row)
            if key in seen:
                duplicates += 1
            seen.add(key)
            for name, value in zip(header, row):
                if not value.strip():
                    missing[name] += 1
    valid = total - malformed
    return {
        "total_rows": total,
        "valid_width_rows": valid,
        "malformed_rows": malformed,
        "duplicate_rows": duplicates,
        "missing_values": dict(missing),
        "missing_percent": {
            name: round(count / valid * 100, 2) if valid else None
            for name, count in missing.items()
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--delimiter", default=",")
    args = parser.parse_args()
    if len(args.delimiter) != 1:
        parser.error("O delimitador deve ter um caractere.")
    try:
        print(json.dumps(audit(args.file, args.delimiter), ensure_ascii=False, indent=2))
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f"Erro: {exc}\n")


if __name__ == "__main__":
    main()
