
import sys
import os
import tempfile
from pathlib import Path

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException,
    Request,
    Header,
    Body
)

from fastapi.responses import JSONResponse, Response

# Make resume_processor imports work
PYTHON_SERVICE_DIR = str(Path(__file__).resolve().parent)

if PYTHON_SERVICE_DIR not in sys.path:
    sys.path.insert(0, PYTHON_SERVICE_DIR)

from resume_processor.extractor import extract_text_from_pdf
from resume_processor.advanced_resume_analyzer import analyze_resume
from resume_processor.job_comparator import compare_all_job_roles
from resume_processor.learning_recommender import recommend_learning
from resume_processor.pdf_report_generator import (
    generate_dashboard_pdf_report
)


# Create FastAPI application
app = FastAPI(
    title="Career Intelligence Platform API",
    description="API for resume analysis and career recommendations",
    version="1.0.0"
)

# Maximum upload size: 5 MB
MAX_FILE_SIZE = 5 * 1024 * 1024


# --------------------------------------------------
# COMMON ANALYSIS RESPONSE
# --------------------------------------------------

def build_analysis_response(analysis, filename):

    extracted_skills = analysis["all_skills"]

    # Compare resume against all available job roles
    career_recommendations = compare_all_job_roles(
        extracted_skills
    )

    # Find the highest matching career
    best_match = (
        career_recommendations[0]
        if career_recommendations
        else None
    )

    # Generate learning recommendations
    learning_recommendations = []

    if best_match:
        missing_skills = best_match.get(
            "missing_skills", []
        )

        learning_recommendations = recommend_learning(
            missing_skills
        )

    # Calculate roadmap statistics
    high_priority_count = sum(
        1 for item in learning_recommendations
        if item.get("priority") == "High"
    )

    medium_priority_count = sum(
        1 for item in learning_recommendations
        if item.get("priority") == "Medium"
    )

    roadmap_summary = {
        "target_role": (
            best_match.get("job_role")
            if best_match
            else "No career selected"
        ),

        "total_skills_to_learn": len(
            learning_recommendations
        ),

        "high_priority_skills": high_priority_count,

        "medium_priority_skills": medium_priority_count
    }

    # Final API response
    return {
        "message": "Resume analyzed successfully!",
        "filename": filename,
        "status": "Success",

        # Resume skills
        "total_skills": analysis["statistics"]["total_skills"],
        "extracted_skills": extracted_skills,
        "categorized_skills": analysis["categorized_skills"],
        "skill_statistics": analysis["statistics"],
        "skill_context": analysis["skill_context"],
        "skill_strength": analysis["skill_strength"],

        # Career recommendations
        "career_recommendations": career_recommendations,
        "best_match": best_match,

        # Learning roadmap
        "learning_recommendations": learning_recommendations,
        "roadmap_summary": roadmap_summary
    }


# --------------------------------------------------
# HOME ROUTE
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Welcome to Career Intelligence Platform API!",
        "status": "Running"
    }


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------

@app.get("/health")
def health_check():

    return {
        "status": "Healthy",
        "message": "API is working properly."
    }


# --------------------------------------------------
# PDF VALIDATION
# --------------------------------------------------

def validate_pdf_content(file_content, filename):

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required."
        )

    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File too large. Maximum allowed size is 5 MB."
        )

    if not file_content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file. Please upload a valid PDF."
        )


# --------------------------------------------------
# SAVE MULTIPART PDF
# --------------------------------------------------

async def save_uploaded_pdf(file: UploadFile):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required."
        )

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Please upload a PDF."
        )

    file_content = await file.read()

    validate_pdf_content(file_content, file.filename)

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    )

    try:
        temp_file.write(file_content)
        return temp_file.name

    finally:
        temp_file.close()


