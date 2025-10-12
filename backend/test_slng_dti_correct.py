#!/usr/bin/env python3
"""
Script para probar SLNG.ai DTI con el formato correcto
"""
import asyncio
import httpx
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

async def test_slng_dti_correct_format():
    """Prueba SLNG.ai DTI con el formato correcto según la documentación"""
    
    print("PROBANDO SLNG.ai DTI CON FORMATO CORRECTO")
    print("=" * 60)
    
    slng_api_key = os.getenv("SLNG_API_KEY")
    if not slng_api_key:
        print("ERROR: SLNG_API_KEY no configurado")
        return False
    
    print(f"SLNG API Key: {slng_api_key[:10]}...")
    
    try:
        headers = {
            "Authorization": f"Bearer {slng_api_key}",
            "Content-Type": "application/json"
        }
        
        # Payload según la documentación oficial - FORMATO CORRECTO
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": "La inteligencia artificial está revolucionando la educación moderna, permitiendo personalizar el aprendizaje y mejorar la experiencia educativa."
                }
            ],
            "model": "deepgram-text-read",
            "temperature": 0.7,
            "max_tokens": 1000
        }
        
        print(f"Payload (formato correcto): {payload}")
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.slng.ai/v1/llm/deepgram/text-read",
                headers=headers,
                json=payload,
                timeout=30.0
            )
            
            print(f"\n--- RESULTADO DTI ---")
            print(f"Status Code: {response.status_code}")
            print(f"Response Headers: {dict(response.headers)}")
            print(f"Response Text: {response.text}")
            
            if response.status_code == 200:
                try:
                    data = response.json()
                    print(f"\n--- DATOS PROCESADOS ---")
                    
                    if 'choices' in data:
                        choices = data['choices']
                        print(f"Choices: {len(choices)}")
                        
                        for i, choice in enumerate(choices):
                            if 'message' in choice:
                                message = choice['message']
                                print(f"Choice {i+1} - Role: {message.get('role', 'N/A')}")
                                print(f"Choice {i+1} - Content: {message.get('content', 'N/A')}")
                    
                    if 'usage' in data:
                        usage = data['usage']
                        print(f"\n--- USAGE ---")
                        print(f"Prompt Tokens: {usage.get('prompt_tokens', 'N/A')}")
                        print(f"Completion Tokens: {usage.get('completion_tokens', 'N/A')}")
                        print(f"Total Tokens: {usage.get('total_tokens', 'N/A')}")
                    
                    print("OK SLNG.ai DTI funcionando con formato correcto!")
                    return True
                except Exception as e:
                    print(f"ERROR parsing JSON: {e}")
                    return False
            else:
                print(f"ERROR SLNG.ai DTI: {response.status_code}")
                print(f"Error details: {response.text}")
                return False
                
    except Exception as e:
        print(f"ERROR SLNG.ai DTI: {str(e)}")
        return False

async def test_webhook_with_correct_dti():
    """Prueba el webhook con DTI configurado correctamente"""
    
    print(f"\n--- PRUEBA WEBHOOK CON DTI CORRECTO ---")
    
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    if not webhook_url:
        print("ERROR: N8N_WEBHOOK_URL no configurado")
        return False
    
    # Payload de prueba
    payload = {
        "content": "La inteligencia artificial está revolucionando la educación moderna, permitiendo personalizar el aprendizaje y mejorar la experiencia educativa.",
        "content_type": "text",
        "user_id": "test_user",
        "job_id": "test_dti_correct_123"
    }
    
    print(f"Payload: {payload}")
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                webhook_url,
                json=payload,
                timeout=60.0
            )
            
            print(f"\n--- RESULTADO WEBHOOK ---")
            print(f"Status Code: {response.status_code}")
            print(f"Response Text: {response.text}")
            
            if response.status_code == 200:
                try:
                    data = response.json()
                    print(f"\n--- DATOS PROCESADOS ---")
                    print(f"Job ID: {data.get('job_id', 'N/A')}")
                    print(f"Status: {data.get('status', 'N/A')}")
                    
                    # Resumen
                    if 'summary' in data:
                        summary = data['summary']
                        print(f"\n--- RESUMEN ---")
                        print(f"Texto: {summary.get('text', 'N/A')}")
                        print(f"Análisis: {summary.get('analysis', 'N/A')}")
                        print(f"Puntos clave: {summary.get('key_points', 'N/A')}")
                        print(f"Sentimiento: {summary.get('sentiment', 'N/A')}")
                    
                    print("OK Webhook con DTI correcto funcionando!")
                    return True
                except Exception as e:
                    print(f"ERROR parsing JSON: {e}")
                    return False
            else:
                print(f"ERROR Webhook: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"ERROR Webhook: {str(e)}")
        return False

async def main():
    """Función principal"""
    print("CONFIGURACIÓN CORRECTA DE SLNG.ai DTI")
    print("=" * 60)
    
    # Verificar configuración
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    slng_api_key = os.getenv("SLNG_API_KEY")
    
    print(f"Configuración:")
    print(f"  Webhook URL: {webhook_url}")
    print(f"  SLNG API Key: {'Configurado' if slng_api_key else 'No configurado'}")
    
    if not webhook_url or not slng_api_key:
        print("ERROR: Configuración incompleta")
        return
    
    # Probar SLNG.ai DTI directamente con formato correcto
    dti_ok = await test_slng_dti_correct_format()
    
    if dti_ok:
        print(f"\nOK SLNG.ai DTI funcionando con formato correcto")
        print(f"Ahora puedes configurar el nodo en n8n con este formato")
    else:
        print(f"\nERROR SLNG.ai DTI no funciona con formato correcto")
        print(f"Verifica tu API key y configuración")
        return
    
    # Probar webhook
    webhook_ok = await test_webhook_with_correct_dti()
    
    print(f"\n" + "=" * 60)
    print("RESUMEN")
    print("=" * 60)
    
    if webhook_ok:
        print("OK SLNG.ai DTI configurado correctamente en n8n!")
        print("OK El webhook está funcionando")
        print("\nPróximos pasos:")
        print("1. Configurar SLNG TTS en n8n")
        print("2. Conectar DTI → TTS")
        print("3. Probar el flujo completo")
    else:
        print("ERROR Hay problemas con la configuración")
        print("Verifica:")
        print("1. Que el nodo DTI esté configurado con el formato correcto")
        print("2. Que las variables de entorno estén configuradas en n8n")
        print("3. Que el workflow esté ejecutado")
        print("4. Que las conexiones entre nodos estén correctas")

if __name__ == "__main__":
    asyncio.run(main())

