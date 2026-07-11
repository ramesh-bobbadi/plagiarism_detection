"""
file_reader.py

Read text from TXT, PDF, DOCX and source code files.
"""

import os
from PyPDF2 import PdfReader
from docx import Document


class FileReader:

    @staticmethod
    def read_file(file_path):

        extension = os.path.splitext(file_path)[1].lower()

        if extension == ".txt":
            return FileReader.read_txt(file_path)

        elif extension == ".pdf":
            return FileReader.read_pdf(file_path)

        elif extension in [".doc", ".docx"]:
            return FileReader.read_docx(file_path)

        elif extension in [".java", ".py", ".cpp", ".c", ".js", ".ts", ".cs"]:
            return FileReader.read_code(file_path)

        else:
            raise Exception("Unsupported File Type")

    @staticmethod
    def read_txt(file_path):

        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    @staticmethod
    def read_pdf(file_path):

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    @staticmethod
    def read_docx(file_path):

        document = Document(file_path)

        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    @staticmethod
    def read_code(file_path):

        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()