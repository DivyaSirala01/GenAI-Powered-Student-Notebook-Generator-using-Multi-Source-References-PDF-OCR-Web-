import subprocess
from pathlib import Path

# Helper function to repair pdf
def repair_pdf(input_pdf : Path, output_pdf : Path) -> Path:
    """
    Repairs a PDF using ghostscript.

    Args:
        input_pdf (Path): Path to the original PDF.
        output_pdf (Path): Path to save the repaired PDF.
    
    Returns:
        Path: The path to the repaired PDF (or original if repair fails).
 
    """
    try:
        # Handle spaces in filename
        if " " in input_pdf.name:
            safe_name = input_pdf.name.replace(" ", "_")
            safe_path = input_pdf.with_name(safe_name)
            input_pdf.rename(safe_path)
            input_pdf= safe_path
            output_pdf = output_pdf.with_name(safe_name)

        # Run Ghostscipt to repair PDF
        subprocess.run([
            "gs",
            "-o", str(output_pdf),
            "-sDEVICE=pdfwrite",
            "-dPDFSETTINGS=/prepress",
            str(input_pdf)
        ],check=True)
        print(f"Repaired PDF Saved : {output_pdf.name}")
        return output_pdf
    except subprocess.CalledProcessError as e:
        print(f"Failed to repair {input_pdf.name} : {e}")
        return input_pdf
