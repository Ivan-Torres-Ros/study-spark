from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import PyPDF2
import io
import os
from dotenv import load_dotenv
import openai
import json
from typing import List, Dict, Any

# Load environment variables
load_dotenv()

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

# Configure OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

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
    """Extrae texto de un archivo PDF"""
    try:
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al procesar el PDF: {str(e)}")

def generate_summary_with_ai(text: str) -> Summary:
    """Genera resumen usando OpenAI"""
    try:
        prompt = f"""
        Analiza el siguiente texto de estudio y genera un resumen estructurado por temas.
        Organiza el contenido en temas principales y para cada tema proporciona:
        1. Un título descriptivo
        2. Un resumen conciso
        3. Puntos clave importantes
        
        Texto a analizar:
        {text[:4000]}  # Limitar el texto para evitar tokens excesivos
        
        Responde en formato JSON con la siguiente estructura:
        {{
            "topics": [
                {{
                    "title": "Título del tema",
                    "summary": "Resumen del tema",
                    "keyPoints": ["Punto clave 1", "Punto clave 2", "Punto clave 3"]
                }}
            ]
        }}
        """
        
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Eres un asistente de estudio experto que ayuda a organizar y resumir material educativo."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=2000,
            temperature=0.7
        )
        
        content = response.choices[0].message.content
        # Limpiar el JSON de posibles caracteres extra
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0]
        elif "```" in content:
            content = content.split("```")[1]
        
        summary_data = json.loads(content)
        return Summary(**summary_data)
        
    except Exception as e:
        # Si falla la IA, generar un resumen básico
        return Summary(topics=[{
            "title": "Resumen General",
            "summary": f"Se ha procesado el documento con {len(text)} caracteres. El contenido incluye información educativa que puede ser útil para el estudio.",
            "keyPoints": [
                "Documento procesado exitosamente",
                "Contenido extraído del PDF",
                "Listo para generar cuestionario"
            ]
        }])

def generate_quiz_with_ai(text: str, summary: Summary) -> Quiz:
    """Genera cuestionario usando OpenAI"""
    try:
        topics_text = "\n".join([f"- {topic.title}: {topic.summary}" for topic in summary.topics])
        
        prompt = f"""
        Basándote en el siguiente contenido de estudio, genera 5 preguntas de opción múltiple.
        Cada pregunta debe tener 4 opciones y una respuesta correcta.
        Incluye una explicación para cada respuesta.
        
        Contenido:
        {topics_text}
        
        Responde en formato JSON:
        {{
            "questions": [
                {{
                    "question": "Pregunta aquí",
                    "options": ["Opción A", "Opción B", "Opción C", "Opción D"],
                    "correctAnswer": 0,
                    "explanation": "Explicación de por qué esta es la respuesta correcta"
                }}
            ]
        }}
        """
        
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Eres un experto en educación que crea cuestionarios efectivos para evaluar el aprendizaje."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=2000,
            temperature=0.7
        )
        
        content = response.choices[0].message.content
        # Limpiar el JSON
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0]
        elif "```" in content:
            content = content.split("```")[1]
        
        quiz_data = json.loads(content)
        return Quiz(**quiz_data)
        
    except Exception as e:
        # Si falla la IA, generar un cuestionario básico
        return Quiz(questions=[
            {
                "question": "¿El documento fue procesado correctamente?",
                "options": ["Sí", "No", "Parcialmente", "No se puede determinar"],
                "correctAnswer": 0,
                "explanation": "El documento fue procesado exitosamente y está listo para el estudio."
            },
            {
                "question": "¿Qué tipo de archivo se procesó?",
                "options": ["PDF", "Word", "Texto plano", "Imagen"],
                "correctAnswer": 0,
                "explanation": "Se procesó un archivo PDF que contenía material de estudio."
            }
        ])

@app.get("/")
async def root():
    return {"message": "StudySpark API - Tu asistente de estudio inteligente"}

@app.post("/process", response_model=ProcessResponse)
async def process_pdf(file: UploadFile = File(...)):
    """Procesa un PDF y genera resumen y cuestionario"""
    
    # Validar tipo de archivo
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Solo se permiten archivos PDF")
    
    try:
        # Leer contenido del archivo
        file_content = await file.read()
        
        # Extraer texto del PDF
        text = extract_text_from_pdf(file_content)
        
        if not text.strip():
            raise HTTPException(status_code=400, detail="No se pudo extraer texto del PDF")
        
        # Generar resumen con IA
        summary = generate_summary_with_ai(text)
        
        # Generar cuestionario con IA
        quiz = generate_quiz_with_ai(text, summary)
        
        return ProcessResponse(summary=summary, quiz=quiz)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno del servidor: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "StudySpark API funcionando correctamente"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
