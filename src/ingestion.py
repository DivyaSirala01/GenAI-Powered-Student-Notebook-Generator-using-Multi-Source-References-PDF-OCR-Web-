import os
import json
from pathlib import Path
from typing import List
from helper import repair_pdf

from langchain.document_loaders import PyPDFLoader, WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from pdf2image import convert_from_path
from transformers import pipeline


from config import(
    PDF_DIR,
    REPAIRED_DIR,
    SCANS_DIR,
    URLS_FILE,
    RAW_DOCS_FILE
)

#OCR model (Hugging Face)
ocr_pipeline = pipeline("image-to-text", model="microsoft/trocr-base-handwritten")


#-------HELPERS-------
def load_pdfs(pdf_dir : Path):
    docs =[]
    for pdf in pdf_dir.glob("*.pdf"):
        repaired_pdf = repair_pdf(pdf, REPAIRED_DIR/pdf.name)
        loader = PyPDFLoader(str(repaired_pdf))
        pdf_docs = loader.load()
        # Add metadata
        for d in pdf_docs:
            d.metadata["source"] = "pdf"
            d.metadata["filename"] = pdf.name
        docs.extend(pdf_docs)
    return docs


#OCR detected files
def load_scans(scan_dir : Path):
    docs = []
    for scan in scan_dir.glob("*.pdf"):
    # Convert each page to image
        pages = convert_from_path(scan)
        for i, page in enumerate(pages, start=1):
            img_path = scan_dir/ f"page_{i}.png"
            page.save(img_path, "PNG")
            #RUN OCR
            text = ocr_pipeline(img_path)[0]["generated_text"]
            docs.append(
                {
                    "page_content": text,
                    "metadata": {
                        "source":"ocr",
                        "filename": scan.name,
                        "page" : i,
                    },
                }
            )
    return docs


def load_web(url_file:Path):
    docs=[]
    if not url_file.exists():
        return docs
    #Read URLs
    urls=[]
    with open(url_file, "r") as f:
        urls = [u.strip() for u in f.readlines() if u.strip() and u.strip().startswith("http")]
    if not urls:
        print("[load_web] No valid URLs found.")
        return docs
    
    #Load web docs
    loader = WebBaseLoader(urls)
    web_docs = loader.load()
    for d in web_docs:
        d.metadata["source"]="web"
    docs.extend(web_docs)
    return docs



def main(output_file:Path):
    all_docs=[]

    print("\nLoading PDFs\n")
    all_docs.extend(load_pdfs(PDF_DIR))

    print("\nLoading Scand(OCR)\n")
    #all_docs.extend(load_scans(SCANS_DIR))

    print("\nLoading Web URLS\n")
    all_docs.extend(load_web(URLS_FILE))

    #save raw documents
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        for i, doc in enumerate(all_docs):
            entry={
                "id": f"doc_{i}",
                "text": doc.page_content,
                "metadata": doc.metadata
            }
            f.write(json.dumps(entry, ensure_ascii=False)+"\n")

    print(f"\nLoaded {len(all_docs)} documents\n")


#Standalone execution
if __name__=="__main__":
    main(output_file=RAW_DOCS_FILE)
