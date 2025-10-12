#!/usr/bin/env python3
"""
Script para probar el webhook de n8n con SLNG.ai DTI
"""
import asyncio
import httpx
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

async def test_webhook_basic():
    """Prueba básica del webhook de n8n"""
    
    print("PROBANDO WEBHOOK DE n8n")
    print("=" * 50)
    
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    if not webhook_url:
        print("ERROR: N8N_WEBHOOK_URL no configurado")
        return False
    
    print(f"Webhook URL: {webhook_url}")
    
    # Payload básico
    payload = {
        "content": "Hola, este es un texto de prueba para el webhook",
        "content_type": "text",
        "user_id": "test_user",
        "job_id": "test_webhook_123"
    }
    
    print(f"Payload: {payload}")
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                webhook_url,
                json=payload,
                timeout=30.0
            )
            
            print(f"\n--- RESULTADO ---")
            print(f"Status Code: {response.status_code}")
            print(f"Response Headers: {dict(response.headers)}")
            print(f"Response Text: {response.text}")
            
            if response.status_code == 200:
                print("OK Webhook funcionando correctamente!")
                return True
            else:
                print(f"ERROR Webhook: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"ERROR: {str(e)}")
        return False

async def test_webhook_with_dti():
    """Prueba el webhook con contenido para DTI"""
    
    print(f"\n--- PRUEBA WEBHOOK CON DTI ---")
    
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    if not webhook_url:
        print("ERROR: N8N_WEBHOOK_URL no configurado")
        return False
    
    # Payload con contenido para DTI
    payload = {
        "content": "La inteligencia artificial está revolucionando la educación moderna, permitiendo personalizar el aprendizaje y mejorar la experiencia educativa. Esta tecnología permite crear experiencias de aprendizaje adaptativas y personalizadas.",
        "content_type": "text",
        "user_id": "test_user",
        "job_id": "test_dti_webhook_456"
    }
    
    print(f"Payload: {payload}")
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                webhook_url,
                json=payload,
                timeout=60.0  # Más tiempo para DTI
            )
            
            print(f"\n--- RESULTADO DTI ---")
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
                    
                    # Audio (si está disponible)
                    if 'audio' in data:
                        audio = data['audio']
                        print(f"\n--- AUDIO ---")
                        print(f"URL: {audio.get('url', 'N/A')}")
                        print(f"Duración: {audio.get('duration', 'N/A')}")
                    
                    print("OK Webhook con DTI funcionando correctamente!")
                    return True
                except Exception as e:
                    print(f"ERROR parsing JSON: {e}")
                    return False
            else:
                print(f"ERROR Webhook DTI: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"ERROR Webhook DTI: {str(e)}")
        return False

async def test_webhook_multiple():
    """Prueba el webhook con múltiples requests"""
    
    print(f"\n--- PRUEBA WEBHOOK MÚLTIPLE ---")
    
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    if not webhook_url:
        print("ERROR: N8N_WEBHOOK_URL no configurado")
        return False
    
    # Múltiples payloads de prueba
    test_payloads = [
        {
            "content": "La tecnología está cambiando el mundo",
            "content_type": "text",
            "user_id": "test_user_1",
            "job_id": "test_multiple_1"
        },
        {
            "content": "El aprendizaje automático es una rama de la inteligencia artificial",
            "content_type": "text",
            "user_id": "test_user_2",
            "job_id": "test_multiple_2"
        },
        {
            "content": "Los algoritmos de deep learning permiten reconocer patrones complejos",
            "content_type": "text",
            "user_id": "test_user_3",
            "job_id": "test_multiple_3"
        }
    ]
    
    success_count = 0
    
    for i, payload in enumerate(test_payloads, 1):
        print(f"\n--- PRUEBA {i}/3 ---")
        print(f"Payload: {payload}")
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    webhook_url,
                    json=payload,
                    timeout=30.0
                )
                
                print(f"Status Code: {response.status_code}")
                print(f"Response: {response.text[:100]}...")
                
                if response.status_code == 200:
                    print(f"OK Prueba {i} exitosa!")
                    success_count += 1
                else:
                    print(f"ERROR Prueba {i}: {response.status_code}")
                    
        except Exception as e:
            print(f"ERROR Prueba {i}: {str(e)}")
    
    print(f"\n--- RESULTADO MÚLTIPLE ---")
    print(f"Exitosas: {success_count}/3")
    
    return success_count == 3

async def test_webhook_error_handling():
    """Prueba el manejo de errores del webhook"""
    
    print(f"\n--- PRUEBA MANEJO DE ERRORES ---")
    
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    if not webhook_url:
        print("ERROR: N8N_WEBHOOK_URL no configurado")
        return False
    
    # Payload con error (contenido vacío)
    payload = {
        "content": "",
        "content_type": "text",
        "user_id": "test_user",
        "job_id": "test_error_handling"
    }
    
    print(f"Payload con error: {payload}")
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                webhook_url,
                json=payload,
                timeout=30.0
            )
            
            print(f"Status Code: {response.status_code}")
            print(f"Response: {response.text}")
            
            if response.status_code == 200:
                print("OK Webhook maneja errores correctamente!")
                return True
            else:
                print(f"ERROR Webhook error handling: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"ERROR Webhook error handling: {str(e)}")
        return False

async def main():
    """Función principal"""
    print("PRUEBA COMPLETA DEL WEBHOOK DE n8n")
    print("=" * 60)
    
    # Verificar configuración
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    slng_api_key = os.getenv("SLNG_API_KEY")
    
    print(f"Configuración:")
    print(f"  Webhook URL: {webhook_url}")
    print(f"  SLNG API Key: {'Configurado' if slng_api_key else 'No configurado'}")
    
    if not webhook_url:
        print("ERROR: N8N_WEBHOOK_URL no configurado")
        return
    
    # Pruebas
    tests = [
        ("Prueba Básica", test_webhook_basic),
        ("Prueba con DTI", test_webhook_with_dti),
        ("Prueba Múltiple", test_webhook_multiple),
        ("Prueba Error Handling", test_webhook_error_handling)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{'='*60}")
        print(f"EJECUTANDO: {test_name}")
        print(f"{'='*60}")
        
        try:
            result = await test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"ERROR en {test_name}: {str(e)}")
            results.append((test_name, False))
    
    # Resumen final
    print(f"\n{'='*60}")
    print("RESUMEN FINAL")
    print(f"{'='*60}")
    
    for test_name, result in results:
        status = "OK" if result else "ERROR"
        print(f"{test_name}: {status}")
    
    success_count = sum(1 for _, result in results if result)
    total_count = len(results)
    
    print(f"\nResultado: {success_count}/{total_count} pruebas exitosas")
    
    if success_count == total_count:
        print("OK Todas las pruebas del webhook funcionan correctamente!")
        print("\nPróximos pasos:")
        print("1. Configurar SLNG TTS en n8n")
        print("2. Conectar DTI → TTS")
        print("3. Probar el flujo completo")
    else:
        print("ERROR Algunas pruebas fallaron")
        print("Verifica:")
        print("1. Que el workflow esté ejecutado en n8n")
        print("2. Que el nodo DTI esté configurado correctamente")
        print("3. Que las variables de entorno estén configuradas")

if __name__ == "__main__":
    asyncio.run(main())

