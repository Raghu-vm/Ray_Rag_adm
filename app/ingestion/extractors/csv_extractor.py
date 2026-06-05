from __future__ import annotations

import csv
import io
from typing import Any, Dict, List


def extract_csv_rows(file_bytes: bytes) -> List[Dict[str, Any]]:
    if not file_bytes:
        return []
    text = file_bytes.decode("utf-8-sig", errors="ignore")
    reader = csv.DictReader(io.StringIO(text))
    return [dict(row) for row in reader if any((value or "").strip() for value in row.values())]
