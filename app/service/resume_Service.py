from app.utils.file_router import extract_text_from_file
from app.rag.retriever import retrieve_context
from app.service.llm_service import analyze_resume_with_llm

async def process_resume(file):

    print("\n===== STEP 1 =====")
    print("Extracting Resume")

    text = await extract_text_from_file( #
        file
    )

    print("Resume Extracted Successfully")

    print("\n===== STEP 2 =====")
    print("Retrieving Matching Jobs")

    rag_result = retrieve_context(
        text
    )

    matched_jobs = rag_result[
        "matched_jobs"
    ]

    print("\n===== STEP 3 =====")
    print("Calling Gemini")

    result = analyze_resume_with_llm(
        text=text,
        matched_jobs=matched_jobs
    )

    print("Analysis Completed")

    return {
        "analysis": result,
        "matched_jobs": matched_jobs
    }