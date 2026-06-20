import docx 

from fastapi import UploadFile 

async def extract_docx(file: UploadFile) -> str: 
    doc = docx.Document(file.file) 
    return "\n".join([para.text for para in doc.paragraphs]) 