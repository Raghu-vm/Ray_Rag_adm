from __future__ import annotations

from typing import Any, Dict, List


def extract_excel_rows(file_bytes: bytes) -> List[Dict[str, Any]]:
    if not file_bytes:
        return []

    try:
        from io import BytesIO
        from openpyxl import load_workbook  # type: ignore

        workbook = load_workbook(BytesIO(file_bytes), data_only=True)
        worksheet = workbook.active
        rows = list(worksheet.iter_rows(values_only=True))
        if not rows:
            return []
        headers = [str(cell) if cell is not None else "" for cell in rows[0]]
        result: List[Dict[str, Any]] = []
        for raw_row in rows[1:]:
            row = {
                headers[index]: value
                for index, value in enumerate(raw_row)
                if index < len(headers) and headers[index]
            }
            if any(value is not None and value != "" for value in row.values()):
                result.append(row)
        return result
    except Exception:
        return []
