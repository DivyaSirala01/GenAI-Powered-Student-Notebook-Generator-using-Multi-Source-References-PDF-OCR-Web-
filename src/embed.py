# Embeddings + FAISS index
# This script:
# 1. Loads chunks (from chunks.jsonl).
# 2. Normalizes text.
# 3. Creates embeddings with Hugging Face (sentence-transformers).
# 4. Caches embeddings in .cache/embeddings.parquet.
# 5. Builds a FAISS index (.index/faiss/index.faiss).

import hashlib
import pandas as pd
import numpy as np
import faiss
from pathlib import Path
from sentence_transformers import SentenceTransformer

from config import(
    CHUNKS_FILE, 
    CACHE_FILE,
    FAISS_INDEX_FILE,
    EMBEDDING_MODEL
)

# -------- HELPERS --------
def text_hash(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()

def load_model(model_name=EMBEDDING_MODEL):
    return SentenceTransformer(model_name)

# -------- CORE --------
def embed_chunks(chunks_file:Path = CHUNKS_FILE, model_name:str=EMBEDDING_MODEL):
    # Load chunks
    if not chunks_file.exists():
        raise FileNotFoundError(f"Chunks file not found at {chunks_file}")
    chunks_df = pd.read_json(chunks_file, lines=True)

    # Ensure needed columns
    if not {"id", "text"}.issubset(chunks_df.columns):
        raise ValueError("chunks file must have ['id','text'] columns")

    # Load or init cache
    if CACHE_FILE.exists():
        cache_df = pd.read_parquet(CACHE_FILE)
    else:
        cache_df = pd.DataFrame(columns=["model", "text_hash", "embedding"])

    cache_lookup = {
        (row.model, row.text_hash): np.array(row.embedding, dtype=np.float32)
        for row in cache_df.itertuples()
    }

    model = load_model(model_name)

    embeddings = []
    for row in chunks_df.itertuples():
        h = text_hash(row.text)
        key = (model_name, h)
        if key in cache_lookup:
            emb = cache_lookup[key]
        else:
            emb = model.encode(row.text, convert_to_numpy=True, normalize_embeddings=True)
            new_row = pd.DataFrame(
                [[model_name, h, emb.tolist()]],
                columns=["model", "text_hash", "embedding"]
            )
            cache_df = pd.concat([cache_df, new_row], ignore_index=True)
            cache_lookup[key] = emb
        embeddings.append(emb)

    # Persist cache
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    cache_df.to_parquet(CACHE_FILE, index=False)

    # Build FAISS index
    embeddings = np.vstack(embeddings).astype("float32")
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)  # Flat index, can replace with IVF later
    index.add(embeddings)
    FAISS_INDEX_FILE.parent.mkdir(parents=True, exist_ok=True)
    faiss.write_index(index, str(FAISS_INDEX_FILE))

    print(f"✅ Stored {len(embeddings)} embeddings in FAISS at {FAISS_INDEX_FILE}")
    return index

def main(input_file:Path = CHUNKS_FILE, model_name:str = EMBEDDING_MODEL):
    """
    Wrapper for orchestrator or standalone execution
    """
    embed_chunks(chunks_file=input_file, model_name=model_name)
    

# -------- ENTRYPOINT --------
if __name__ == "__main__":
    main()