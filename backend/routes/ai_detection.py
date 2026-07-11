"""
ai_detection.py

API for AI Detection (Documents + Source Code)
"""

import os
from fastapi import APIRouter, UploadFile, File

from services.file_service import FileService
from services.ai_code_service import AICodeService
from services.ai_text_service import AITextService
from utils.file_reader import FileReader

router = APIRouter()


@router.get("/")
def ai_home():
    return {
        "message": "AI Detection API Working"
    }


@router.post("/")
async def detect_ai(file: UploadFile = File(...)):

    # Save uploaded file
    file_path = await FileService.save_file(file)

    # Read file content
    content = FileReader.read_file(file_path)

    # Get file extension
    extension = os.path.splitext(file.filename)[1].lower()

    # Source Code Files
    code_extensions = [
        ".py",
        ".java",
        ".cpp",
        ".c",
        ".js",
        ".cs",
        ".ts"
    ]

    # Document Files
    text_extensions = [
        ".txt",
        ".pdf",
        ".doc",
        ".docx"
    ]

    # -------------------------------
    # Detect AI in Source Code
    # -------------------------------
    if extension in code_extensions:

        result = AICodeService.detect(content)

        file_type = "Source Code"

    # -------------------------------
    # Detect AI in Documents
    # -------------------------------
    elif extension in text_extensions:

        result = AITextService.detect(content)

        file_type = "Document"

    else:

        return {
            "filename": file.filename,
            "error": "Unsupported file type"
        }

    # -------------------------------
    # Response
    # -------------------------------

    return {

        "filename": file.filename,
        "file_type": file_type,
        "ai_detection": result["ai_detection"],
        "confidence": result["confidence"],
        "ai_score": result["ai_score"],
        "reasons": result["reasons"]

    }