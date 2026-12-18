#!/usr/bin/env python3
"""Set monotonic APK version metadata in an Apktool project."""
from pathlib import Path
import re
import sys


def set_version(text: str, code: int, name: str) -> str:
    if not 650480 < code <= 2100000000:
        raise ValueError('version code must exceed 650480 and be <= 2100000000')
    if not re.fullmatch(r'[A-Za-z0-9._-]{1,50}', name):
        raise ValueError('invalid version name')
    for field, value in [('versionCode', str(code)), ('versionName', name)]:
        pattern = rf'(?m)^(\s*{field}:\s*).*$'
        encoded = value if field == 'versionCode' else "'" + value + "'"
        text, count = re.subn(pattern, lambda m: m.group(1) + encoded, text)
        if count != 1:
            raise ValueError(f'expected exactly one {field}, found {count}')
    return text


def main():
    if len(sys.argv) != 4:
        raise SystemExit('usage: set_version.py apktool.yml versionCode versionName')
    path = Path(sys.argv[1])
    path.write_text(set_version(path.read_text(), int(sys.argv[2]), sys.argv[3]))


if __name__ == '__main__':
    main()
