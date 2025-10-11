#!/usr/bin/env python3
"""
Prueba específica para enviar PDF como binario a n8n
Soluciona el error: "This operation expects the node's input data to contain a binary file 'data'"
"""

import asyncio
import httpx
import json
import os
import base64
from pathlib import Path

class PDFWebhookTester:
    def __init__(self):
        self.n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL", "https://tu-n8n-instancia.com/webhook/studyspark")
        self.backend_url = "http://localhost:8000"
        
    def create_test_pdf_content(self):
        """Crea contenido PDF de prueba"""
        # Contenido de texto que simula un PDF
        content = """
        INTRODUCCIÓN A LA INTELIGENCIA ARTIFICIAL
        
        La Inteligencia Artificial (IA) es una rama de la informática que se enfoca en crear
        sistemas capaces de realizar tareas que normalmente requieren inteligencia humana.
        
        HISTORIA DE LA IA:
        La IA tiene sus raíces en la década de 1950, cuando Alan Turing propuso la famosa
        "Prueba de Turing" para determinar si una máquina puede pensar como un humano.
        
        TIPOS DE IA:
        1. IA Débil (ANI): Sistemas diseñados para tareas específicas
        2. IA Fuerte (AGI): Sistemas con inteligencia general comparable a la humana
        3. Superinteligencia (ASI): IA que supera la inteligencia humana
        
        APLICACIONES PRINCIPALES:
        - Reconocimiento de patrones y visión por computadora
        - Procesamiento de lenguaje natural (NLP)
        - Sistemas de recomendación
        - Automatización de procesos
        - Vehículos autónomos
        - Diagnóstico médico
        
        TECNOLOGÍAS CLAVE:
        - Machine Learning: algoritmos que aprenden de datos
        - Deep Learning: redes neuronales profundas
        - Natural Language Processing: comprensión del lenguaje humano
        - Computer Vision: interpretación de imágenes y videos
        
        DESAFÍOS ÉTICOS:
        - Sesgo algorítmico en decisiones automatizadas
        - Privacidad y protección de datos personales
        - Desplazamiento laboral por automatización
        - Transparencia y explicabilidad de algoritmos
        
        FUTURO DE LA IA:
        La IA está transformando múltiples industrias y creando nuevas oportunidades
        de desarrollo tecnológico. Se espera que continúe evolucionando hacia
        sistemas más inteligentes y capaces, pero también más éticos y responsables.
        
        CONCLUSIÓN:
        La Inteligencia Artificial representa una de las tecnologías más
        transformadoras del siglo XXI, con el potencial de revolucionar
        la forma en que vivimos, trabajamos y nos relacionamos con la tecnología.
        """
        return content.strip()
    
    async def test_webhook_with_text(self):
        """Prueba el webhook enviando texto directamente (sin Extract from File)"""
        print("📝 Probando webhook con texto directo...")
        
        content = self.create_test_pdf_content()
        
        payload = {
            "content": content,
            "content_type": "text",
            "user_id": "test_user",
            "job_id": f"test_text_{hash(content) % 10000}",
            "images": {
                "woman": "test_woman.jpg",
                "man": "test_man.jpg"
            }
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.n8n_webhook_url,
                    json=payload,
                    timeout=60.0
                )
                
                print(f"📊 Código de respuesta: {response.status_code}")
                
                if response.status_code == 200:
                    result = response.json()
                    print("✅ Webhook respondió correctamente")
                    print(f"📋 Resultado: {json.dumps(result, indent=2, ensure_ascii=False)}")
                    return True
                else:
                    print(f"❌ Error: {response.status_code}")
                    print(f"📄 Respuesta: {response.text}")
                    return False
                    
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return False
    
    async def test_webhook_with_binary_pdf(self):
        """Prueba el webhook enviando PDF como binario"""
        print("📄 Probando webhook con PDF binario...")
        
        # Crear contenido PDF simulado
        pdf_content = self.create_test_pdf_content()
        
        # Convertir a base64 (simulando PDF binario)
        pdf_binary = base64.b64encode(pdf_content.encode('utf-8')).decode('utf-8')
        
        payload = {
            "data": pdf_binary,  # Campo 'data' que espera Extract from File
            "filename": "test_document.pdf",
            "mimeType": "application/pdf",
            "content_type": "pdf",
            "user_id": "test_user",
            "job_id": f"test_pdf_{hash(pdf_content) % 10000}",
            "images": {
                "woman": "test_woman.jpg",
                "man": "test_man.jpg"
            }
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.n8n_webhook_url,
                    json=payload,
                    timeout=60.0
                )
                
                print(f"📊 Código de respuesta: {response.status_code}")
                
                if response.status_code == 200:
                    result = response.json()
                    print("✅ Webhook respondió correctamente")
                    print(f"📋 Resultado: {json.dumps(result, indent=2, ensure_ascii=False)}")
                    return True
                else:
                    print(f"❌ Error: {response.status_code}")
                    print(f"📄 Respuesta: {response.text}")
                    return False
                    
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return False
    
    async def run_both_tests(self):
        """Ejecuta ambas pruebas"""
        print("🧪 PRUEBAS DEL WEBHOOK CON DIFERENTES FORMATOS")
        print("=" * 60)
        
        # Prueba 1: Texto directo (sin Extract from File)
        print("\n1️⃣ PRUEBA: Texto directo (sin Extract from File)")
        print("📋 Esta prueba evita el nodo 'Extract from File'")
        success1 = await self.test_webhook_with_text()
        
        # Prueba 2: PDF binario (con Extract from File)
        print("\n2️⃣ PRUEBA: PDF binario (con Extract from File)")
        print("📋 Esta prueba envía PDF como binario")
        success2 = await self.test_webhook_with_binary_pdf()
        
        # Resumen
        print("\n📊 RESUMEN DE PRUEBAS:")
        print("=" * 40)
        print(f"✅ Texto directo: {'ÉXITO' if success1 else 'FALLO'}")
        print(f"✅ PDF binario: {'ÉXITO' if success2 else 'FALLO'}")
        
        if success1:
            print("\n🎉 RECOMENDACIÓN:")
            print("✅ Usa el flujo con texto directo (sin Extract from File)")
            print("📋 Conecta: Webhook → Hugging Face → Eleven Labs → Veed")
        elif success2:
            print("\n🎉 RECOMENDACIÓN:")
            print("✅ Usa el flujo con PDF binario (con Extract from File)")
            print("📋 Conecta: Webhook → Extract from File → Hugging Face → Eleven Labs → Veed")
        else:
            print("\n❌ AMBAS PRUEBAS FALLARON")
            print("📋 Revisa la configuración de n8n y las conexiones")
        
        return success1 or success2

async def main():
    """Función principal"""
    tester = PDFWebhookTester()
    
    try:
        success = await tester.run_both_tests()
        return success
    except KeyboardInterrupt:
        print("\n⏹️  Pruebas interrumpidas")
        return False
    except Exception as e:
        print(f"\n💥 Error inesperado: {str(e)}")
        return False

if __name__ == "__main__":
    success = asyncio.run(main())
    exit(0 if success else 1)
