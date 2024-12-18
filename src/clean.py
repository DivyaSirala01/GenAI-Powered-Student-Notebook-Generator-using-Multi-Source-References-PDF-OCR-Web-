"""
Normalize and clean raw documents before chunking.
"""

import unicodedata
import re
from pathlib import Path
import json

from config import(
    RAW_DOCS_FILE,
    CLEAN_DOCS_FILE
)

def normalize_text(text: str) -> str:
    """Basic text normalization."""
    # Unicode normalization
    text = unicodedata.normalize("NFKC", text)
    # Remove multiple spaces/newlines
    text = re.sub(r"\s+", " ", text)
    # Strip leading/trailing whitespace
    text = text.strip()
    return text


def clean_document(doc: dict) -> dict:
    """Clean a single document dict {id, text, meta}."""
    cleaned_text = normalize_text(doc.get("text", ""))
    return {
        "id": doc["id"],
        "text": cleaned_text,
        "meta": doc.get("meta", {}),
    }


def clean_documents(in_file: Path, out_file: Path):
    """Read JSONL of docs, clean them, save back to JSONL."""
    cleaned = []
    with open(in_file, "r", encoding="utf-8") as f:
        for line in f:
            doc = json.loads(line)
            cleaned_doc = clean_document(doc)
            cleaned.append(cleaned_doc)

    out_file.parent.mkdir(parents=True, exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        for doc in cleaned:
            f.write(json.dumps(doc, ensure_ascii=False) + "\n")

    print(f"[clean.py] Cleaned {len(cleaned)} docs → {out_file}")


def main(input_file : Path, output_file: Path):
    clean_documents(input_file, output_file)


#Standalone execution
if __name__ == "__main__":
    main(RAW_DOCS_FILE, CLEAN_DOCS_FILE)