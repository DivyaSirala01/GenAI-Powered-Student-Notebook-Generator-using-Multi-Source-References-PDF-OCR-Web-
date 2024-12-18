import yaml
import json
import numpy as np
import faiss
import pandas as pd
from pathlib import Path
from sentence_transformers import SentenceTransformer

from config import(
    SYLLABUS_FILE,
    CHUNKS_FILE,
    FAISS_INDEX_FILE,
    EMBEDDING_MODEL,
    RETRIEVAL_FILE,
    TOP_K
)

#----HELPERS-------
def load_syllabus(yaml_file:Path):
    with open(yaml_file, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)
    
def load_chunks(chunk_file:Path):
    return pd.read_json(chunk_file, lines=True)

def load_index(index_file:Path):
    return faiss.read_index(str(index_file))

def embed_query(query:str, model) -> np.array:
    return model.encode([query], convert_to_numpy=True, normalize_embeddings=True)

def retrieve(query:str, model, index, chunks_df, top_k:int):
    """
    Retrieve top-k relevant chunks for a query
    """
    q_emb = embed_query(query, model)
    D, I = index.search(q_emb, top_k)   # Distances and Indices
    results = [chunks_df.iloc[idx].to_dict() for idx in I[0] if idx < len(chunks_df)]
    return results

# -------- CORE --------
def align_syllabus_with_chunks():
    syllabus = load_syllabus(SYLLABUS_FILE)
    chunks_df = load_chunks(CHUNKS_FILE)
    index = load_index(FAISS_INDEX_FILE)
    model = SentenceTransformer(EMBEDDING_MODEL)

    aligned = []
    
    for chapter in syllabus["chapters"]:
        for section in chapter.get("sections", []):
            section_entry = {
                "chapter_id": chapter["id"],
                "chapter_title": chapter["title"],
                "section_id": section["id"],
                "section_title": section["title"],
                "objectives":[]    
            }
            for obj in section.get("learning_objectives", []):
                retrieved = retrieve(obj, model, index, chunks_df, top_k=TOP_K)
                section_entry["objectives"].append({
                    "learning_objective": obj,
                    "retrieved": [r["text"] for r in retrieved],
                })
            aligned.append(section_entry)

    RETRIEVAL_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(RETRIEVAL_FILE, "w", encoding="utf-8") as f:
        for row in aligned:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"Saved aligned retrievals → {RETRIEVAL_FILE}")
    return aligned

# -------- ENTRYPOINT --------
if __name__ == "__main__":
    align_syllabus_with_chunks()
