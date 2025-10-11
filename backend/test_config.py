"""
Configuración para las pruebas del webhook de StudySpark
"""

import os
from pathlib import Path

class TestConfig:
    """Configuración para las pruebas"""
    
    # URLs y endpoints
    BACKEND_URL = "http://localhost:8000"
    N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", "https://your-n8n-instance.com/webhook/studyspark")
    
    # Archivos de prueba
    TEST_PDF_PATH = "test_document.pdf"
    TEST_CONTENT_PATH = "test_content.txt"
    TEST_IMAGES = {
        "woman": "test_woman.jpg",
        "man": "test_man.jpg"
    }
    
    # Contenido de prueba para el PDF
    TEST_CONTENT = """
    INTRODUCCIÓN A LA INTELIGENCIA ARTIFICIAL
    
    La Inteligencia Artificial (IA) es una rama de la informática que se enfoca en crear
    sistemas capaces de realizar tareas que normalmente requieren inteligencia humana.
    
    HISTORIA DE LA IA:
    La IA tiene sus raíces en la década de 1950, cuando Alan Turing propuso la famosa
    "Prueba de Turing" para determinar si una máquina puede pensar como un humano.
    
    TIPOS DE IA:
    1. IA Débil (ANI - Artificial Narrow Intelligence):
       - Sistemas diseñados para tareas específicas
       - Ejemplos: reconocimiento de voz, recomendaciones de Netflix
       - Es la IA que tenemos actualmente
    
    2. IA Fuerte (AGI - Artificial General Intelligence):
       - Sistemas con inteligencia general comparable a la humana
       - Puede realizar cualquier tarea intelectual que un humano puede hacer
       - Aún no existe
    
    3. Superinteligencia (ASI - Artificial Super Intelligence):
       - IA que supera la inteligencia humana en todos los aspectos
       - Es un concepto teórico para el futuro
    
    APLICACIONES PRINCIPALES:
    - Reconocimiento de patrones y visión por computadora
    - Procesamiento de lenguaje natural (NLP)
    - Sistemas de recomendación
    - Automatización de procesos
    - Vehículos autónomos
    - Asistentes virtuales
    - Diagnóstico médico
    
    TECNOLOGÍAS CLAVE:
    - Machine Learning: algoritmos que aprenden de datos
    - Deep Learning: redes neuronales profundas
    - Natural Language Processing: comprensión del lenguaje humano
    - Computer Vision: interpretación de imágenes y videos
    - Robotics: integración de IA en robots físicos
    
    DESAFÍOS Y CONSIDERACIONES ÉTICAS:
    - Sesgo algorítmico
    - Privacidad de datos
    - Desplazamiento laboral
    - Transparencia y explicabilidad
    - Seguridad y control
    
    FUTURO DE LA IA:
    La IA está transformando múltiples industrias y creando nuevas oportunidades
    de desarrollo tecnológico. Se espera que continúe evolucionando hacia
    sistemas más inteligentes y capaces, pero también más éticos y responsables.
    
    CONCLUSIÓN:
    La Inteligencia Artificial representa una de las tecnologías más
    transformadoras del siglo XXI, con el potencial de revolucionar
    la forma en que vivimos, trabajamos y nos relacionamos con la tecnología.
    """
    
    # Configuración de timeouts
    BACKEND_TIMEOUT = 30.0
    N8N_TIMEOUT = 120.0  # n8n puede tardar más en procesar
    
    # Configuración de n8n
    N8N_HEADERS = {
        "Content-Type": "application/json"
    }
    
    # Agregar API key si está disponible
    if os.getenv("N8N_API_KEY"):
        N8N_HEADERS["Authorization"] = f"Bearer {os.getenv('N8N_API_KEY')}"
    
    @classmethod
    def get_test_payload(cls, content: str, user_id: str = "test_user") -> dict:
        """Genera payload de prueba para n8n"""
        return {
            "content": content,
            "content_type": "text",
            "user_id": user_id,
            "job_id": f"test_job_{hash(content) % 1000000}",
            "images": {
                "woman": cls.TEST_IMAGES["woman"],
                "man": cls.TEST_IMAGES["man"]
            },
            "voice_settings": {
                "voice": "spanish_female",  # Voz en español femenina
                "speed": 1.0,
                "pitch": 1.0
            },
            "video_settings": {
                "duration": 30.0,
                "quality": "high",
                "format": "mp4"
            }
        }
    
    @classmethod
    def validate_config(cls) -> bool:
        """Valida que la configuración esté correcta"""
        issues = []
        
        if not cls.N8N_WEBHOOK_URL or "your-n8n-instance.com" in cls.N8N_WEBHOOK_URL:
            issues.append("N8N_WEBHOOK_URL no configurado correctamente")
        
        if not os.path.exists("requirements.txt"):
            issues.append("Archivo requirements.txt no encontrado")
        
        if issues:
            print("❌ Problemas de configuración encontrados:")
            for issue in issues:
                print(f"  - {issue}")
            return False
        
        print("✅ Configuración válida")
        return True
