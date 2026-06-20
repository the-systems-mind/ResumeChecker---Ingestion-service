from fastapi import APIRouter, UploadFile, File 
from app.service.resume_Service import process_resume 

router = APIRouter()  #

@router.post("/resume/analyze") 
async def analyze_resume(file: UploadFile = File(...)): 
    result = await process_resume(file) 

    return { 
        "status": "success", 
        "data": result 
    } 