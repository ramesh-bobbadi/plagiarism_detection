"""
paste_plagiarism.py

API for Paste Text / Code Plagiarism Detection
"""

from fastapi import APIRouter
from pydantic import BaseModel

from services.plagiarism_service import PlagiarismService
from services.code_plagiarism_service import CodePlagiarismService

router = APIRouter()


class PasteRequest(BaseModel):
    content1: str
    content2: str
    type: str   # "text" or "code"


@router.get("/")
def home():
    return {
        "message": "Paste Plagiarism API Working"
    }


@router.post("/")
def check_paste_plagiarism(request: PasteRequest):

    text1 = request.content1.strip()
    text2 = request.content2.strip()

    if not text1 or not text2:
        return {
            "error": "Both inputs are required."
        }

    # -------------------------
    # Document Plagiarism
    # -------------------------

    if request.type.lower() == "text":

        score = PlagiarismService.calculate_similarity(
            text1,
            text2
        )

        comparison = "Document"

    # -------------------------
    # Source Code Plagiarism
    # -------------------------

    elif request.type.lower() == "code":

        result = CodePlagiarismService.calculate_similarity(
            text1,
            text2
        )

        score = result["plagiarism_score"]

        comparison = "Source Code"

    else:

        return {
            "error": "Invalid type. Use 'text' or 'code'."
        }

    return {

        "comparison_type": comparison,
        "plagiarism_score": score,
        "status": "Completed"

    }