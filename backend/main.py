from fastapi import FastAPI, UploadFile, File
from backend.schemas import AssessmentRequest, AssessmentResponse
from backend.model_loader import load_model
from backend.config import THRESHOLD
from src.assessment.assessment_engine import assess_child
import pandas as pd
import shutil
import os
from src.pipeline.full_pipeline import run_full_pipeline
from fastapi.responses import FileResponse
from src.reporting.report_generator import generate_pdf_report
import uuid

app = FastAPI(title="DysDiTect Clinical API")

@app.on_event("startup")
def startup_event():
    load_model()

@app.get("/health")
def health_check():
    return {"status": "DysDiTect backend running"}

@app.post("/assess")
def assess_child_api(request: AssessmentRequest):
    model = load_model()

    # 🔹 Get exact feature names used during model training
    feature_names = model.feature_names_in_

    # 🔹 Validate feature length
    if len(request.features) != len(feature_names):
        return {
            "error": f"Expected {len(feature_names)} features, but got {len(request.features)}"
        }

    # 🔹 Map incoming list to correct training feature names
    feature_dict = dict(zip(feature_names, request.features))

    # 🔹 Add required metadata fields for your pipeline
    feature_dict["subject_id"] = "api_input"
    feature_dict["label"] = 0  # dummy label (not used in prediction)

    # Convert to pandas Series (expected by assessment_engine)
    sample_series = pd.Series(feature_dict)

    # Run full assessment pipeline
    result = assess_child(model, sample_series)

    return {
        "probability": round(result["probability"], 3),
        "risk_level": result["risk_level"],
        "behaviour_findings": result["findings"]
    }

@app.post("/full-assessment")
async def full_assessment(
    handwriting_image: UploadFile = File(...),
    eye_data: UploadFile = File(...)
):
    model = load_model()

    # Create temp folder
    os.makedirs("temp", exist_ok=True)

    image_path = os.path.join("temp", handwriting_image.filename)
    eye_path = os.path.join("temp", eye_data.filename)

    # Save uploaded files
    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(handwriting_image.file, buffer)

    with open(eye_path, "wb") as buffer:
        shutil.copyfileobj(eye_data.file, buffer)

    # Run full pipeline
    result = run_full_pipeline(model, image_path, eye_path)

    return {
        "probability": round(result["probability"], 3),
        "risk_level": result["risk_level"],
        "behaviour_findings": result["findings"]
    }

@app.post("/generate-report")
def generate_report(request: AssessmentRequest):

    model = load_model()

    # Prepare features using model feature names
    feature_names = model.feature_names_in_

    feature_dict = dict(zip(feature_names, request.features))
    feature_dict["subject_id"] = "api_input"
    feature_dict["label"] = 0

    sample_series = pd.Series(feature_dict)

    result = assess_child(model, sample_series)

    # Generate unique filename
    filename = f"reports/report_{uuid.uuid4().hex}.pdf"

    pdf_path = generate_pdf_report(result, filename)

    return FileResponse(
        path=pdf_path,
        filename="DysDiTect_Assessment_Report.pdf",
        media_type="application/pdf"
    )