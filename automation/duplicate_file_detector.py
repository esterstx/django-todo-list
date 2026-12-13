"""Find identical files by size and SHA-256. Never deletes or moves files."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from collections import defaultdict
from pathlib import Path


def digest(path: Path) -> str:
    sha = hashlib.sha256()
    with path.open('rb') as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b''):
            sha.update(chunk)
    return sha.hexdigest()


def find_duplicates(root: Path) -> dict:
    root = root.resolve()
    if not root.is_dir():
        raise ValueError('Directory does not exist.')
    groups = defaultdict(list)
    errors = []
    seen_inodes = set()
    def record_error(exc):
        errors.append(str(exc))
    for directory, folders, files in os.walk(root, followlinks=False, onerror=record_error):
        folders[:] = sorted(n for n in folders if not (Path(directory) / n).is_symlink())
        for name in sorted(files):
            path = Path(directory) / name
            try:
                if path.is_symlink() or not path.is_file():
                    continue
                stat = path.stat()
                identity = (stat.st_dev, stat.st_ino)
                if stat.st_ino and identity in seen_inodes:
                    continue
                if stat.st_ino:
                    seen_inodes.add(identity)
                groups[stat.st_size].append(path)
            except OSError as exc:
                record_error(exc)
    duplicate_groups = []
    for size, paths in sorted(groups.items()):
        if len(paths) < 2:
            continue
        hashes = defaultdict(list)
        for path in paths:
            try:
                before = path.stat()
                if path.is_symlink() or not path.is_file() or before.st_size != size:
                    raise OSError(f'File changed during scan: {path}')
                checksum = digest(path)
                after = path.stat()
                if (before.st_size, before.st_mtime_ns, before.st_ino) != (after.st_size, after.st_mtime_ns, after.st_ino):
                    raise OSError(f'File changed during scan: {path}')
                hashes[checksum].append(str(path.relative_to(root)))
            except OSError as exc:
                record_error(exc)
        for checksum, matches in sorted(hashes.items()):
            if len(matches) > 1:
                duplicate_groups.append({'sha256': checksum, 'size_bytes': size, 'files': sorted(matches),
                                         'redundant_logical_bytes': size * (len(matches) - 1)})
    return {'groups': duplicate_groups,
            'redundant_logical_bytes': sum(g['redundant_logical_bytes'] for g in duplicate_groups),
            'errors': errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(find_duplicates(args.directory), indent=2, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        parser.exit(1, f'Error: {exc}\n')


if __name__ == '__main__':
    main()
