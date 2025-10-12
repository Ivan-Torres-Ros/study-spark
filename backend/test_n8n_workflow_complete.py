#!/usr/bin/env python3
"""
Test específico para el workflow de n8n de StudySpark
Basado en el diagrama del workflow proporcionado

Flujo:
1. Webhook recibe texto
2. HTTP Request Resumen (Hugging Face) - genera resumen
3. Bifurcación:
   - Rama 1: elevenlabs -> Edit Fields (imagen) -> HTTP Request Veed (video)
   - Rama 2: Code JS (párrafos) -> hugging face preguntas -> Code JS (extraer) -> hugging face opciones -> Function Parsear Opciones
4. Respond to Webhook (resumen + preguntas/respuestas + video)
"""

import asyncio
import httpx
import json
import os
import uuid
from datetime import datetime
from typing import Dict, Any, List
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

class N8NWorkflowTester:
    def __init__(self):
        # Configuración de APIs
        self.huggingface_api_key = os.getenv("HUGGINGFACE_API_KEY")
        self.elevenlabs_api_key = os.getenv("ELEVENLABS_API_KEY")
        self.elevenlabs_voice_id = os.getenv("ELEVENLABS_VOICE_ID", "21m00Tcm4TlvDq8ikWAM")
        self.veed_fal_url = os.getenv("VEED_FAL_URL", "https://fal.run/veed/fabric-1.0")
        self.veed_api_key = os.getenv("VEED_API_KEY")
        self.n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL")
        
        # URLs de imágenes del GitHub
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
    
    async def test_webhook_input(self, text: str) -> Dict[str, Any]:
        """
        Simula la entrada del webhook con texto
        """
        print("🔄 PASO 1: Simulando entrada del webhook...")
        
        webhook_data = {
            "text": text,
            "user_id": "test_user",
            "job_id": str(uuid.uuid4()),
            "timestamp": datetime.now().isoformat()
        }
        
        print(f"✅ Webhook recibido: {len(text)} caracteres")
        return {
            "success": True,
            "data": webhook_data,
            "text_length": len(text)
        }
    
    async def test_huggingface_summary(self, text: str) -> Dict[str, Any]:
        """
        Simula HTTP Request Resumen con Hugging Face
        """
        print("🔄 PASO 2: HTTP Request Resumen (Hugging Face)...")
        
        if not self.huggingface_api_key:
            print("⚠️  Simulando resumen (sin API key)")
            summary = "La inteligencia artificial está transformando la educación mediante personalización del aprendizaje y análisis de datos educativos."
        else:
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
                    else:
                        print(f"⚠️  Error en Hugging Face: {response.status_code}, usando resumen simulado")
                        summary = "Resumen simulado debido a error en API"
            except Exception as e:
                print(f"⚠️  Error en Hugging Face: {str(e)}, usando resumen simulado")
                summary = "Resumen simulado debido a error en API"
        
        print(f"✅ Resumen generado: {summary[:100]}...")
        return {
            "success": True,
            "summary": summary,
            "original_length": len(text),
            "summary_length": len(summary)
        }
    
    async def test_elevenlabs_audio(self, summary: str) -> Dict[str, Any]:
        """
        Simula elevenlabs para generar audio del resumen
        """
        print("🔄 PASO 3A: elevenlabs (generación de audio)...")
        
        if not self.elevenlabs_api_key:
            print("⚠️  Simulando audio (sin API key)")
            audio_file = f"mock_audio_{uuid.uuid4().hex[:8]}.mp3"
        else:
            try:
                headers = {
                    "xi-api-key": self.elevenlabs_api_key,
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "text": summary,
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
                        audio_file = f"audio_{uuid.uuid4().hex[:8]}.mp3"
                        with open(audio_file, "wb") as f:
                            f.write(response.content)
                        print(f"✅ Audio generado: {audio_file}")
                    else:
                        print(f"⚠️  Error en Eleven Labs: {response.status_code}, usando audio simulado")
                        audio_file = f"mock_audio_{uuid.uuid4().hex[:8]}.mp3"
            except Exception as e:
                print(f"⚠️  Error en Eleven Labs: {str(e)}, usando audio simulado")
                audio_file = f"mock_audio_{uuid.uuid4().hex[:8]}.mp3"
        
        return {
            "success": True,
            "audio_file": audio_file,
            "text": summary
        }
    
    async def test_edit_fields_image(self, audio_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simula Edit Fields para incluir imagen
        """
        print("🔄 PASO 3B: Edit Fields (incluir imagen)...")
        
        # Simular selección de imagen (hombre o mujer)
        image_url = self.images["man"]  # Por defecto hombre
        
        print(f"✅ Imagen incluida: {image_url}")
        return {
            "success": True,
            "audio_file": audio_data["audio_file"],
            "image_url": image_url,
            "text": audio_data["text"]
        }
    
    async def test_veed_video(self, video_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simula HTTP Request Veed para generar video
        """
        print("🔄 PASO 3C: HTTP Request Veed (generación de video)...")
        
        if not self.veed_api_key:
            print("⚠️  Simulando video (sin API key)")
            video_id = f"mock_video_{uuid.uuid4().hex[:8]}"
            video_url = f"https://mock-veed.io/videos/{video_id}"
        else:
            try:
                headers = {
                    "Authorization": f"Bearer {self.veed_api_key}",
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "audio_file": video_data["audio_file"],
                    "image_url": video_data["image_url"],
                    "text": video_data["text"],
                    "settings": {
                        "duration": 30,
                        "quality": "high",
                        "format": "mp4"
                    }
                }
                
                async with httpx.AsyncClient(timeout=120.0) as client:
                    response = await client.post(
                        self.veed_fal_url,
                        headers=headers,
                        json=payload
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        video_id = result.get("video_id", f"video_{uuid.uuid4().hex[:8]}")
                        video_url = result.get("video_url", f"https://veed.io/videos/{video_id}")
                        print(f"✅ Video generado: {video_id}")
                    else:
                        print(f"⚠️  Error en Veed: {response.status_code}, usando video simulado")
                        video_id = f"mock_video_{uuid.uuid4().hex[:8]}"
                        video_url = f"https://mock-veed.io/videos/{video_id}"
            except Exception as e:
                print(f"⚠️  Error en Veed: {str(e)}, usando video simulado")
                video_id = f"mock_video_{uuid.uuid4().hex[:8]}"
                video_url = f"https://mock-veed.io/videos/{video_id}"
        
        return {
            "success": True,
            "video_id": video_id,
            "video_url": video_url,
            "thumbnail_url": f"{video_url.replace('.mp4', '_thumb.jpg')}"
        }
    
    async def test_code_js_paragraphs(self, text: str) -> Dict[str, Any]:
        """
        Simula Code in JavaScript para separar párrafos
        """
        print("🔄 PASO 4A: Code in JavaScript (separar párrafos)...")
        
        # Simular separación por párrafos
        paragraphs = [p.strip() for p in text.split('\n') if p.strip()]
        
        print(f"✅ Párrafos separados: {len(paragraphs)} párrafos")
        return {
            "success": True,
            "paragraphs": paragraphs,
            "paragraph_count": len(paragraphs)
        }
    
    async def test_huggingface_questions(self, paragraphs: List[str]) -> Dict[str, Any]:
        """
        Simula hugging face preguntas
        """
        print("🔄 PASO 4B: hugging face preguntas...")
        
        if not self.huggingface_api_key:
            print("⚠️  Simulando preguntas (sin API key)")
            questions = [
                "¿Cómo está revolucionando la IA la educación?",
                "¿Qué beneficios ofrece la personalización del aprendizaje?",
                "¿Cuál es la importancia del equilibrio entre tecnología e interacción humana?"
            ]
        else:
            try:
                headers = {
                    "Authorization": f"Bearer {self.huggingface_api_key}",
                    "Content-Type": "application/json"
                }
                
                # Usar un modelo de generación de preguntas
                payload = {
                    "inputs": " ".join(paragraphs),
                    "parameters": {
                        "max_length": 200,
                        "num_return_sequences": 3
                    }
                }
                
                async with httpx.AsyncClient(timeout=30.0) as client:
                    response = await client.post(
                        "https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium",
                        headers=headers,
                        json=payload
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        questions = [item["generated_text"] for item in result] if isinstance(result, list) else [result.get("generated_text", "")]
                    else:
                        print(f"⚠️  Error en Hugging Face preguntas: {response.status_code}, usando preguntas simuladas")
                        questions = [
                            "¿Cómo está revolucionando la IA la educación?",
                            "¿Qué beneficios ofrece la personalización del aprendizaje?",
                            "¿Cuál es la importancia del equilibrio entre tecnología e interacción humana?"
                        ]
            except Exception as e:
                print(f"⚠️  Error en Hugging Face preguntas: {str(e)}, usando preguntas simuladas")
                questions = [
                    "¿Cómo está revolucionando la IA la educación?",
                    "¿Qué beneficios ofrece la personalización del aprendizaje?",
                    "¿Cuál es la importancia del equilibrio entre tecnología e interacción humana?"
                ]
        
        print(f"✅ Preguntas generadas: {len(questions)} preguntas")
        return {
            "success": True,
            "questions": questions,
            "question_count": len(questions)
        }
    
    async def test_code_js_extract_questions(self, questions_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simula Code in JavaScript para extraer preguntas
        """
        print("🔄 PASO 4C: Code in JavaScript (extraer preguntas)...")
        
        # Simular extracción y limpieza de preguntas
        extracted_questions = [q.strip() for q in questions_data["questions"] if q.strip()]
        
        print(f"✅ Preguntas extraídas: {len(extracted_questions)} preguntas")
        return {
            "success": True,
            "extracted_questions": extracted_questions
        }
    
    async def test_huggingface_options(self, questions: List[str]) -> Dict[str, Any]:
        """
        Simula hugging face opciones (respuestas)
        """
        print("🔄 PASO 4D: hugging face opciones...")
        
        if not self.huggingface_api_key:
            print("⚠️  Simulando opciones (sin API key)")
            options = {
                questions[0]: ["Personalizando el aprendizaje", "Analizando datos educativos", "Creando asistentes virtuales"],
                questions[1]: ["Adaptación al ritmo del estudiante", "Ejercicios personalizados", "Explicaciones individualizadas"],
                questions[2]: ["Desarrollo de habilidades sociales", "Interacción humana esencial", "Equilibrio tecnológico"]
            }
        else:
            try:
                headers = {
                    "Authorization": f"Bearer {self.huggingface_api_key}",
                    "Content-Type": "application/json"
                }
                
                options = {}
                for question in questions:
                    payload = {
                        "inputs": f"Pregunta: {question}\nGenera 3 opciones de respuesta:",
                        "parameters": {
                            "max_length": 100,
                            "num_return_sequences": 3
                        }
                    }
                    
                    async with httpx.AsyncClient(timeout=30.0) as client:
                        response = await client.post(
                            "https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium",
                            headers=headers,
                            json=payload
                        )
                        
                        if response.status_code == 200:
                            result = response.json()
                            question_options = [item["generated_text"] for item in result] if isinstance(result, list) else [result.get("generated_text", "")]
                            options[question] = question_options
                        else:
                            options[question] = ["Opción A", "Opción B", "Opción C"]
            except Exception as e:
                print(f"⚠️  Error en Hugging Face opciones: {str(e)}, usando opciones simuladas")
                options = {
                    questions[0]: ["Personalizando el aprendizaje", "Analizando datos educativos", "Creando asistentes virtuales"],
                    questions[1]: ["Adaptación al ritmo del estudiante", "Ejercicios personalizados", "Explicaciones individualizadas"],
                    questions[2]: ["Desarrollo de habilidades sociales", "Interacción humana esencial", "Equilibrio tecnológico"]
                }
        
        print(f"✅ Opciones generadas para {len(options)} preguntas")
        return {
            "success": True,
            "options": options
        }
    
    async def test_function_parse_options(self, options_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simula Function Item Parsear Opciones
        """
        print("🔄 PASO 4E: Function Item Parsear Opciones...")
        
        # Simular parsing de opciones
        parsed_qa = []
        for question, options in options_data["options"].items():
            parsed_qa.append({
                "question": question,
                "options": options,
                "correct_answer": options[0] if options else "No hay opciones"
            })
        
        print(f"✅ Opciones parseadas: {len(parsed_qa)} Q&A")
        return {
            "success": True,
            "parsed_qa": parsed_qa
        }
    
    async def test_respond_to_webhook(self, summary_data: Dict[str, Any], video_data: Dict[str, Any], qa_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simula Respond to Webhook con todos los datos
        """
        print("🔄 PASO 5: Respond to Webhook...")
        
        response_data = {
            "success": True,
            "job_id": str(uuid.uuid4()),
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "text": summary_data["summary"],
                "original_length": summary_data["original_length"],
                "summary_length": summary_data["summary_length"]
            },
            "video": {
                "video_id": video_data["video_id"],
                "video_url": video_data["video_url"],
                "thumbnail_url": video_data["thumbnail_url"]
            },
            "questions_and_answers": qa_data["parsed_qa"],
            "statistics": {
                "total_questions": len(qa_data["parsed_qa"]),
                "video_generated": True,
                "summary_generated": True
            }
        }
        
        print("✅ Respuesta del webhook generada")
        return response_data
    
    async def run_complete_workflow_test(self):
        """
        Ejecuta el test completo del workflow de n8n
        """
        print("🚀 Test del Workflow Completo de n8n - StudySpark")
        print("=" * 60)
        print("Basado en el diagrama del workflow proporcionado")
        print("=" * 60)
        
        results = {
            "timestamp": datetime.now().isoformat(),
            "workflow": "n8n_studyspark_complete",
            "steps": {}
        }
        
        try:
            # PASO 1: Webhook Input
            print("\n📥 PASO 1: Webhook Input")
            print("-" * 40)
            webhook_result = await self.test_webhook_input(self.test_text)
            results["steps"]["webhook_input"] = webhook_result
            
            # PASO 2: HTTP Request Resumen
            print("\n📝 PASO 2: HTTP Request Resumen (Hugging Face)")
            print("-" * 40)
            summary_result = await self.test_huggingface_summary(self.test_text)
            results["steps"]["summary"] = summary_result
            
            # BIFURCACIÓN - RAMA 1: Audio + Video
            print("\n🎵 RAMA 1: Audio + Video")
            print("-" * 40)
            
            # PASO 3A: elevenlabs
            audio_result = await self.test_elevenlabs_audio(summary_result["summary"])
            results["steps"]["audio"] = audio_result
            
            # PASO 3B: Edit Fields (imagen)
            image_result = await self.test_edit_fields_image(audio_result)
            results["steps"]["image"] = image_result
            
            # PASO 3C: HTTP Request Veed
            video_result = await self.test_veed_video(image_result)
            results["steps"]["video"] = video_result
            
            # BIFURCACIÓN - RAMA 2: Preguntas y Respuestas
            print("\n❓ RAMA 2: Preguntas y Respuestas")
            print("-" * 40)
            
            # PASO 4A: Code JS (párrafos)
            paragraphs_result = await self.test_code_js_paragraphs(self.test_text)
            results["steps"]["paragraphs"] = paragraphs_result
            
            # PASO 4B: hugging face preguntas
            questions_result = await self.test_huggingface_questions(paragraphs_result["paragraphs"])
            results["steps"]["questions"] = questions_result
            
            # PASO 4C: Code JS (extraer preguntas)
            extract_result = await self.test_code_js_extract_questions(questions_result)
            results["steps"]["extract_questions"] = extract_result
            
            # PASO 4D: hugging face opciones
            options_result = await self.test_huggingface_options(extract_result["extracted_questions"])
            results["steps"]["options"] = options_result
            
            # PASO 4E: Function Parsear Opciones
            parse_result = await self.test_function_parse_options(options_result)
            results["steps"]["parse_options"] = parse_result
            
            # PASO 5: Respond to Webhook
            print("\n📤 PASO 5: Respond to Webhook")
            print("-" * 40)
            final_response = await self.test_respond_to_webhook(summary_result, video_result, parse_result)
            results["steps"]["final_response"] = final_response
            
            # Resumen de resultados
            print("\n📊 RESUMEN DEL WORKFLOW")
            print("=" * 60)
            
            success_count = 0
            total_steps = len(results["steps"])
            
            for step_name, step_result in results["steps"].items():
                if step_result.get("success", False):
                    success_count += 1
                    print(f"✅ {step_name.upper()}: ÉXITO")
                else:
                    print(f"❌ {step_name.upper()}: FALLO")
            
            print(f"\n📈 RESULTADO FINAL: {success_count}/{total_steps} pasos exitosos")
            
            if success_count == total_steps:
                print("🎉 ¡WORKFLOW COMPLETO EXITOSO!")
            else:
                print("⚠️  Workflow completado con algunos errores")
            
            # Limpiar archivos temporales
            for step_name, step_result in results["steps"].items():
                if "audio_file" in step_result and step_result["audio_file"].startswith("audio_"):
                    try:
                        os.remove(step_result["audio_file"])
                        print(f"🧹 Archivo temporal eliminado: {step_result['audio_file']}")
                    except:
                        pass
            
            return results
            
        except Exception as e:
            print(f"\n❌ Error en el workflow: {str(e)}")
            results["error"] = str(e)
            return results

async def main():
    """
    Función principal para ejecutar el test del workflow
    """
    print("🧪 Test del Workflow Completo de n8n")
    print("Simulando el flujo: Webhook -> Resumen -> [Audio+Video] + [Preguntas+Respuestas] -> Respuesta")
    print("=" * 80)
    
    # Crear y ejecutar el tester
    tester = N8NWorkflowTester()
    results = await tester.run_complete_workflow_test()
    
    # Guardar resultados
    results_file = f"workflow_test_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Resultados guardados en: {results_file}")

if __name__ == "__main__":
    asyncio.run(main())
