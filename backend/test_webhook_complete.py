#!/usr/bin/env python3
"""
Archivo de prueba para verificar el webhook completo de StudySpark
Flujo: PDF → Extracción → Resumen (Hugging Face) → Audio (Eleven Labs) → Video (Veed)

Este archivo prueba todo el pipeline:
1. Sube un PDF de prueba
2. Extrae el texto del PDF
3. Envía a n8n para procesamiento
4. n8n usa Hugging Face para resumir
5. n8n usa Eleven Labs para generar audio
6. n8n usa Veed para crear video con imágenes
7. Recibe el resultado final
"""

import asyncio
import httpx
import json
import os
import base64
from pathlib import Path
from typing import Dict, Any, Optional
import PyPDF2
import io

class WebhookTester:
    def __init__(self):
        self.base_url = "http://localhost:8000"
        self.n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL", "https://your-n8n-instance.com/webhook/studyspark")
        self.test_pdf_path = "test_document.pdf"
        self.test_images = {
            "woman": "test_woman.jpg",
            "man": "test_man.jpg"
        }
        
    def create_test_pdf(self) -> str:
        """Crea un PDF de prueba con contenido educativo"""
        try:
            from reportlab.pdfgen import canvas
            from reportlab.lib.pagesizes import letter
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
            
            # Crear PDF con contenido de prueba
            c = canvas.Canvas(self.test_pdf_path, pagesize=letter)
            width, height = letter
            
            # Título
            c.setFont("Helvetica-Bold", 16)
            c.drawString(100, height - 100, "Introducción a la Inteligencia Artificial")
            
            # Contenido
            c.setFont("Helvetica", 12)
            content = [
                "La Inteligencia Artificial (IA) es una rama de la informática que se enfoca en crear",
                "sistemas capaces de realizar tareas que normalmente requieren inteligencia humana.",
                "",
                "Tipos de IA:",
                "1. IA Débil: Sistemas diseñados para tareas específicas",
                "2. IA Fuerte: Sistemas con inteligencia general comparable a la humana",
                "",
                "Aplicaciones principales:",
                "- Reconocimiento de patrones",
                "- Procesamiento de lenguaje natural",
                "- Visión por computadora",
                "- Sistemas de recomendación",
                "",
                "La IA está transformando múltiples industrias y creando nuevas oportunidades",
                "de desarrollo tecnológico en el siglo XXI."
            ]
            
            y_position = height - 150
            for line in content:
                if y_position < 100:  # Nueva página si es necesario
                    c.showPage()
                    y_position = height - 50
                c.drawString(100, y_position, line)
                y_position -= 20
            
            c.save()
            print(f"✅ PDF de prueba creado: {self.test_pdf_path}")
            return self.test_pdf_path
            
        except ImportError:
            # Si no tiene reportlab, crear un PDF simple
            print("⚠️  reportlab no disponible, creando PDF básico...")
            return self.create_simple_test_pdf()
    
    def create_simple_test_pdf(self) -> str:
        """Crea un PDF básico sin dependencias externas"""
        # Crear contenido de texto simple
        content = """
        INTRODUCCIÓN A LA INTELIGENCIA ARTIFICIAL
        
        La Inteligencia Artificial (IA) es una rama de la informática que se enfoca en crear
        sistemas capaces de realizar tareas que normalmente requieren inteligencia humana.
        
        TIPOS DE IA:
        1. IA Débil: Sistemas diseñados para tareas específicas
        2. IA Fuerte: Sistemas con inteligencia general comparable a la humana
        
        APLICACIONES PRINCIPALES:
        - Reconocimiento de patrones
        - Procesamiento de lenguaje natural
        - Visión por computadora
        - Sistemas de recomendación
        
        La IA está transformando múltiples industrias y creando nuevas oportunidades
        de desarrollo tecnológico en el siglo XXI.
        """
        
        # Guardar como archivo de texto (simulando PDF)
        with open("test_content.txt", "w", encoding="utf-8") as f:
            f.write(content)
        
        print("✅ Archivo de contenido creado: test_content.txt")
        return "test_content.txt"
    
    def create_test_images(self):
        """Crea imágenes de prueba para el video"""
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Crear imagen de mujer
            img_woman = Image.new('RGB', (400, 600), color='lightblue')
            draw = ImageDraw.Draw(img_woman)
            
            # Dibujar figura simple
            draw.ellipse([150, 100, 250, 200], fill='pink', outline='black', width=2)  # Cabeza
            draw.rectangle([175, 200, 225, 400], fill='lightblue', outline='black', width=2)  # Cuerpo
            draw.rectangle([150, 400, 175, 550], fill='lightblue', outline='black', width=2)  # Pierna izquierda
            draw.rectangle([225, 400, 250, 550], fill='lightblue', outline='black', width=2)  # Pierna derecha
            
            # Agregar texto
            try:
                font = ImageFont.truetype("arial.ttf", 20)
            except:
                font = ImageFont.load_default()
            
            draw.text((50, 50), "Mujer", fill='black', font=font)
            img_woman.save(self.test_images["woman"])
            print(f"✅ Imagen de mujer creada: {self.test_images['woman']}")
            
            # Crear imagen de hombre
            img_man = Image.new('RGB', (400, 600), color='lightgreen')
            draw = ImageDraw.Draw(img_man)
            
            # Dibujar figura simple
            draw.ellipse([150, 100, 250, 200], fill='lightcoral', outline='black', width=2)  # Cabeza
            draw.rectangle([175, 200, 225, 400], fill='lightgreen', outline='black', width=2)  # Cuerpo
            draw.rectangle([150, 400, 175, 550], fill='lightgreen', outline='black', width=2)  # Pierna izquierda
            draw.rectangle([225, 400, 250, 550], fill='lightgreen', outline='black', width=2)  # Pierna derecha
            
            draw.text((50, 50), "Hombre", fill='black', font=font)
            img_man.save(self.test_images["man"])
            print(f"✅ Imagen de hombre creada: {self.test_images['man']}")
            
        except ImportError:
            print("⚠️  PIL no disponible, creando archivos de imagen simulados...")
            # Crear archivos de imagen simulados
            for name, filename in self.test_images.items():
                with open(filename, "wb") as f:
                    f.write(b"fake_image_data")
                print(f"✅ Archivo de imagen simulado creado: {filename}")
    
    async def test_backend_health(self) -> bool:
        """Verifica que el backend esté funcionando"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{self.base_url}/health", timeout=10.0)
                if response.status_code == 200:
                    print("✅ Backend funcionando correctamente")
                    return True
                else:
                    print(f"❌ Backend no responde correctamente: {response.status_code}")
                    return False
        except Exception as e:
            print(f"❌ Error conectando al backend: {str(e)}")
            return False
    
    async def test_pdf_upload(self, pdf_path: str) -> Optional[Dict[str, Any]]:
        """Prueba la subida y procesamiento de PDF"""
        try:
            print(f"📤 Subiendo PDF: {pdf_path}")
            
            with open(pdf_path, "rb") as f:
                files = {"file": (pdf_path, f, "application/pdf")}
                
                async with httpx.AsyncClient() as client:
                    response = await client.post(
                        f"{self.base_url}/process",
                        files=files,
                        timeout=60.0
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        print("✅ PDF procesado exitosamente")
                        print(f"📊 Resumen generado con {len(result['summary']['topics'])} temas")
                        print(f"❓ Cuestionario generado con {len(result['quiz']['questions'])} preguntas")
                        return result
                    else:
                        print(f"❌ Error procesando PDF: {response.status_code}")
                        print(f"Respuesta: {response.text}")
                        return None
                        
        except Exception as e:
            print(f"❌ Error en subida de PDF: {str(e)}")
            return None
    
    async def test_n8n_webhook_direct(self, content: str) -> Optional[Dict[str, Any]]:
        """Prueba el webhook de n8n directamente"""
        try:
            print("🔗 Probando webhook de n8n directamente...")
            
            payload = {
                "content": content,
                "content_type": "text",
                "user_id": "test_user",
                "job_id": f"test_job_{hash(content) % 1000000}",
                "images": {
                    "woman": self.test_images["woman"],
                    "man": self.test_images["man"]
                }
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.n8n_webhook_url,
                    json=payload,
                    timeout=120.0  # n8n puede tardar más
                )
                
                if response.status_code == 200:
                    result = response.json()
                    print("✅ Webhook de n8n respondió correctamente")
                    print(f"📋 Resultado: {json.dumps(result, indent=2, ensure_ascii=False)}")
                    return result
                else:
                    print(f"❌ Error en webhook de n8n: {response.status_code}")
                    print(f"Respuesta: {response.text}")
                    return None
                    
        except Exception as e:
            print(f"❌ Error probando webhook de n8n: {str(e)}")
            return None
    
    async def test_complete_flow(self):
        """Prueba el flujo completo"""
        print("🚀 Iniciando prueba del flujo completo...")
        print("=" * 60)
        
        # 1. Verificar backend
        print("\n1️⃣ Verificando backend...")
        if not await self.test_backend_health():
            print("❌ Backend no disponible, abortando prueba")
            return False
        
        # 2. Crear archivos de prueba
        print("\n2️⃣ Creando archivos de prueba...")
        pdf_path = self.create_test_pdf()
        self.create_test_images()
        
        # 3. Probar procesamiento de PDF
        print("\n3️⃣ Probando procesamiento de PDF...")
        pdf_result = await self.test_pdf_upload(pdf_path)
        if not pdf_result:
            print("❌ Falló el procesamiento de PDF")
            return False
        
        # 4. Extraer texto para n8n
        print("\n4️⃣ Extrayendo texto para n8n...")
        try:
            if pdf_path.endswith('.pdf'):
                with open(pdf_path, 'rb') as f:
                    pdf_reader = PyPDF2.PdfReader(f)
                    text_content = ""
                    for page in pdf_reader.pages:
                        text_content += page.extract_text() + "\n"
            else:
                with open(pdf_path, 'r', encoding='utf-8') as f:
                    text_content = f.read()
            
            print(f"📄 Texto extraído: {len(text_content)} caracteres")
            print(f"📝 Primeras 200 caracteres: {text_content[:200]}...")
            
        except Exception as e:
            print(f"❌ Error extrayendo texto: {str(e)}")
            return False
        
        # 5. Probar webhook de n8n
        print("\n5️⃣ Probando webhook de n8n...")
        webhook_result = await self.test_n8n_webhook_direct(text_content)
        if not webhook_result:
            print("❌ Falló el webhook de n8n")
            return False
        
        # 6. Resumen de resultados
        print("\n6️⃣ Resumen de resultados...")
        print("=" * 60)
        print("✅ FLUJO COMPLETO EXITOSO")
        print(f"📄 PDF procesado: {pdf_path}")
        print(f"🔗 Webhook n8n: {self.n8n_webhook_url}")
        print(f"📊 Resultado final: {json.dumps(webhook_result, indent=2, ensure_ascii=False)}")
        
        return True
    
    def cleanup(self):
        """Limpia archivos de prueba"""
        files_to_clean = [
            self.test_pdf_path,
            "test_content.txt",
            self.test_images["woman"],
            self.test_images["man"]
        ]
        
        for file_path in files_to_clean:
            try:
                if os.path.exists(file_path):
                    os.remove(file_path)
                    print(f"🗑️  Archivo eliminado: {file_path}")
            except Exception as e:
                print(f"⚠️  No se pudo eliminar {file_path}: {str(e)}")

async def main():
    """Función principal de prueba"""
    print("🧪 PRUEBA DEL WEBHOOK COMPLETO DE STUDYSPARK")
    print("=" * 60)
    print("Este script prueba el flujo completo:")
    print("PDF → Extracción → Resumen (Hugging Face) → Audio (Eleven Labs) → Video (Veed)")
    print("=" * 60)
    
    tester = WebhookTester()
    
    try:
        # Ejecutar prueba completa
        success = await tester.test_complete_flow()
        
        if success:
            print("\n🎉 ¡PRUEBA EXITOSA!")
            print("El webhook está funcionando correctamente")
        else:
            print("\n❌ PRUEBA FALLIDA")
            print("Revisa los errores anteriores")
    
    except KeyboardInterrupt:
        print("\n⏹️  Prueba interrumpida por el usuario")
    except Exception as e:
        print(f"\n💥 Error inesperado: {str(e)}")
    finally:
        # Limpiar archivos de prueba
        print("\n🧹 Limpiando archivos de prueba...")
        tester.cleanup()

if __name__ == "__main__":
    # Verificar variables de entorno
    if not os.getenv("N8N_WEBHOOK_URL"):
        print("⚠️  ADVERTENCIA: N8N_WEBHOOK_URL no está configurado")
        print("Configura la variable de entorno o modifica el script")
    
    # Ejecutar prueba
    asyncio.run(main())
