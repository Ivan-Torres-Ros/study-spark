from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import PyPDF2
import io
import json
from typing import List, Dict, Any

# Initialize FastAPI app
app = FastAPI(
    title="StudySpark API",
    description="API para procesar PDFs y generar resúmenes y cuestionarios con IA",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class TopicSummary(BaseModel):
    title: str
    summary: str
    keyPoints: List[str]

class QuizQuestion(BaseModel):
    question: str
    options: List[str]
    correctAnswer: int
    explanation: str

class Quiz(BaseModel):
    questions: List[QuizQuestion]

class Summary(BaseModel):
    topics: List[TopicSummary]

class ProcessResponse(BaseModel):
    summary: Summary
    quiz: Quiz

def extract_text_from_pdf(file_content: bytes) -> str:
    """Extract text from a PDF file"""
    try:
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing PDF: {str(e)}")

def generate_mock_summary(text: str) -> Summary:
    """Generate a mock summary for demonstration"""
    # Split text into approximate sections
    words = text.split()
    chunk_size = len(words) // 3 if len(words) > 100 else len(words)
    
    topics = []
    for i in range(min(3, len(words) // chunk_size + 1)):
        start_idx = i * chunk_size
        end_idx = min((i + 1) * chunk_size, len(words))
        chunk = " ".join(words[start_idx:end_idx])
        
        topics.append(TopicSummary(
            title=f"Topic {i + 1}",
            summary=f"This is a summary of the document content. Relevant text has been extracted: {chunk[:200]}...",
            keyPoints=[
                "Important key point",
                "Relevant information",
                "Fundamental concept"
            ]
        ))
    
    return Summary(topics=topics)

def generate_mock_quiz() -> Quiz:
    """Generate a mock quiz for demonstration"""
    questions = [
        QuizQuestion(
            question="What type of document was processed?",
            options=["PDF", "Word", "Plain text", "Image"],
            correctAnswer=0,
            explanation="A PDF file containing study material was processed."
        ),
        QuizQuestion(
            question="Was the document processed successfully?",
            options=["Yes", "No", "Partially", "Cannot be determined"],
            correctAnswer=0,
            explanation="The document was processed successfully and is ready for study."
        ),
        QuizQuestion(
            question="How many main topics were identified?",
            options=["1", "2", "3", "4"],
            correctAnswer=2,
            explanation="3 main topics were identified in the processed document."
        )
    ]
    
    return Quiz(questions=questions)

@app.get("/")
async def root():
    return {"message": "StudySpark API - Your intelligent study assistant"}

@app.post("/process", response_model=ProcessResponse)
async def process_pdf(file: UploadFile = File(...)):
    """Process a PDF and generate summary and quiz"""
    
    # Validate file type
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    try:
        # Read file content
        file_content = await file.read()
        
        # Extract text from PDF
        text = extract_text_from_pdf(file_content)
        
        if not text.strip():
            raise HTTPException(status_code=400, detail="Could not extract text from PDF")
        
        # Generate mock summary
        summary = generate_mock_summary(text)
        
        # Generate mock quiz
        quiz = generate_mock_quiz()
        
        return ProcessResponse(summary=summary, quiz=quiz)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "StudySpark API running correctly"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
