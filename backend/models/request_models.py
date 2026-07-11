"""
request_models.py

Pydantic Request Models
"""

from typing import Optional
from pydantic import BaseModel


# -----------------------------------------
# Paste Content Request
# -----------------------------------------

class PasteContentRequest(BaseModel):
    content: str


# -----------------------------------------
# Text Plagiarism Request
# -----------------------------------------

class TextPlagiarismRequest(BaseModel):
    original_text: str
    submitted_text: str


# -----------------------------------------
# Code Plagiarism Request
# -----------------------------------------

class CodePlagiarismRequest(BaseModel):
    original_code: str
    submitted_code: str
    language: Optional[str] = "python"


# -----------------------------------------
# AI Detection Request
# -----------------------------------------

class AIDetectionRequest(BaseModel):
    content: str
    content_type: str  # code or text


# -----------------------------------------
# Report Request
# -----------------------------------------

class ReportRequest(BaseModel):
    filename: str
    plagiarism_score: float
    ai_result: str
    confidence: float