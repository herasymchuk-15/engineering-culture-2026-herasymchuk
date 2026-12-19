#!/usr/bin/env python3
"""Перевірка доступності сервісу через GET /health."""

from __future__ import annotations

import sys
import urllib.error
import urllib.request

TIMEOUT = 3.0


def main() -> int:
    if len(sys.argv) < 2:
        print("Використання: python3 tools/healthcheck.py <url>", file=sys.stderr)
        return 2
    url = sys.argv[1].rstrip("/") + "/health"
    try:
        with urllib.request.urlopen(url, timeout=TIMEOUT) as response:
            return 0 if response.status == 200 else 1
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
        print(f"Healthcheck failed for {url}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
