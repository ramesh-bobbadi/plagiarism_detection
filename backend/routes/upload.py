from fastapi import APIRouter, UploadFile, File
from services.file_service import FileService
from utils.file_reader import FileReader

router = APIRouter()


@router.get("/")
def upload_home():
    return {
        "message": "Upload API Working"
    }


@router.post("/")
async def upload_file(file: UploadFile = File(...)):

    # Save the uploaded file
    saved_path = await FileService.save_file(file)

    # Read the uploaded file
    extracted_text = FileReader.read_file(saved_path)

    return {
        "filename": file.filename,
        "saved_path": saved_path,
        "text": extracted_text,
        "message": "File uploaded successfully"
    }