import json

from google import genai

from app.core.config import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY) #


def analyze_resume_with_llm(
        text: str,
        matched_jobs: list #1
) -> dict:

    prompt = f"""
You are an expert career consultant.

Analyze the resume against the matching jobs retrieved from the job database.

Matching Jobs:

{json.dumps(matched_jobs, indent=2)}

Resume:

{text}

Instructions:
1. Evaluate how well the resume matches the retrieved jobs.
2. Score the resume out of 10 for:
   - overall
   - skills
   - experience
   - education
3. Identify the most suitable roles from the retrieved jobs.
4. Explain why those roles are suitable.
5. Suggest improvements to increase the chances of getting shortlisted.
6. Extract structured information from the resume.

Return ONLY valid JSON.

Format:

{{
  "score": {{
    "overall": 0,
    "skills": 0,
    "experience": 0,
    "education": 0
  }},

  "eligible_roles": [
    {{
      "role": "",
      "confidence": 0.0,
      "reason": ""
    }}
  ],

  "improvements": [],

  "structured_resume": {{
    "name": "",
    "skills": [],
    "experience": [],
    "education": []
  }}
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    content = response.text.strip()

    print("\n===== RAW GEMINI RESPONSE =====")
    print(content)

    if content.startswith("```"): #
        content = content.replace(
            "```json",
            ""
        )
        content = content.replace(
            "```",
            ""
        )
        content = content.strip()

    try:
        return json.loads(content)

    except Exception as e:

        print("\n===== JSON PARSE ERROR =====")
        print(e)

        print("\n===== RESPONSE CONTENT =====")
        print(content)

        raise