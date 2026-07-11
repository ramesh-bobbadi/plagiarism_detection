from fastapi import APIRouter, UploadFile, File
from services.file_service import FileService
from services.plagiarism_service import PlagiarismService
from utils.file_reader import FileReader

router = APIRouter()


@router.get("/")
def plagiarism_home():
    return {
        "message": "Plagiarism API Working"
    }


@router.post("/")
async def check_plagiarism(
    file1: UploadFile = File(...),
    file2: UploadFile = File(...)
):

    # Save uploaded files
    path1 = await FileService.save_file(file1)
    path2 = await FileService.save_file(file2)

    # Read text from both files
    text1 = FileReader.read_file(path1)
    text2 = FileReader.read_file(path2)

    # Calculate similarity
    score = PlagiarismService.calculate_similarity(text1, text2)

    return {
        "file1": file1.filename,
        "file2": file2.filename,
        "plagiarism_score": score
    }