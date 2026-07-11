"""
config.py

Configuration file for the Plagiarism & AI Detection System
"""

import os

# --------------------------------------------------
# Project Paths
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
REPORT_FOLDER = os.path.join(BASE_DIR, "reports")
DATABASE_FOLDER = os.path.join(BASE_DIR, "database")

DATABASE_NAME = "plagiarism.db"
DATABASE_PATH = os.path.join(DATABASE_FOLDER, DATABASE_NAME)

# --------------------------------------------------
# Allowed File Types
# --------------------------------------------------

ALLOWED_EXTENSIONS = {
    ".txt",
    ".pdf",
    ".docx",
    ".doc",
    ".java",
    ".py",
    ".cpp",
    ".c",
    ".js",
    ".ts",
    ".cs"
}

# --------------------------------------------------
# Upload Settings
# --------------------------------------------------

MAX_FILE_SIZE = 20 * 1024 * 1024   # 20 MB

# --------------------------------------------------
# Plagiarism Settings
# --------------------------------------------------

SIMILARITY_THRESHOLD = 70      # Percentage

# --------------------------------------------------
# AI Detection Settings
# --------------------------------------------------

AI_CONFIDENCE_THRESHOLD = 80

# --------------------------------------------------
# Supported Programming Languages
# --------------------------------------------------

SUPPORTED_CODE_FILES = [
    ".java",
    ".py",
    ".cpp",
    ".c",
    ".js",
    ".ts",
    ".cs"
]

# --------------------------------------------------
# Supported Document Files
# --------------------------------------------------

SUPPORTED_DOCUMENTS = [
    ".txt",
    ".pdf",
    ".doc",
    ".docx"
]

# --------------------------------------------------
# Report Settings
# --------------------------------------------------

REPORT_FORMAT = "pdf"

# --------------------------------------------------
# Create Required Folders Automatically
# --------------------------------------------------

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)
os.makedirs(DATABASE_FOLDER, exist_ok=True)