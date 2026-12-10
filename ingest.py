"""Step 1: Extract text from PDFs and split it into section-aware chunks."""
import re
import pymupdf

# A line like "IMPRESSION:" or "Medications" starts a new section.
HEADER_RE = re.compile(
    r"^\s*(history|impression|findings|diagnosis|medications?|lab results?|"
    r"results|assessment|plan|summary|chief complaint|vitals|allergies|"
    r"recommendations?|discharge instructions)\s*:?\s*$",
    re.IGNORECASE,
)


def extract_pages(pdf_bytes: bytes) -> list[dict]:
    """Return [{'page': 1, 'text': '...'}, ...] for every page that has text."""
    pages = []
    with pymupdf.open(stream=pdf_bytes, filetype="pdf") as doc:
        for i, page in enumerate(doc, start=1):
            text = page.get_text("text").strip()
            if text:
                pages.append({"page": i, "text": text})
    return pages


def chunk_pages(pages: list[dict], doc_name: str, patient_id: str, max_chars: int = 1000) -> list[dict]:
    """Split pages into chunks that follow the report's own sections."""
    chunks = []

    def emit(lines, page, section):
        text = "\n".join(lines).strip()
        if len(lines) <= 1 and HEADER_RE.match(text or ""):
            return  # skip a header with no content under it
        if text:
            chunks.append({
                # Deterministic id: re-uploading the same file replaces, not duplicates
                "id": f"{patient_id}::{doc_name}::p{page}::{len(chunks)}",
                "text": text,
                "metadata": {
                    "patient_id": patient_id,
                    "doc_name": doc_name,
                    "page": page,
                    "section": section,
                },
            })

    for p in pages:
        section, buf, size = "General", [], 0
        for line in p["text"].splitlines():
            if HEADER_RE.match(line):
                emit(buf, p["page"], section)
                section = line.strip().rstrip(":").title()
                buf, size = [line], len(line)
                continue
            if size + len(line) > max_chars and buf:
                emit(buf, p["page"], section)
                buf, size = [f"{section} (continued)"], 0
            buf.append(line)
            size += len(line) + 1
        emit(buf, p["page"], section)
    return chunks
