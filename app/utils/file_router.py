from fastapi import UploadFile 

from app.utils.pdf_parser import extract_pdf 
from app.utils.docx_parser import extract_docx 

async def extract_text_from_file(file: UploadFile) -> str: 
    filename = file.filename.lower() 

    if filename.endswith(".pdf"): 
        return await extract_pdf(file) 
    elif filename.endswith(".docx"): 
        return await extract_docx(file) 
    else: 
        raise ValueError("Unsupported file format") 