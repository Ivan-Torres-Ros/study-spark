import httpx
import os
import json
from typing import Dict, Any, Optional
from ..models.processing_models import N8NWebhookRequest, N8NWebhookResponse

class N8NService:
    def __init__(self):
        self.base_url = os.getenv("N8N_BASE_URL")
        self.webhook_url = os.getenv("N8N_WEBHOOK_URL")
        self.api_key = os.getenv("N8N_API_KEY")
        
        if not all([self.base_url, self.webhook_url, self.api_key]):
            raise ValueError("N8N configuration missing. Check environment variables.")
    
    async def send_to_workflow(self, request: N8NWebhookRequest) -> N8NWebhookResponse:
        """
        Envía datos al workflow de n8n para procesamiento
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "content": request.content,
                "content_type": request.content_type,
                "user_id": request.user_id,
                "job_id": request.job_id
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.webhook_url,
                    headers=headers,
                    json=payload,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return N8NWebhookResponse(
                        success=True,
                        job_id=request.job_id,
                        message="Workflow iniciado correctamente",
                        next_steps=["Procesando con SLNG.ai", "Generando video con Veed.io"]
                    )
                else:
                    return N8NWebhookResponse(
                        success=False,
                        job_id=request.job_id,
                        message=f"Error en n8n: {response.status_code}"
                    )
                    
        except Exception as e:
            return N8NWebhookResponse(
                success=False,
                job_id=request.job_id,
                message=f"Error de conexión con n8n: {str(e)}"
            )
    
    async def check_job_status(self, job_id: str) -> Dict[str, Any]:
        """
        Verifica el estado de un job en n8n
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/api/v1/executions/{job_id}",
                    headers=headers,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    return response.json()
                else:
                    return {"error": f"Error checking status: {response.status_code}"}
                    
        except Exception as e:
            return {"error": f"Error checking job status: {str(e)}"}
    
    async def get_workflow_result(self, job_id: str) -> Optional[Dict[str, Any]]:
        """
        Obtiene el resultado final del workflow
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/api/v1/executions/{job_id}/result",
                    headers=headers,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    return response.json()
                else:
                    return None
                    
        except Exception as e:
            print(f"Error getting workflow result: {str(e)}")
            return None
