#-------CONFIG---------
from pathlib import Path
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI

# ----------------- Directories -----------------
BASE_DIR = Path(__file__).resolve().parent.parent  # Project root
DATA_DIR = BASE_DIR / "data"

PDF_DIR = DATA_DIR / "pdfs"
REPAIRED_DIR = PDF_DIR/"repaired"
REPAIRED_DIR.mkdir(exist_ok=True)

SCANS_DIR = DATA_DIR / "scans"
WEB_DIR = DATA_DIR / "web"
PROCESSED_DIR = DATA_DIR / "processed"
CACHE_DIR = BASE_DIR / ".cache"
INDEX_DIR = BASE_DIR / ".index/faiss"

CACHE_DIR.mkdir(parents=True, exist_ok=True)
INDEX_DIR.mkdir(parents=True, exist_ok=True)

TMP_DIR = DATA_DIR / "tmp"

# ----------------- Files -----------------
URLS_FILE = WEB_DIR / "urls.txt"
RAW_DOCS_FILE = PROCESSED_DIR / "raw_docs.jsonl"
CLEAN_DOCS_FILE = PROCESSED_DIR / "clean_docs.jsonl"
CHUNKS_FILE = PROCESSED_DIR / "chunk_store.jsonl"
EMBEDDINGS_FILE = CACHE_DIR / "embeddings.parquet"

# Retrieval data
SYLLABUS_FILE = DATA_DIR / "syllabus" / "class5.yaml"
RETRIEVAL_FILE = PROCESSED_DIR / "retrieval.jsonl"
TOP_K = 3 #top 3 chunks

CACHE_FILE = CACHE_DIR / "embeddings.parquet"
CHUNKS_FILE = Path("data/processed/chunks.jsonl")
FAISS_INDEX_FILE = INDEX_DIR / "faiss.index"


# Generated Data
GENERATED_FILE = PROCESSED_DIR / "generation.jsonl"
STUDENT_NOTEBOOK_FILE = PROCESSED_DIR/"student_notebook.txt"

#BM25_FILE = INDEX_DIR / "bm25.pkl"

# ----------------- PDF / OCR -----------------
#PDF2IMAGE_DPI = 300
#TESSERACT_LANG = "eng"  # language for OCR

# ----------------- Embeddings / FAISS -----------------
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"  # or HF/OpenAI model

# ----------------- Chunking -----------------
CHUNK_SIZE = 500  # tokens / words
CHUNK_OVERLAP = 50  # tokens / words

# ----------------- Logging -----------------
#SLOGGING_LEVEL = "INFO"


#------------ Initialize LLM CLIENT ------------
load_dotenv()
api_key=os.getenv("OPENAI_API_KEY")

MODEL_NAME = "gpt-4o-mini"
TEMPERATURE = 0.7

llm = ChatOpenAI(
    model = MODEL_NAME,
    temperature = TEMPERATURE,
    openai_api_key = api_key
)