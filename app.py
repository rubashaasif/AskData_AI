
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
import logging

from analysis import analyze_dataset
from ai_service import ask_ai


app = FastAPI(
    title="AskData AI",
    description="AI Powered Data Analysis System",
    version="1.0.0"
)


# Basic logging
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# Store the latest uploaded dataset analysis
latest_analysis = None


@app.get("/")
def home():

    logger.info("Home endpoint accessed")

    return {
        "message": "Welcome to AskData AI"
    }


@app.get("/health")
def health():

    logger.info("Health endpoint accessed")

    return {
        "status": "Application is running"
    }


@app.post("/upload")
def upload_dataset(file: UploadFile = File(...)):

    global latest_analysis

    logger.info("Dataset upload requested")

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed"
        )

    try:

        result = analyze_dataset(file.file)

        latest_analysis = result

        logger.info("Dataset analyzed successfully")

        return {
            "message": "Dataset uploaded and analyzed successfully",
            "filename": file.filename,
            "analysis": result
        }

    except Exception:

        logger.exception("Dataset analysis failed")

        raise HTTPException(
            status_code=400,
            detail="Unable to analyze this CSV file"
        )

    finally:
        file.file.close()


class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QuestionRequest):

    logger.info("AI question received")

    if latest_analysis is None:
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV dataset first"
        )

    try:

        answer = ask_ai(
            request.question,
            latest_analysis
        )

        logger.info("AI response generated")

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception:

        logger.exception("AI request failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to generate AI response"
        )
