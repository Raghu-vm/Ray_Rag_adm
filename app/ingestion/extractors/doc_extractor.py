from __future__ import annotations


def extract_doc_text(file_bytes: bytes) -> str:
    if not file_bytes:
        return ""

    try:
        import docx  # type: ignore

        document = docx.Document(io.BytesIO(file_bytes))  # type: ignore[name-defined]
        return "\n".join(paragraph.text for paragraph in document.paragraphs if paragraph.text)
    except Exception:
        try:
            return file_bytes.decode("utf-8", errors="ignore")
        except Exception:
            return ""
