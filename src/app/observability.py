"""Структуроване JSON-логування і прості лічильники метрик у пам'яті."""

from __future__ import annotations

import json
import logging
import sys
from collections import deque
from datetime import datetime, timezone
from threading import Lock
from typing import Any

STANDARD_LOG_ATTRS = frozenset(logging.LogRecord("", 0, "", 0, "", (), None).__dict__)


class JsonFormatter(logging.Formatter):
    """Форматує LogRecord в один рядок JSON."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname.lower(),
            "event": record.getMessage(),
        }
        for key, value in record.__dict__.items():
            if key not in STANDARD_LOG_ATTRS and not key.startswith("_"):
                payload[key] = value
        return json.dumps(payload, ensure_ascii=False)


def configure_logging() -> logging.Logger:
    logger = logging.getLogger("app")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(JsonFormatter())
        logger.addHandler(handler)
    return logger


class Metrics:
    """Лічильники запитів у пам'яті процесу (скидаються після перезапуску)."""

    def __init__(self, max_samples: int = 5000) -> None:
        self._lock = Lock()
        self.requests_total = 0
        self.errors_total = 0
        self.status_codes: dict[str, int] = {}
        self._durations_ms: deque[float] = deque(maxlen=max_samples)

    def record(self, status: int, duration_ms: float) -> None:
        code = str(status)
        with self._lock:
            self.requests_total += 1
            if status >= 500:
                self.errors_total += 1
            self.status_codes[code] = self.status_codes.get(code, 0) + 1
            self._durations_ms.append(duration_ms)

    def snapshot(self) -> dict[str, Any]:
        with self._lock:
            samples = sorted(self._durations_ms)
            if samples:
                idx = min(len(samples) - 1, int(round(0.95 * (len(samples) - 1))))
                p95 = round(samples[idx], 2)
            else:
                p95 = 0.0
            return {
                "requests_total": self.requests_total,
                "errors_total": self.errors_total,
                "status_codes": dict(sorted(self.status_codes.items())),
                "duration_ms_p95": p95,
            }


logger = configure_logging()
metrics = Metrics()