# --------------------------------------------------
# UPLOAD RESUME API
# --------------------------------------------------

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    temp_path = None

    try:
        temp_path = await save_uploaded_pdf(file)

        extracted_text = extract_text_from_pdf(temp_path)

        if not extracted_text or not extracted_text.strip():
            raise HTTPException(
                status_code=422,
                detail="No readable text found in the PDF."
            )

        return {
            "message": "Resume uploaded successfully!",
            "filename": file.filename,
            "status": "Success",
            "total_characters": len(extracted_text),
            "extracted_text": extracted_text
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Resume upload failed: {str(error)}"
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

        await file.close()


# --------------------------------------------------
# MULTIPART ANALYZE RESUME API
# --------------------------------------------------

@app.post("/analyze-resume")
async def analyze_resume_api(file: UploadFile = File(...)):

    temp_path = None

    try:
        temp_path = await save_uploaded_pdf(file)

        analysis = analyze_resume(temp_path)

        return build_analysis_response(
            analysis,
            file.filename
        )

    except HTTPException:
        raise

    except Exception as error:
        print("ANALYSIS ERROR:", str(error))

        raise HTTPException(
            status_code=500,
            detail=f"Resume analysis failed: {str(error)}"
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

        await file.close()


# --------------------------------------------------
# RAW PDF ANALYSIS API
# --------------------------------------------------

@app.post("/analyze-resume-raw")
async def analyze_resume_raw(
    request: Request,
    x_filename: str = Header(default="resume.pdf")
):

    temp_path = None

    try:
        print("\n========== REQUEST DEBUG ==========")

        print(
            "Content-Type:",
            request.headers.get("content-type")
        )

        print(
            "Content-Length:",
            request.headers.get("content-length")
        )

        print(
            "Transfer-Encoding:",
            request.headers.get("transfer-encoding")
        )

        file_content = await request.body()

        print(
            "Received body length:",
            len(file_content)
        )

        print("===================================")

        filename = os.path.basename(
            x_filename.replace("\\", "/")
        )

        content_type = request.headers.get(
            "content-type", ""
        ).split(";")[0].strip().lower()

        if content_type != "application/pdf":
            raise HTTPException(
                status_code=415,
                detail="Content-Type must be application/pdf."
            )

        validate_pdf_content(file_content, filename)

        temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        )

        try:
            temp_file.write(file_content)
            temp_path = temp_file.name

        finally:
            temp_file.close()

        print("Starting resume analysis...")

        analysis = analyze_resume(temp_path)

        print("Resume analysis completed successfully.")

        return build_analysis_response(
            analysis,
            filename
        )

    except HTTPException:
        raise

    except Exception as error:
        print("RAW ANALYSIS ERROR:", str(error))

        raise HTTPException(
            status_code=500,
            detail=f"Resume analysis failed: {str(error)}"
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


# --------------------------------------------------
# DOWNLOAD PDF REPORT API
# --------------------------------------------------

@app.post("/download-report")
async def download_report(
    analysis_data: dict = Body(...)
):

    try:
        if not analysis_data:
            raise HTTPException(
                status_code=400,
                detail="Analysis data is required."
            )

        print("\nGenerating PDF report...")

        # Generate PDF using the dashboard analysis data
        pdf_bytes = generate_dashboard_pdf_report(
            analysis_data
        )

        if not pdf_bytes:
            raise HTTPException(
                status_code=500,
                detail="PDF report generation failed."
            )

        print("PDF report generated successfully.")

        # Return PDF as downloadable response
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={
                "Content-Disposition":
                    'attachment; filename="career_intelligence_report.pdf"'
            }
        )

    except HTTPException:
        raise

    except Exception as error:
        print("PDF GENERATION ERROR:", str(error))

        raise HTTPException(
            status_code=500,
            detail=f"PDF generation failed: {str(error)}"
        )


# --------------------------------------------------
# GLOBAL ERROR HANDLER
# --------------------------------------------------

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):

    print("GLOBAL ERROR:", str(exc))

    return JSONResponse(
        status_code=500,
        content={
            "status": "Error",
            "message": "An unexpected server error occurred."
        }
    )
