"""
code_plagiarism.py

API for Source Code Plagiarism Detection
"""

from fastapi import APIRouter, UploadFile, File
from services.file_service import FileService
from services.code_plagiarism_service import CodePlagiarismService
from utils.file_reader import FileReader

router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "Code Plagiarism API Working"
    }


@router.post("/")
async def check_code_plagiarism(
    file1: UploadFile = File(...),
    file2: UploadFile = File(...)
):

    # Save uploaded files
    path1 = await FileService.save_file(file1)
    path2 = await FileService.save_file(file2)

    # Read source code
    code1 = FileReader.read_file(path1)
    code2 = FileReader.read_file(path2)

    # Calculate similarity
    result = CodePlagiarismService.calculate_similarity(
        code1,
        code2
    )

    return {
        "student_file": file1.filename,
        "reference_file": file2.filename,
        "plagiarism_score": result["plagiarism_score"],
        "comparison_type": result["comparison_type"],
        "status": result["status"]
    }