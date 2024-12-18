"""
Split cleaned documents into overlapping chunks for embeddings.
"""

import json
from pathlib import Path
from typing import List
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document

from config import(
    PROCESSED_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    CLEAN_DOCS_FILE,
    CHUNKS_FILE
)

def chunk_documents(docs: List[Document]):
    """
    Split documents into chunks using RecursiveCharacterTextSplitter.
    Each chunk retains metadata from the original doc.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = CHUNK_SIZE, 
        chunk_overlap = CHUNK_OVERLAP  
    )
    return splitter.split_documents(docs)


def save_chunks(docs:List[Document], out_file:Path):
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        for i, doc in enumerate(docs):
            entry ={
                "id": f"chunk_{i}",
                "text" : doc.page_content,
                "metadata": doc.metadata,
            }
            f.write(json.dumps(entry, ensure_ascii = False) + "\n")



def main(input_file:Path, output_file:Path):
    """
    Load cleaned docs, chunk them and save to output file.
    """

    #Load cleaned documents
    with open(input_file, "r", encoding="utf-8") as f:
        docs = [json.loads(line) for line in f]

    #Conver to Langchain document objects
    lc_docs = [Document(page_content=d["text"], metadata=d.get("metadata",{})) for d in docs]

    #chunk Documents
    chunks = chunk_documents(lc_docs)

    #Save chunks
    save_chunks(chunks, output_file)


#Standalone Execution
if __name__ == "__main__":
    main(input_file=CLEAN_DOCS_FILE, output_file = CHUNKS_FILE) # type: ignore