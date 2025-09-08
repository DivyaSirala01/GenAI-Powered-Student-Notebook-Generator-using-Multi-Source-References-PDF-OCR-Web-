import os
from pathlib import Path

#Import configuration constants
from config import (
    RAW_DOCS_FILE,
    CLEAN_DOCS_FILE,
    CHUNKS_FILE,
    PROCESSED_DIR
)

# Import local modules
import ingestion
import clean
import chunk # type: ignore
import embed
import retrieval
import generation
import notebook

def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    print("\n=== Step 1: Ingestion ===")
    ingestion.main(output_file=RAW_DOCS_FILE)

    print("\n=== Step 2: Cleaning ===")
    clean.main(input_file=RAW_DOCS_FILE, output_file=CLEAN_DOCS_FILE)

    print("\n=== Step 3: Chunking ===")
    chunk.main(input_file=CLEAN_DOCS_FILE, output_file=CHUNKS_FILE)

    print("\n=== Step 4: Embedding ===")
    embed.main(input_file=CHUNKS_FILE)

    print("\n=== Step 5: Aligning syllabus with chunks ===")
    retrieval.align_syllabus_with_chunks()    

    print("\n=== Step 6: LLM generation ===")
    generation.generation()

    print("\n=== Step 7: Save the final notebook ===")
    notebook.save_to_text()

    print("\nPipeline completed successfully!")

if __name__ == "__main__":
    main()
