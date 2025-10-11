#!/usr/bin/env python3
"""
Prueba específica usando las APIs que has configurado en n8n:
- Hugging Face: facebook/bart-large-cnn
- Eleven Labs: JBFqnCBsd6RMkjVDRZzb
- Veed via fal.run: fal.run/veed/fabric-1.0
"""

import asyncio
import httpx
import json
import os
from pathlib import Path

class TestWithYourAPIs:
    def __init__(self):
        self.backend_url = "http://localhost:8000"
        self.n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL", "https://tu-n8n-instancia.com/webhook/studyspark")
        
        # URLs de tus APIs
        self.huggingface_url = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
        self.elevenlabs_url = "https://api.elevenlabs.io/v1/text-to-speech/JBFqnCBsd6RMkjVDRZzb"
        self.veed_fal_url = "https://fal.run/veed/fabric-1.0"
        
        # Contenido de prueba
        self.test_content = """
        INTRODUCCIÓN A LA INTELIGENCIA ARTIFICIAL
        
        La Inteligencia Artificial (IA) es una rama de la informática que se enfoca en crear
        sistemas capaces de realizar tareas que normalmente requieren inteligencia humana.
        
        HISTORIA DE LA IA:
        La IA tiene sus raíces en la década de 1950, cuando Alan Turing propuso la famosa
        "Prueba de Turing" para determinar si una máquina puede pensar como un humano.
        
        TIPOS DE IA:
        1. IA Débil (ANI): Sistemas diseñados para tareas específicas como reconocimiento
           de voz, recomendaciones de Netflix, o asistentes virtuales.
        
        2. IA Fuerte (AGI): Sistemas con inteligencia general comparable a la humana,
           capaces de realizar cualquier tarea intelectual que un humano puede hacer.
        
        3. Superinteligencia (ASI): IA que supera la inteligencia humana en todos los aspectos.
        
        APLICACIONES PRINCIPALES:
        - Reconocimiento de patrones y visión por computadora
        - Procesamiento de lenguaje natural (NLP)
        - Sistemas de recomendación
        - Automatización de procesos
        - Vehículos autónomos
        - Diagnóstico médico
        - Asistentes virtuales
        
        TECNOLOGÍAS CLAVE:
        - Machine Learning: algoritmos que aprenden de datos
        - Deep Learning: redes neuronales profundas
        - Natural Language Processing: comprensión del lenguaje humano
        - Computer Vision: interpretación de imágenes y videos
        - Robotics: integración de IA en robots físicos
        
        DESAFÍOS Y CONSIDERACIONES ÉTICAS:
        - Sesgo algorítmico en decisiones automatizadas
        - Privacidad y protección de datos personales
        - Desplazamiento laboral por automatización
        - Transparencia y explicabilidad de algoritmos
        - Seguridad y control de sistemas autónomos
        
        FUTURO DE LA IA:
        La IA está transformando múltiples industrias y creando nuevas oportunidades
        de desarrollo tecnológico. Se espera que continúe evolucionando hacia
        sistemas más inteligentes y capaces, pero también más éticos y responsables.
        
        CONCLUSIÓN:
        La Inteligencia Artificial representa una de las tecnologías más
        transformadoras del siglo XXI, con el potencial de revolucionar
        la forma en que vivimos, trabajamos y nos relacionamos con la tecnología.
        """
    
    async def test_backend_health(self):
        """Verifica que el backend esté funcionando"""
        try:
            print("1️⃣ Verificando backend...")
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{self.backend_url}/health", timeout=10.0)
                if response.status_code == 200:
                    print("✅ Backend funcionando correctamente")
                    return True
                else:
                    print(f"❌ Backend error: {response.status_code}")
                    return False
        except Exception as e:
            print(f"❌ Error conectando al backend: {str(e)}")
            return False
    
    async def test_n8n_webhook(self):
        """Prueba el webhook de n8n con las APIs configuradas"""
        try:
            print("\n2️⃣ Probando webhook de n8n...")
            print(f"🔗 URL del webhook: {self.n8n_webhook_url}")
            
            payload = {
                "content": self.test_content,
                "content_type": "text",
                "user_id": "test_user",
                "job_id": f"test_job_{hash(self.test_content) % 1000000}",
                "images": {
                    "woman": "test_woman.jpg",
                    "man": "test_man.jpg"
                },
                "api_config": {
                    "huggingface": {
                        "url": self.huggingface_url,
                        "model": "facebook/bart-large-cnn"
                    },
                    "elevenlabs": {
                        "url": self.elevenlabs_url,
                        "voice_id": "JBFqnCBsd6RMkjVDRZzb"
                    },
                    "veed": {
                        "url": self.veed_fal_url,
                        "service": "fal.run/veed/fabric-1.0"
                    }
                }
            }
            
            print("📤 Enviando payload a n8n...")
            print(f"📄 Contenido: {len(self.test_content)} caracteres")
            print(f"🤖 Hugging Face: {self.huggingface_url}")
            print(f"🎵 Eleven Labs: {self.elevenlabs_url}")
            print(f"🎬 Veed (fal.run): {self.veed_fal_url}")
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.n8n_webhook_url,
                    json=payload,
                    timeout=120.0  # n8n puede tardar más
                )
                
                if response.status_code == 200:
                    result = response.json()
                    print("✅ Webhook de n8n respondió correctamente")
                    print("\n📋 RESULTADO COMPLETO:")
                    print("=" * 50)
                    print(json.dumps(result, indent=2, ensure_ascii=False))
                    print("=" * 50)
                    return True
                else:
                    print(f"❌ Error en webhook: {response.status_code}")
                    print(f"Respuesta: {response.text}")
                    return False
                    
        except Exception as e:
            print(f"❌ Error probando webhook: {str(e)}")
            return False
    
    async def test_individual_apis(self):
        """Prueba las APIs individualmente (opcional)"""
        print("\n3️⃣ Probando APIs individualmente...")
        
        # Test Hugging Face
        try:
            print("🤖 Probando Hugging Face...")
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.huggingface_url,
                    json={"inputs": self.test_content[:500]},  # Limitar texto
                    headers={"Authorization": f"Bearer {os.getenv('HUGGINGFACE_API_KEY', '')}"},
                    timeout=30.0
                )
                if response.status_code == 200:
                    print("✅ Hugging Face funcionando")
                else:
                    print(f"⚠️  Hugging Face: {response.status_code}")
        except Exception as e:
            print(f"⚠️  Hugging Face error: {str(e)}")
        
        # Test Eleven Labs
        try:
            print("🎵 Probando Eleven Labs...")
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.elevenlabs_url,
                    json={"text": "Test audio", "model_id": "eleven_multilingual_v2"},
                    headers={"xi-api-key": os.getenv('ELEVENLABS_API_KEY', '')},
                    timeout=30.0
                )
                if response.status_code == 200:
                    print("✅ Eleven Labs funcionando")
                else:
                    print(f"⚠️  Eleven Labs: {response.status_code}")
        except Exception as e:
            print(f"⚠️  Eleven Labs error: {str(e)}")
    
    async def run_complete_test(self):
        """Ejecuta la prueba completa"""
        print("🧪 PRUEBA CON TUS APIs CONFIGURADAS")
        print("=" * 60)
        print("APIs configuradas:")
        print(f"🤖 Hugging Face: {self.huggingface_url}")
        print(f"🎵 Eleven Labs: {self.elevenlabs_url}")
        print(f"🎬 Veed (fal.run): {self.veed_fal_url}")
        print("=" * 60)
        
        # 1. Verificar backend
        if not await self.test_backend_health():
            print("\n❌ Backend no disponible. Ejecuta: python main.py")
            return False
        
        # 2. Probar webhook de n8n
        if not await self.test_n8n_webhook():
            print("\n❌ Webhook de n8n falló")
            return False
        
        # 3. Probar APIs individuales (opcional)
        await self.test_individual_apis()
        
        print("\n🎉 ¡PRUEBA COMPLETADA!")
        print("✅ Tu webhook está funcionando con las APIs configuradas")
        return True

async def main():
    """Función principal"""
    tester = TestWithYourAPIs()
    
    # Verificar configuración
    if not os.getenv("N8N_WEBHOOK_URL") or "tu-n8n-instancia.com" in os.getenv("N8N_WEBHOOK_URL", ""):
        print("⚠️  ADVERTENCIA: N8N_WEBHOOK_URL no configurado")
        print("Configura la variable de entorno o modifica el script")
        print("Ejemplo: export N8N_WEBHOOK_URL=https://tu-n8n.com/webhook/studyspark")
    
    try:
        success = await tester.run_complete_test()
        return success
    except KeyboardInterrupt:
        print("\n⏹️  Prueba interrumpida")
        return False
    except Exception as e:
        print(f"\n💥 Error inesperado: {str(e)}")
        return False

if __name__ == "__main__":
    success = asyncio.run(main())
    exit(0 if success else 1)
