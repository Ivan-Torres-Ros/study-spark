#!/usr/bin/env python3
"""
Test de conexión real con n8n para verificar el workflow
Envía datos reales al webhook de n8n y verifica la respuesta
"""

import asyncio
import httpx
import json
import os
import uuid
from datetime import datetime
from typing import Dict, Any
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

class N8NRealConnectionTester:
    def __init__(self):
        self.n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL")
        
        # Texto de prueba
        self.test_text = """
        La inteligencia artificial está revolucionando la educación de maneras nunca antes vistas. 
        Los sistemas de IA pueden personalizar el aprendizaje adaptándose al ritmo y estilo de cada estudiante, 
        proporcionando explicaciones personalizadas y ejercicios adaptativos. Además, la IA puede analizar 
        grandes cantidades de datos educativos para identificar patrones de aprendizaje y optimizar 
        los métodos de enseñanza. Las tecnologías como el procesamiento de lenguaje natural permiten 
        crear asistentes virtuales que responden preguntas de estudiantes en tiempo real, mientras que 
        el machine learning puede predecir qué estudiantes necesitan apoyo adicional. Sin embargo, es 
        importante equilibrar la tecnología con la interacción humana, ya que la educación no solo se 
        trata de transmitir información, sino también de desarrollar habilidades sociales y emocionales.
        """
    
    async def test_n8n_webhook_connection(self) -> Dict[str, Any]:
        """
        Prueba la conexión real con el webhook de n8n
        """
        print("🔄 Probando conexión real con n8n webhook...")
        
        if not self.n8n_webhook_url:
            return {
                "success": False,
                "error": "N8N_WEBHOOK_URL no configurado",
                "message": "Configura N8N_WEBHOOK_URL en tu archivo .env"
            }
        
        if "your-n8n-instance.com" in self.n8n_webhook_url or "tu-n8n-instancia.com" in self.n8n_webhook_url:
            return {
                "success": False,
                "error": "URL de webhook no configurada",
                "message": "Reemplaza la URL de ejemplo con tu URL real de n8n"
            }
        
        try:
            # Datos para enviar al webhook
            webhook_data = {
                "text": self.test_text,
                "user_id": "test_user",
                "job_id": str(uuid.uuid4()),
                "timestamp": datetime.now().isoformat(),
                "content_type": "text",
                "images": {
                    "man": "https://raw.githubusercontent.com/your-repo/study-spark/main/assets/images/man-avatar.png",
                    "woman": "https://raw.githubusercontent.com/your-repo/study-spark/main/assets/images/woman-avatar.png"
                }
            }
            
            print(f"📤 Enviando datos a: {self.n8n_webhook_url}")
            print(f"📝 Texto: {len(self.test_text)} caracteres")
            
            async with httpx.AsyncClient(timeout=300.0) as client:
                response = await client.post(
                    self.n8n_webhook_url,
                    json=webhook_data,
                    headers={
                        "Content-Type": "application/json",
                        "User-Agent": "StudySpark-Test/1.0"
                    }
                )
                
                print(f"📥 Respuesta recibida: {response.status_code}")
                
                if response.status_code == 200:
                    try:
                        result = response.json()
                        print("✅ Respuesta JSON válida recibida")
                        return {
                            "success": True,
                            "status_code": response.status_code,
                            "response": result,
                            "webhook_url": self.n8n_webhook_url,
                            "data_sent": webhook_data
                        }
                    except json.JSONDecodeError:
                        print("⚠️  Respuesta no es JSON válido")
                        return {
                            "success": True,
                            "status_code": response.status_code,
                            "response_text": response.text,
                            "webhook_url": self.n8n_webhook_url,
                            "data_sent": webhook_data
                        }
                else:
                    print(f"❌ Error HTTP: {response.status_code}")
                    return {
                        "success": False,
                        "status_code": response.status_code,
                        "error": f"HTTP {response.status_code}",
                        "response_text": response.text,
                        "webhook_url": self.n8n_webhook_url
                    }
                    
        except httpx.TimeoutException:
            print("❌ Timeout en la conexión")
            return {
                "success": False,
                "error": "Timeout",
                "message": "La conexión tardó más de 5 minutos"
            }
        except httpx.ConnectError:
            print("❌ Error de conexión")
            return {
                "success": False,
                "error": "Connection Error",
                "message": "No se pudo conectar al webhook de n8n"
            }
        except Exception as e:
            print(f"❌ Error inesperado: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "message": "Error inesperado en la conexión"
            }
    
    async def test_n8n_health_check(self) -> Dict[str, Any]:
        """
        Verifica si n8n está disponible
        """
        print("🔄 Verificando salud de n8n...")
        
        if not self.n8n_webhook_url:
            return {
                "success": False,
                "error": "N8N_WEBHOOK_URL no configurado"
            }
        
        try:
            # Intentar una petición GET al webhook (si soporta)
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(self.n8n_webhook_url)
                
                return {
                    "success": True,
                    "status_code": response.status_code,
                    "message": "n8n responde a peticiones GET"
                }
        except httpx.TimeoutException:
            return {
                "success": False,
                "error": "Timeout",
                "message": "n8n no responde en 10 segundos"
            }
        except httpx.ConnectError:
            return {
                "success": False,
                "error": "Connection Error",
                "message": "No se puede conectar a n8n"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Error verificando n8n"
            }
    
    async def run_real_connection_test(self):
        """
        Ejecuta el test de conexión real con n8n
        """
        print("🚀 Test de Conexión Real con n8n")
        print("=" * 50)
        
        results = {
            "timestamp": datetime.now().isoformat(),
            "test_type": "real_n8n_connection",
            "webhook_url": self.n8n_webhook_url,
            "tests": {}
        }
        
        # Test 1: Health Check
        print("\n🔍 TEST 1: Health Check de n8n")
        print("-" * 40)
        health_result = await self.test_n8n_health_check()
        results["tests"]["health_check"] = health_result
        
        if health_result.get("success"):
            print("✅ n8n está disponible")
        else:
            print(f"⚠️  n8n no disponible: {health_result.get('error', 'Error desconocido')}")
        
        # Test 2: Webhook Connection
        print("\n🔗 TEST 2: Conexión con Webhook")
        print("-" * 40)
        webhook_result = await self.test_n8n_webhook_connection()
        results["tests"]["webhook_connection"] = webhook_result
        
        # Resumen de resultados
        print("\n📊 RESUMEN DE CONEXIÓN")
        print("=" * 50)
        
        health_status = "✅ ÉXITO" if health_result.get("success") else "❌ FALLO"
        webhook_status = "✅ ÉXITO" if webhook_result.get("success") else "❌ FALLO"
        
        print(f"Health Check: {health_status}")
        print(f"Webhook Connection: {webhook_status}")
        
        if webhook_result.get("success"):
            print("\n🎉 ¡CONEXIÓN CON N8N EXITOSA!")
            print("El workflow de n8n está funcionando correctamente")
            
            if "response" in webhook_result:
                response_data = webhook_result["response"]
                print(f"\n📋 Datos recibidos:")
                print(f"  - Job ID: {response_data.get('job_id', 'N/A')}")
                print(f"  - Success: {response_data.get('success', 'N/A')}")
                print(f"  - Summary: {response_data.get('summary', {}).get('text', 'N/A')[:100]}...")
                print(f"  - Video: {response_data.get('video', {}).get('video_url', 'N/A')}")
                print(f"  - Questions: {len(response_data.get('questions_and_answers', []))} preguntas")
        else:
            print("\n⚠️  CONEXIÓN CON N8N FALLIDA")
            print("Verifica la configuración de n8n:")
            print("1. ¿Está n8n ejecutándose?")
            print("2. ¿Es correcta la URL del webhook?")
            print("3. ¿Está el workflow activo?")
            print("4. ¿Tienes las API keys configuradas en n8n?")
        
        return results

async def main():
    """
    Función principal para ejecutar el test de conexión real
    """
    print("🧪 Test de Conexión Real con n8n")
    print("Verificando que el workflow de n8n funcione correctamente")
    print("=" * 60)
    
    # Verificar configuración
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    
    if not webhook_url:
        print("❌ N8N_WEBHOOK_URL no configurado")
        print("Configura la variable en tu archivo .env:")
        print("N8N_WEBHOOK_URL=https://tu-n8n-instancia.com/webhook/studyspark")
        return
    
    if "your-n8n-instance.com" in webhook_url or "tu-n8n-instancia.com" in webhook_url:
        print("❌ URL de webhook no configurada")
        print("Reemplaza la URL de ejemplo con tu URL real de n8n")
        return
    
    # Crear y ejecutar el tester
    tester = N8NRealConnectionTester()
    results = await tester.run_real_connection_test()
    
    # Guardar resultados
    results_file = f"n8n_connection_test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Resultados guardados en: {results_file}")

if __name__ == "__main__":
    asyncio.run(main())
