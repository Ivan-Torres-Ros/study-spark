#!/usr/bin/env python3
"""
Script para probar SLNG.ai TTS + DTI completo en n8n
"""
import asyncio
import httpx
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

async def test_slng_complete_webhook():
    """Prueba el webhook con TTS + DTI de SLNG.ai"""
    
    print("PROBANDO SLNG.ai TTS + DTI COMPLETO EN n8n")
    print("=" * 60)
    
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    if not webhook_url:
        print("ERROR: N8N_WEBHOOK_URL no configurado")
        return False
    
    print(f"Webhook URL: {webhook_url}")
    
    # Payload de prueba
    payload = {
        "content": "La inteligencia artificial está revolucionando la educación moderna, permitiendo personalizar el aprendizaje y mejorar la experiencia educativa.",
        "content_type": "text",
        "user_id": "test_user",
        "job_id": "test_slng_complete_123"
    }
    
    print(f"Payload: {payload}")
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                webhook_url,
                json=payload,
                timeout=120.0  # Más tiempo para TTS + DTI
            )
            
            print(f"\n--- RESULTADO ---")
            print(f"Status Code: {response.status_code}")
            print(f"Response Headers: {dict(response.headers)}")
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
                    
                    # Audio
                    if 'audio' in data:
                        audio = data['audio']
                        print(f"\n--- AUDIO ---")
                        print(f"URL: {audio.get('url', 'N/A')}")
                        print(f"Duración: {audio.get('duration', 'N/A')}")
                    
                    return True
                except Exception as e:
                    print(f"ERROR parsing JSON: {e}")
                    return False
            else:
                print(f"ERROR: Status {response.status_code}")
                return False
                
    except Exception as e:
        print(f"ERROR: {str(e)}")
        return False

async def test_slng_direct():
    """Prueba SLNG.ai directamente (sin n8n)"""
    
    print(f"\n--- PRUEBA DIRECTA DE SLNG.ai ---")
    
    slng_api_key = os.getenv("SLNG_API_KEY")
    if not slng_api_key:
        print("ERROR: SLNG_API_KEY no configurado")
        return False
    
    print(f"SLNG API Key: {slng_api_key[:10]}...")
    
    # Probar TTS
    print(f"\n--- PROBANDO TTS ---")
    try:
        headers = {
            "Authorization": f"Bearer {slng_api_key}",
            "Content-Type": "application/json"
        }
        
        tts_payload = {
            "text": "Hola, este es un texto de prueba para SLNG.ai TTS",
            "voice": "orpheus",
            "language": "es",
            "speed": 1.0
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.slng.ai/tts",
                headers=headers,
                json=tts_payload,
                timeout=30.0
            )
            
            print(f"TTS Status Code: {response.status_code}")
            print(f"TTS Response: {response.text[:200]}...")
            
            if response.status_code == 200:
                print("OK SLNG.ai TTS funcionando!")
            else:
                print(f"ERROR SLNG.ai TTS error: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"ERROR SLNG.ai TTS: {str(e)}")
        return False
    
    # Probar DTI (Text Intelligence)
    print(f"\n--- PROBANDO DTI ---")
    try:
        dti_payload = {
            "text": "La inteligencia artificial está revolucionando la educación",
            "task": "analyze",
            "language": "es"
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.slng.ai/llm",
                headers=headers,
                json=dti_payload,
                timeout=30.0
            )
            
            print(f"DTI Status Code: {response.status_code}")
            print(f"DTI Response: {response.text[:200]}...")
            
            if response.status_code == 200:
                print("OK SLNG.ai DTI funcionando!")
                return True
            else:
                print(f"ERROR SLNG.ai DTI error: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"ERROR SLNG.ai DTI: {str(e)}")
        return False

async def main():
    """Función principal"""
    print("CONFIGURACIÓN COMPLETA DE SLNG.ai TTS + DTI EN n8n")
    print("=" * 70)
    
    # Verificar configuración
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    slng_api_key = os.getenv("SLNG_API_KEY")
    
    print(f"Configuración:")
    print(f"  Webhook URL: {webhook_url}")
    print(f"  SLNG API Key: {'Configurado' if slng_api_key else 'No configurado'}")
    
    if not webhook_url or not slng_api_key:
        print("ERROR: Configuración incompleta")
        return
    
    # Probar SLNG.ai directamente
    slng_ok = await test_slng_direct()
    
    if slng_ok:
        print(f"\nOK SLNG.ai TTS + DTI funcionando directamente")
        print(f"Ahora puedes configurar los nodos en n8n")
    else:
        print(f"\nERROR SLNG.ai no funciona directamente")
        print(f"Verifica tu API key y configuración")
        return
    
    # Probar webhook
    webhook_ok = await test_slng_complete_webhook()
    
    print(f"\n" + "=" * 70)
    print("RESUMEN")
    print("=" * 70)
    
    if webhook_ok:
        print("OK SLNG.ai TTS + DTI configurado correctamente en n8n!")
        print("OK El webhook está funcionando")
        print("\nPróximos pasos:")
        print("1. Configurar Veed.io en n8n")
        print("2. Conectar SLNG DTI → Veed.io")
        print("3. Probar el flujo completo")
    else:
        print("ERROR Hay problemas con la configuración")
        print("Verifica:")
        print("1. Que los nodos SLNG TTS y DTI estén configurados correctamente")
        print("2. Que las variables de entorno estén configuradas en n8n")
        print("3. Que el workflow esté ejecutado")
        print("4. Que las conexiones entre nodos estén correctas")

if __name__ == "__main__":
    asyncio.run(main())
