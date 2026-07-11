"""
app.py

Main entry point for the Plagiarism & AI Detection System
"""

import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ---------------------------------------------------
# Import API Routers
# ---------------------------------------------------

from routes.upload import router as upload_router
from routes.plagiarism import router as plagiarism_router
from routes.code_plagiarism import router as code_plagiarism_router
from routes.paste_plagiarism import router as paste_plagiarism_router
from routes.ai_detection import router as ai_router
from routes.report import router as report_router

# ---------------------------------------------------
# Create Required Folders
# ---------------------------------------------------

os.makedirs("uploads", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("database", exist_ok=True)

# ---------------------------------------------------
# Create FastAPI App
# ---------------------------------------------------

app = FastAPI(
    title="Plagiarism & AI Detection API",
    description="""
API for

• File Upload
• Text Upload
• Document Plagiarism Detection
• Source Code Plagiarism Detection
• Paste Text/Code Plagiarism Detection
• AI Code Detection
• AI Text Detection
• Report Generation
""",
    version="1.0.0"
)

# ---------------------------------------------------
# Enable CORS
# ---------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------
# Register API Routers
# ---------------------------------------------------

# Upload
app.include_router(
    upload_router,
    prefix="/upload",
    tags=["Upload"]
)

# Document Plagiarism
app.include_router(
    plagiarism_router,
    prefix="/plagiarism",
    tags=["Document Plagiarism"]
)

# Source Code Plagiarism
app.include_router(
    code_plagiarism_router,
    prefix="/code-plagiarism",
    tags=["Code Plagiarism"]
)

# Paste Text / Code Plagiarism
app.include_router(
    paste_plagiarism_router,
    prefix="/paste-plagiarism",
    tags=["Paste Plagiarism"]
)

# AI Detection
app.include_router(
    ai_router,
    prefix="/ai",
    tags=["AI Detection"]
)

# Report
app.include_router(
    report_router,
    prefix="/report",
    tags=["Report"]
)

# ---------------------------------------------------
# Root Endpoint
# ---------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Welcome to Plagiarism & AI Detection API",
        "status": "Running",
        "version": "1.0.0"
    }

# ---------------------------------------------------
# Health Check
# ---------------------------------------------------

@app.get("/health")
def health():

    return {
        "server": "Online",
        "api": "Working",
        "database": "Ready"
    }

# ---------------------------------------------------
# Run Server
# ---------------------------------------------------

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "app:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )