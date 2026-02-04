import os
import json
from google import genai

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing. Check environment variables.")

client = genai.Client(api_key=API_KEY)


# --------------------------------------------------
# 1. DOCUMENT CLASSIFICATION (FAST, RULE-BASED)
# --------------------------------------------------
def classify_document(document_text: str):
    text = document_text.lower()

    if "employment" in text or "employee" in text:
        return {"document_type": "Employment Agreement", "confidence": 0.85}

    if "rent" in text or "lease" in text:
        return {"document_type": "Rental Agreement", "confidence": 0.83}

    if "legal notice" in text:
        return {"document_type": "Legal Notice", "confidence": 0.90}

    return {"document_type": "Unknown", "confidence": 0.60}


# --------------------------------------------------
# 2. DOCUMENT SUMMARIZATION (GEMINI — WORKING)
# --------------------------------------------------
def summarize_document(document_text: str, document_type: str):
    print(">>> USING GEMINI 2.5 FLASH")

    prompt = f"""
You are a legal assistant.

Explain the following legal document in VERY SIMPLE English.
Preserve legal meaning.
DO NOT give legal advice.

Return STRICT JSON with keys:
- what_this_document_is
- who_is_involved
- what_it_means_for_you
- important_points (list)

Document type: {document_type}

Document:
{document_text[:4000]}
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        

        text = response.text.strip()
        
        return json.loads(text)

    except Exception as e:
        print(">>> GEMINI FALLBACK:", e)
        return {
            "what_this_document_is": f"This document is a {document_type}.",
            "who_is_involved": "The document involves the mentioned parties.",
            "what_it_means_for_you": "This document explains your rights and duties.",
            "important_points": [
                "Read clauses carefully",
                "There may be legal obligations",
                "Do not ignore deadlines"
            ]
        }


# --------------------------------------------------
# 3. ACTION EXTRACTION (DETERMINISTIC)
# --------------------------------------------------
def extract_actions(document_text: str, document_type: str):
    actions = []
    text = document_text.lower()

    if document_type == "Employment Agreement":
        if "notice" in text:
            actions.append("Give notice before resignation")
        if "salary" in text:
            actions.append("Check salary payment terms")
        actions.append("Follow termination rules")

    elif document_type == "Rental Agreement":
        actions.append("Pay rent on time")
        actions.append("Understand deposit rules")

    elif document_type == "Legal Notice":
        actions.append("Respond within time limit")
        actions.append("Consult a lawyer if needed")

    else:
        actions.append("Review document carefully")

    return actions
