#!/usr/bin/env python3
"""
Test completo del flujo de n8n para StudySpark
Prueba: Texto -> Resumen (Hugging Face) -> Audio (Eleven Labs) -> Video (con imagen del GitHub)
"""

import asyncio
import httpx
import json
import os
import uuid
from datetime import datetime
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

class N8NFlowTester:
    def __init__(self):
        self.n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL")
        self.huggingface_api_key = os.getenv("HUGGINGFACE_API_KEY")
        self.elevenlabs_api_key = os.getenv("ELEVENLABS_API_KEY")
        self.elevenlabs_voice_id = os.getenv("ELEVENLABS_VOICE_ID", "21m00Tcm4TlvDq8ikWAM")  # Voice por defecto
        self.veed_api_key = os.getenv("VEED_API_KEY")
        
        # URLs de imágenes del GitHub (ejemplo)
        self.images = {
            "man": "https://raw.githubusercontent.com/your-repo/study-spark/main/assets/images/man-avatar.png",
            "woman": "https://raw.githubusercontent.com/your-repo/study-spark/main/assets/images/woman-avatar.png"
        }
        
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
    
    async def test_huggingface_summary(self, text: str) -> Dict[str, Any]:
        """
        Prueba el resumen con Hugging Face
        """
        print("🔄 Probando resumen con Hugging Face...")
        
        try:
            headers = {
                "Authorization": f"Bearer {self.huggingface_api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "inputs": text,
                "parameters": {
                    "max_length": 150,
                    "min_length": 30,
                    "do_sample": False
                }
            }
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    "https://api-inference.huggingface.co/models/facebook/bart-large-cnn",
                    headers=headers,
                    json=payload
                )
                
                if response.status_code == 200:
                    result = response.json()
                    summary = result[0]["summary_text"] if isinstance(result, list) else result.get("summary_text", "")
                    
                    print(f"✅ Resumen generado: {summary[:100]}...")
                    return {
                        "success": True,
                        "summary": summary,
                        "original_length": len(text),
                        "summary_length": len(summary)
                    }
                else:
                    print(f"❌ Error en Hugging Face: {response.status_code}")
                    return {"success": False, "error": f"HTTP {response.status_code}"}
                    
        except Exception as e:
            print(f"❌ Error en Hugging Face: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def test_elevenlabs_audio(self, text: str) -> Dict[str, Any]:
        """
        Prueba la generación de audio con Eleven Labs
        """
        print("🔄 Probando generación de audio con Eleven Labs...")
        
        try:
            headers = {
                "xi-api-key": self.elevenlabs_api_key,
                "Content-Type": "application/json"
            }
            
            payload = {
                "text": text,
                "model_id": "eleven_multilingual_v2",
                "voice_settings": {
                    "stability": 0.5,
                    "similarity_boost": 0.5,
                    "style": 0.0,
                    "use_speaker_boost": True
                }
            }
            
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(
                    f"https://api.elevenlabs.io/v1/text-to-speech/{self.elevenlabs_voice_id}",
                    headers=headers,
                    json=payload
                )
                
                if response.status_code == 200:
                    # Guardar el audio en un archivo temporal
                    audio_filename = f"test_audio_{uuid.uuid4().hex[:8]}.mp3"
                    with open(audio_filename, "wb") as f:
                        f.write(response.content)
                    
                    print(f"✅ Audio generado: {audio_filename}")
                    return {
                        "success": True,
                        "audio_file": audio_filename,
                        "size_bytes": len(response.content),
                        "text_length": len(text)
                    }
                else:
                    print(f"❌ Error en Eleven Labs: {response.status_code}")
                    return {"success": False, "error": f"HTTP {response.status_code}"}
                    
        except Exception as e:
            print(f"❌ Error en Eleven Labs: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def test_veed_video_creation(self, script: str, audio_file: str, image_url: str) -> Dict[str, Any]:
        """
        Prueba la creación de video con Veed.io
        """
        print("🔄 Probando creación de video con Veed.io...")
        
        try:
            headers = {
                "Authorization": f"Bearer {self.veed_api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "title": f"StudySpark Test Video - {datetime.now().strftime('%Y%m%d_%H%M%S')}",
                "description": "Video de prueba generado automáticamente",
                "script": script,
                "voice": audio_file,  # Archivo de audio local
                "images": [image_url],
                "settings": {
                    "duration": 30,
                    "quality": "high",
                    "format": "mp4",
                    "resolution": "1080p"
                }
            }
            
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    "https://api.veed.io/v1/projects",
                    headers=headers,
                    json=payload
                )
                
                if response.status_code == 200:
                    result = response.json()
                    print(f"✅ Video creado: {result.get('video_id', 'N/A')}")
                    return {
                        "success": True,
                        "video_id": result.get("video_id"),
                        "video_url": result.get("video_url"),
                        "thumbnail_url": result.get("thumbnail_url"),
                        "status": result.get("status")
                    }
                else:
                    print(f"❌ Error en Veed.io: {response.status_code}")
                    return {"success": False, "error": f"HTTP {response.status_code}"}
                    
        except Exception as e:
            print(f"❌ Error en Veed.io: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def test_n8n_webhook_flow(self, text: str) -> Dict[str, Any]:
        """
        Prueba el flujo completo a través del webhook de n8n
        """
        print("🔄 Probando flujo completo con n8n webhook...")
        
        try:
            job_id = str(uuid.uuid4())
            
            payload = {
                "content": text,
                "content_type": "text",
                "user_id": "test_user",
                "job_id": job_id,
                "images": self.images
            }
            
            async with httpx.AsyncClient(timeout=300.0) as client:
                response = await client.post(
                    self.n8n_webhook_url,
                    json=payload
                )
                
                if response.status_code == 200:
                    result = response.json()
                    print(f"✅ Flujo n8n completado: {result.get('success', False)}")
                    return {
                        "success": True,
                        "job_id": job_id,
                        "result": result
                    }
                else:
                    print(f"❌ Error en n8n webhook: {response.status_code}")
                    return {"success": False, "error": f"HTTP {response.status_code}"}
                    
        except Exception as e:
            print(f"❌ Error en n8n webhook: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def run_complete_test(self):
        """
        Ejecuta todas las pruebas del flujo completo
        """
        print("🚀 Iniciando pruebas del flujo completo de StudySpark")
        print("=" * 60)
        
        results = {
            "timestamp": datetime.now().isoformat(),
            "tests": {}
        }
        
        # 1. Prueba de resumen con Hugging Face
        print("\n📝 PASO 1: Resumen con Hugging Face")
        print("-" * 40)
        summary_result = await self.test_huggingface_summary(self.test_text)
        results["tests"]["huggingface"] = summary_result
        
        if not summary_result["success"]:
            print("❌ Falló el resumen, no se puede continuar")
            return results
        
        summary_text = summary_result["summary"]
        
        # 2. Prueba de generación de audio
        print("\n🎵 PASO 2: Generación de audio con Eleven Labs")
        print("-" * 40)
        audio_result = await self.test_elevenlabs_audio(summary_text)
        results["tests"]["elevenlabs"] = audio_result
        
        if not audio_result["success"]:
            print("❌ Falló la generación de audio, no se puede continuar")
            return results
        
        audio_file = audio_result["audio_file"]
        
        # 3. Prueba de creación de video
        print("\n🎬 PASO 3: Creación de video con Veed.io")
        print("-" * 40)
        video_result = await self.test_veed_video_creation(
            summary_text, 
            audio_file, 
            self.images["man"]  # Usar imagen de hombre
        )
        results["tests"]["veed"] = video_result
        
        # 4. Prueba del flujo completo con n8n
        print("\n🔄 PASO 4: Flujo completo con n8n")
        print("-" * 40)
        n8n_result = await self.test_n8n_webhook_flow(self.test_text)
        results["tests"]["n8n_flow"] = n8n_result
        
        # Resumen de resultados
        print("\n📊 RESUMEN DE RESULTADOS")
        print("=" * 60)
        
        for test_name, test_result in results["tests"].items():
            status = "✅ ÉXITO" if test_result.get("success", False) else "❌ FALLO"
            print(f"{test_name.upper()}: {status}")
            if not test_result.get("success", False) and "error" in test_result:
                print(f"  Error: {test_result['error']}")
        
        # Limpiar archivos temporales
        if audio_result.get("success") and "audio_file" in audio_result:
            try:
                os.remove(audio_result["audio_file"])
                print(f"\n🧹 Archivo temporal eliminado: {audio_result['audio_file']}")
            except:
                pass
        
        return results

async def main():
    """
    Función principal para ejecutar las pruebas
    """
    print("🧪 Test del flujo completo de StudySpark")
    print("Texto -> Resumen -> Audio -> Video")
    print("=" * 60)
    
    # Verificar variables de entorno
    required_vars = [
        "HUGGINGFACE_API_KEY",
        "ELEVENLABS_API_KEY", 
        "VEED_API_KEY",
        "N8N_WEBHOOK_URL"
    ]
    
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print("❌ Variables de entorno faltantes:")
        for var in missing_vars:
            print(f"  - {var}")
        print("\nPor favor, configura estas variables en tu archivo .env")
        return
    
    # Crear y ejecutar el tester
    tester = N8NFlowTester()
    results = await tester.run_complete_test()
    
    # Guardar resultados en archivo
    results_file = f"test_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Resultados guardados en: {results_file}")

if __name__ == "__main__":
    asyncio.run(main())
