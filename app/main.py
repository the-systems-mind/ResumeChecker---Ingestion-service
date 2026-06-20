from fastapi import FastAPI 
from app.api.routes import resume 

app = FastAPI( 
    title="AI Resume Analyzer",
    debug=True) #

app.include_router(resume.router)  #