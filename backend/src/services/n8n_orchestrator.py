import httpx
import os
from typing import Dict, Any, Optional
from ..models.processing_models import ProcessCompleteRequest, CompleteProcessingResponse, ProcessingStatus

class N8NOrchestrator:
    """
    Orquestador principal que se comunica SOLO con n8n
    n8n se encarga de comunicarse con SLNG.ai, Veed.io, etc.
    """
    def __init__(self):
        self.base_url = os.getenv("N8N_BASE_URL")
        self.webhook_url = os.getenv("N8N_WEBHOOK_URL")
        self.api_key = os.getenv("N8N_API_KEY")
        
        if not self.webhook_url:
            raise ValueError("N8N_WEBHOOK_URL not found in environment variables")
    
    async def process_content(self, request: ProcessCompleteRequest) -> CompleteProcessingResponse:
        """
        Envía contenido a n8n para procesamiento completo
        n8n se encarga de:
        1. Procesar el contenido con SLNG.ai
        2. Generar video con Veed.io
        3. Devolver el resultado completo
        """
        try:
            headers = {
                "Content-Type": "application/json"
            }
            
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"
            
            # Payload para n8n
            payload = {
                "content": request.content,
                "content_type": request.content_type,
                "user_id": request.user_id,
                "job_id": f"job_{hash(request.content) % 1000000}"  # ID único simple
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.webhook_url,
                    headers=headers,
                    json=payload,
                    timeout=120.0  # n8n puede tardar más
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return CompleteProcessingResponse(
                        job_id=data.get("job_id", payload["job_id"]),
                        status=ProcessingStatus.COMPLETED,
                        summary=data.get("summary", {}),
                        audio=data.get("audio", {}),
                        video=data.get("video", {}),
                        error=None
                    )
                else:
                    return CompleteProcessingResponse(
                        job_id=payload["job_id"],
                        status=ProcessingStatus.FAILED,
                        summary={},
                        audio=None,
                        video=None,
                        error=f"n8n error: {response.status_code} - {response.text}"
                    )
                    
        except Exception as e:
            return CompleteProcessingResponse(
                job_id=f"job_{hash(request.content) % 1000000}",
                status=ProcessingStatus.FAILED,
                summary={},
                audio=None,
                video=None,
                error=f"Error communicating with n8n: {str(e)}"
            )
    
    async def get_job_status(self, job_id: str) -> Dict[str, Any]:
        """
        Obtiene el estado de un job desde n8n
        """
        try:
            headers = {
                "Content-Type": "application/json"
            }
            
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"
            
            # n8n puede tener un endpoint para consultar estado
            status_url = f"{self.base_url}/api/v1/executions/{job_id}" if self.base_url else None
            
            if status_url:
                async with httpx.AsyncClient() as client:
                    response = await client.get(
                        status_url,
                        headers=headers,
                        timeout=30.0
                    )
                    
                    if response.status_code == 200:
                        return response.json()
                    else:
                        return {
                            "job_id": job_id,
                            "status": "unknown",
                            "error": f"Status check failed: {response.status_code}"
                        }
            else:
                # Si no hay endpoint de estado, devolver estado genérico
                return {
                    "job_id": job_id,
                    "status": "processing",
                    "message": "Status check not available"
                }
                
        except Exception as e:
            return {
                "job_id": job_id,
                "status": "error",
                "error": f"Error checking status: {str(e)}"
            }
    
    async def health_check(self) -> Dict[str, Any]:
        """
        Verifica que n8n esté funcionando
        """
        try:
            headers = {
                "Content-Type": "application/json"
            }
            
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"
            
            # Probar webhook
            test_payload = {
                "content": "test",
                "content_type": "text",
                "user_id": "test",
                "job_id": "health_check"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.webhook_url,
                    headers=headers,
                    json=test_payload,
                    timeout=10.0
                )
                
                return {
                    "n8n_status": "healthy" if response.status_code == 200 else "unhealthy",
                    "webhook_url": self.webhook_url,
                    "response_code": response.status_code,
                    "response_text": response.text[:100]
                }
                
        except Exception as e:
            return {
                "n8n_status": "error",
                "error": str(e)
            }
