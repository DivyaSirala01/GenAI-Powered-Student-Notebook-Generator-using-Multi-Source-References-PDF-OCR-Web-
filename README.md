# 📘 GenAI-Powered Student Notebook Generator

*A multi-source RAG pipeline for generating structured student notes from PDFs, scanned documents, and websites.*

---

## 📖 Overview

This project builds a **student-friendly notebook** by processing **educational content** from:

* 📄 **PDF documents** (ebooks, NCERTs, study notes)
* 🖼️ **Scanned/OCR PDFs** (image-based study material)
* 🌐 **Websites** (reference articles, blogs, learning resources)

Using **LangChain**, **OpenAI GPT models**, and **FAISS embeddings**, the system retrieves and generates:

* ✍️ **Notes** (simplified explanations)
* 📌 **Examples** (real-life use cases)
* ❓ **Practice Questions**

The output is stored as structured JSONL and exported into a **student notebook** (`student_notebook.txt`).

---

## 📂 Project Structure

```bash
.
├── data
│   ├── pdfs/                # Raw PDFs (ebooks, documents)
│   │   ├── Natural_Resources.pdf
│   │   ├── Natural_Resources2.pdf
│   │   ├── Natural_Resources3.pdf
│   │   └── repaired/
│   ├── scans/               # OCR PDFs (image-based)
│   │   ├── class 5 ncert.pdf
│   │   └── My_notes1.pdf
│   ├── syllabus/            # Learning objectives
│   │   └── class5.yaml
│   ├── web/                 # Reference links
│   │   └── urls.txt
│   └── processed/           # Intermediate + output files
│       ├── raw_docs.jsonl
│       ├── clean_docs.jsonl
│       ├── chunks.jsonl
│       ├── retrieval.jsonl
│       ├── generation.jsonl
│       └── student_notebook.txt
│
├── src/                     # Source code
│   ├── config.py            # Configs (paths, keys, models)
│   ├── ingestion.py         # Step 1: Load PDFs, scans, and web links
│   ├── clean.py             # Step 2: Clean & normalize text
│   ├── chunk.py             # Step 3: Split into chunks
│   ├── embed.py             # Step 4: Embedding + FAISS vectorstore
│   ├── retrieval.py         # Step 5: Retrieval for objectives
│   ├── generation.py        # Step 6: LLM-based note generation
│   ├── notebook.py          # Step 7: Export final notebook
│   ├── helper.py            # Shared utilities
│   ├── main.py              # Workflow runner
│   
├── student_book/            # Virtual environment (venv)
├── requirements.txt         # Python dependencies
└── README.md                # Documentation
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/DivyaSirala01/GenAI-Powered-Student-Notebook-Generator-using-Multi-Source-References-PDF-OCR-Web-
cd GenAI-Student-Notebook
```

### 2. Create Virtual Environment

```bash
python3 -m venv student_book
source student_book/bin/activate   # Mac/Linux
student_book\Scripts\activate      # Windows
```

### 3. Install Requirements

```bash
pip install -r requirements.txt
```

### 4. Set Environment Variables

Create a `.env` file in project root:

```bash
OPENAI_API_KEY=your_api_key_here
OPENAI_API_BASE=https://api.openai.com/v1
```

---

Got it ✅ — since your project uses `main.py` as the **workflow orchestrator**, the `README.md` usage section should **only show one entrypoint** instead of running each step individually.

Here’s the updated **Usage section**:

---

## ▶️ Usage

### Step 1: Prepare Data

* Place **PDFs** in `data/pdfs/`
* Place **scanned PDFs** in `data/scans/`
* Add **web links** to `data/web/urls.txt`
* Define **syllabus objectives** in `data/syllabus/class5.yaml`

---

### Step 2: Run the Pipeline

Simply run:

```bash
python src/main.py
```

This will automatically execute the entire workflow:

1. **Ingestion** → Load PDFs, OCR scans, and web data
2. **Cleaning** → Normalize text
3. **Chunking** → Split into smaller passages
4. **Embedding** → Store in FAISS vector database
5. **Retrieval** → Match syllabus objectives with relevant content
6. **Generation** → Create notes, examples, and practice questions
7. **Notebook Export** → Save final notebook

---

### Step 3: View Output

The generated files will be saved in:

```
data/processed/
├── generation.jsonl      # Structured JSON output
└── student_notebook.txt  # Final student-friendly notebook
```

---

## 📘 Example Output

```txt
### Chapter: Natural Resources
Section: S1
Objective: Understand the meaning of natural resources.

Notes:
Natural resources are things that come from nature and are used by people. We do not create these resources; we find them on Earth. Examples include air, water, land, and trees.

Examples:
- Water is a natural resource that we drink and use for cooking.
- Trees are a natural resource that provide wood for building and paper.

Practice Question: What is one example of a natural resource and how do we use it?
==================================================
```

---

## 📦 Requirements

* Python 3.10+
* OpenAI API (GPT-4o / GPT-4o-mini recommended)
* Dependencies (`requirements.txt`):

  * `langchain`
  * `langchain-openai`
  * `pypdf`
  * `pytesseract`
  * `faiss-cpu`
  * `beautifulsoup4`
  * `requests`

---

## 🛡️ Roadmap

* [ ] Support **DOCX and PPT ingestion**
* [ ] Export in **Markdown / PDF / DOCX** formats
* [ ] Teacher **dashboard UI**
* [ ] Multi-language support
* [ ] Integration with **classroom LMS**

---

## 🤝 Contributing

Contributions are welcome!

* Open an issue for bugs/features
* Submit a PR for improvements

---

## 📜 License

MIT License.

---