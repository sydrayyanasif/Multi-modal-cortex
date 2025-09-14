import os
import fitz  # PyMuPDF
from docx import Document
import pptx # PowerPoint ke liye
import pandas as pd # Excel ke liye
from dotenv import load_dotenv

# .env file se API keys load karna
load_dotenv()

# --- Text Extractors ---

def get_docx_text(file_bytes):
    # Word document se text nikalne wala function
    doc = Document(file_bytes)
    return "\n".join([para.text for para in doc.paragraphs])

def get_pdf_text(file_bytes):
    # PDF file se text nikalne wala function
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    return "".join([page.get_text() for page in doc])

def get_pptx_text(file_bytes):
    # PowerPoint file se text nikalne wala function
    presentation = pptx.Presentation(file_bytes)
    text = ""
    for slide in presentation.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"
    return text

def get_xlsx_text(file_bytes):
    # Excel file ki sabhi sheets se text nikalne wala function
    df = pd.read_excel(file_bytes, sheet_name=None)
    text = ""
    for sheet_name, sheet_data in df.items():
        text += f"--- Sheet: {sheet_name} ka Content ---\n"
        text += sheet_data.to_string() + "\n\n"
    return text

# --- Master File Processing Function ---

def process_files_for_workspace(uploaded_files):
    # Yeh master function sabhi files ko process karke ek final text banata hai
    final_text = ""
    for file in uploaded_files:
        file_bytes = file
        # File ka extension (type) check karte hain
        file_extension = os.path.splitext(file.name)[1].lower()

        if file_extension == ".pdf":
            final_text += get_pdf_text(file_bytes.getvalue())
        elif file_extension == ".docx":
            final_text += get_docx_text(file_bytes)
        elif file_extension == ".pptx":
            final_text += get_pptx_text(file_bytes)
        elif file_extension == ".xlsx":
            final_text += get_xlsx_text(file_bytes)
        
        final_text += f"\n\n--- {file.name} ka content yahan khatam hua ---\n\n"
    return final_text