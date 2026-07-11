"""
file_service.py
"""

import os
import shutil
from fastapi import UploadFile
from config import UPLOAD_FOLDER


class FileService:

    @staticmethod
    async def save_file(file: UploadFile):

        file_path = os.path.join(UPLOAD_FOLDER, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return file_path

    @staticmethod
    def delete_file(file_path):

        if os.path.exists(file_path):
            os.remove(file_path)