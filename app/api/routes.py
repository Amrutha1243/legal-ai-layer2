from fastapi import APIRouter, UploadFile, File, Form
from app.core.schemas import AnalyzeRequest
from app.services.orchestrator import orchestrate
from app.utils.pdf_utils import extract_text_from_pdf

router = APIRouter()
@router.post("/analyze")
def analyze(request: AnalyzeRequest):
    return orchestrate(request)


@router.post("/analyze/pdf")
async def analyze(
    user_query: str = Form(None),
    user_location: str = Form(None),
    document_text: str = Form(None),
    pdf: UploadFile = File(None)
):
    # 🔹 If PDF uploaded → extract text
    if pdf:
        extracted_text = extract_text_from_pdf(pdf.file)
        request = AnalyzeRequest(
            user_query=user_query,
            document_text=extracted_text,
            user_location=user_location
        )
    else:
        request = AnalyzeRequest(
            user_query=user_query,
            document_text=document_text,
            user_location=user_location
        )

    return orchestrate(request)
