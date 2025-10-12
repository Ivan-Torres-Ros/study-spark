#!/usr/bin/env python3
"""
Backend simplificado que SOLO se comunica con n8n
n8n se encarga de SLNG.ai, Veed.io, etc.
"""
import os
import uuid
from datetime import datetime
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from src.services.n8n_orchestrator import N8NOrchestrator
from src.models.processing_models import ProcessCompleteRequest, CompleteProcessingResponse, ProcessingStatus

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="StudySpark Backend - n8n Only",
    description="Backend que se comunica SOLO con n8n para procesamiento",
    version="1.0.0"
)

# CORS configuration
cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize n8n orchestrator
try:
    n8n_orchestrator = N8NOrchestrator()
except ValueError as e:
    print(f"ERROR: {e}")
    n8n_orchestrator = None

# In-memory job storage (en producción usar base de datos)
jobs_db = {}

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "StudySpark Backend - n8n Only",
        "status": "running",
        "n8n_configured": n8n_orchestrator is not None
    }

@app.get("/health")
async def health_check():
    """Health check completo"""
    if not n8n_orchestrator:
        raise HTTPException(status_code=500, detail="n8n orchestrator not configured")
    
    n8n_health = await n8n_orchestrator.health_check()
    
    return {
        "backend": "healthy",
        "n8n": n8n_health,
        "timestamp": datetime.now().isoformat()
    }

@app.post("/process-complete", response_model=CompleteProcessingResponse)
async def process_complete(request: ProcessCompleteRequest):
    """
    Procesa contenido completo a través de n8n
    n8n se encarga de SLNG.ai, Veed.io, etc.
    """
    if not n8n_orchestrator:
        raise HTTPException(status_code=500, detail="n8n orchestrator not configured")
    
    try:
        # Generar job ID único
        job_id = str(uuid.uuid4())
        
        # Crear job en memoria
        jobs_db[job_id] = {
            "job_id": job_id,
            "status": ProcessingStatus.PROCESSING,
            "created_at": datetime.now().isoformat(),
            "request": request.dict()
        }
        
        # Enviar a n8n
        result = await n8n_orchestrator.process_content(request)
        
        # Actualizar job en memoria
        jobs_db[job_id] = {
            **jobs_db[job_id],
            "status": result.status,
            "result": result.dict(),
            "updated_at": datetime.now().isoformat()
        }
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")

@app.get("/status/{job_id}")
async def get_job_status(job_id: str):
    """
    Obtiene el estado de un job
    """
    if job_id not in jobs_db:
        raise HTTPException(status_code=404, detail="Job not found")
    
    job = jobs_db[job_id]
    
    # Si el job está en procesamiento, verificar con n8n
    if job["status"] == ProcessingStatus.PROCESSING and n8n_orchestrator:
        try:
            n8n_status = await n8n_orchestrator.get_job_status(job_id)
            job["n8n_status"] = n8n_status
        except Exception as e:
            job["n8n_error"] = str(e)
    
    return job

@app.get("/jobs")
async def list_jobs():
    """
    Lista todos los jobs
    """
    return {
        "jobs": list(jobs_db.values()),
        "total": len(jobs_db)
    }

@app.delete("/jobs/{job_id}")
async def delete_job(job_id: str):
    """
    Elimina un job
    """
    if job_id not in jobs_db:
        raise HTTPException(status_code=404, detail="Job not found")
    
    del jobs_db[job_id]
    return {"message": "Job deleted successfully"}

@app.get("/n8n/config")
async def get_n8n_config():
    """
    Obtiene la configuración de n8n (sin API keys sensibles)
    """
    if not n8n_orchestrator:
        raise HTTPException(status_code=500, detail="n8n orchestrator not configured")
    
    return {
        "webhook_url": n8n_orchestrator.webhook_url,
        "base_url": n8n_orchestrator.base_url,
        "api_key_configured": n8n_orchestrator.api_key is not None
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

