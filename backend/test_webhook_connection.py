#!/usr/bin/env python3
"""
Prueba específica para verificar la conexión del webhook de n8n
y detectar el error "No Respond to Webhook node found"
"""

import asyncio
import httpx
import json
import os
from pathlib import Path

class WebhookConnectionTester:
    def __init__(self):
        self.n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL", "https://tu-n8n-instancia.com/webhook/studyspark")
        self.backend_url = "http://localhost:8000"
        
    async def test_webhook_connection(self):
        """Prueba la conexión básica del webhook"""
        print("🔗 Probando conexión del webhook...")
        print(f"URL: {self.n8n_webhook_url}")
        
        # Payload mínimo para probar la conexión
        test_payload = {
            "content": "Test de conexión",
            "content_type": "text",
            "user_id": "test_connection",
            "job_id": "connection_test_001"
        }
        
        try:
            async with httpx.AsyncClient() as client:
                print("📤 Enviando payload de prueba...")
                response = await client.post(
                    self.n8n_webhook_url,
                    json=test_payload,
                    timeout=30.0
                )
                
                print(f"📊 Código de respuesta: {response.status_code}")
                print(f"📋 Headers: {dict(response.headers)}")
                
                if response.status_code == 200:
                    try:
                        result = response.json()
                        print("✅ Webhook respondió correctamente")
                        print(f"📄 Respuesta: {json.dumps(result, indent=2, ensure_ascii=False)}")
                        return True
                    except json.JSONDecodeError:
                        print("⚠️  Respuesta no es JSON válido")
                        print(f"📄 Respuesta raw: {response.text}")
                        return False
                else:
                    print(f"❌ Error en webhook: {response.status_code}")
                    print(f"📄 Respuesta: {response.text}")
                    
                    # Detectar errores específicos
                    if "No Respond to Webhook node found" in response.text:
                        print("\n🔧 PROBLEMA DETECTADO:")
                        print("❌ Tu workflow de n8n no tiene un nodo 'Respond to Webhook'")
                        print("📋 SOLUCIÓN:")
                        print("1. Agrega un nodo 'Respond to Webhook' al final de tu workflow")
                        print("2. Conecta el último nodo (Veed) al nodo 'Respond to Webhook'")
                        print("3. Configura la respuesta JSON en el nodo")
                        print("4. Activa el workflow")
                        return False
                    elif "timeout" in response.text.lower():
                        print("\n⏰ PROBLEMA DETECTADO:")
                        print("❌ Timeout en el webhook")
                        print("📋 SOLUCIÓN:")
                        print("1. Verifica que n8n esté funcionando")
                        print("2. Aumenta el timeout en n8n")
                        print("3. Verifica que las APIs estén funcionando")
                        return False
                    else:
                        print(f"\n❌ Error desconocido: {response.text}")
                        return False
                        
        except httpx.ConnectError:
            print("❌ No se puede conectar al webhook")
            print("📋 SOLUCIÓN:")
            print("1. Verifica que N8N_WEBHOOK_URL esté configurado correctamente")
            print("2. Verifica que n8n esté ejecutándose")
            print("3. Verifica que el workflow esté activo")
            return False
        except httpx.TimeoutException:
            print("⏰ Timeout en la conexión")
            print("📋 SOLUCIÓN:")
            print("1. Verifica que n8n esté funcionando")
            print("2. Aumenta el timeout")
            return False
        except Exception as e:
            print(f"❌ Error inesperado: {str(e)}")
            return False
    
    async def test_backend_health(self):
        """Verifica que el backend esté funcionando"""
        try:
            print("🔍 Verificando backend...")
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{self.backend_url}/health", timeout=10.0)
                if response.status_code == 200:
                    print("✅ Backend funcionando")
                    return True
                else:
                    print(f"❌ Backend error: {response.status_code}")
                    return False
        except Exception as e:
            print(f"❌ Error en backend: {str(e)}")
            return False
    
    async def run_diagnostic(self):
        """Ejecuta diagnóstico completo"""
        print("🔧 DIAGNÓSTICO DEL WEBHOOK DE N8N")
        print("=" * 50)
        
        # 1. Verificar backend
        print("\n1️⃣ Verificando backend...")
        if not await self.test_backend_health():
            print("❌ Backend no disponible")
            print("📋 Ejecuta: python main.py")
            return False
        
        # 2. Verificar configuración
        print("\n2️⃣ Verificando configuración...")
        if not self.n8n_webhook_url or "tu-n8n-instancia.com" in self.n8n_webhook_url:
            print("❌ N8N_WEBHOOK_URL no configurado")
            print("📋 Configura la variable de entorno:")
            print("export N8N_WEBHOOK_URL=https://tu-n8n-instancia.com/webhook/studyspark")
            return False
        else:
            print(f"✅ N8N_WEBHOOK_URL configurado: {self.n8n_webhook_url}")
        
        # 3. Probar webhook
        print("\n3️⃣ Probando webhook...")
        if await self.test_webhook_connection():
            print("\n🎉 ¡WEBHOOK FUNCIONANDO CORRECTAMENTE!")
            return True
        else:
            print("\n❌ WEBHOOK CON PROBLEMAS")
            print("📋 Revisa los errores anteriores y soluciona los problemas")
            return False

async def main():
    """Función principal"""
    tester = WebhookConnectionTester()
    
    try:
        success = await tester.run_diagnostic()
        return success
    except KeyboardInterrupt:
        print("\n⏹️  Diagnóstico interrumpido")
        return False
    except Exception as e:
        print(f"\n💥 Error inesperado: {str(e)}")
        return False

if __name__ == "__main__":
    success = asyncio.run(main())
    exit(0 if success else 1)
