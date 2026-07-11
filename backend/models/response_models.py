"""
response_models.py

Pydantic Response Models
"""

from typing import List, Optional
from pydantic import BaseModel


# -----------------------------------------
# Upload Response
# -----------------------------------------

class UploadResponse(BaseModel):
    success: bool
    filename: str
    file_type: str
    message: str


# -----------------------------------------
# Plagiarism Response
# -----------------------------------------

class PlagiarismResponse(BaseModel):
    success: bool
    plagiarism_score: float
    matched_lines: int
    status: str


# -----------------------------------------
# AI Detection Response
# -----------------------------------------

class AIDetectionResponse(BaseModel):
    success: bool
    result: str
    confidence: float
    reason: Optional[str] = None


# -----------------------------------------
# Report Response
# -----------------------------------------

class ReportResponse(BaseModel):
    success: bool
    report_name: str
    download_url: str


# -----------------------------------------
# Complete Analysis Response
# -----------------------------------------

class AnalysisResponse(BaseModel):
    filename: str
    plagiarism_score: float
    matched_lines: int
    ai_result: str
    confidence: float
    overall_status: str


# -----------------------------------------
# Error Response
# -----------------------------------------

class ErrorResponse(BaseModel):
    success: bool = False
    error: str