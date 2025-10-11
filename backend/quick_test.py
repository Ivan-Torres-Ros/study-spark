#!/usr/bin/env python3
"""
Script de prueba rápida del webhook de StudySpark
Versión simplificada para pruebas rápidas
"""

import asyncio
import httpx
import json
import os
from pathlib import Path

async def quick_test():
    """Prueba rápida del webhook"""
    print("🚀 PRUEBA RÁPIDA DEL WEBHOOK")
    print("=" * 40)
    
    # Configuración
    backend_url = "http://localhost:8000"
    n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL", "https://your-n8n-instance.com/webhook/studyspark")
    
    # Contenido de prueba
    test_content = """
    INTRODUCCIÓN A LA INTELIGENCIA ARTIFICIAL
    
    La IA es una rama de la informática que crea sistemas capaces de realizar
    tareas que normalmente requieren inteligencia humana.
    
    TIPOS DE IA:
    1. IA Débil: Sistemas para tareas específicas
    2. IA Fuerte: Inteligencia general comparable a la humana
    
    APLICACIONES:
    - Reconocimiento de patrones
    - Procesamiento de lenguaje natural
    - Visión por computadora
    - Sistemas de recomendación
    """
    
    try:
        # 1. Verificar backend
        print("1️⃣ Verificando backend...")
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{backend_url}/health", timeout=10.0)
            if response.status_code == 200:
                print("✅ Backend funcionando")
            else:
                print(f"❌ Backend error: {response.status_code}")
                return False
        
        # 2. Probar webhook de n8n
        print("\n2️⃣ Probando webhook de n8n...")
        
        payload = {
            "content": test_content,
            "content_type": "text",
            "user_id": "quick_test",
            "job_id": f"quick_test_{hash(test_content) % 10000}",
            "images": {
                "woman": "test_woman.jpg",
                "man": "test_man.jpg"
            }
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                n8n_webhook_url,
                json=payload,
                timeout=60.0
            )
            
            if response.status_code == 200:
                result = response.json()
                print("✅ Webhook de n8n respondió correctamente")
                print(f"📋 Resultado: {json.dumps(result, indent=2, ensure_ascii=False)}")
                return True
            else:
                print(f"❌ Error en webhook: {response.status_code}")
                print(f"Respuesta: {response.text}")
                return False
                
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def print_help():
    """Muestra ayuda"""
    print("""
🧪 PRUEBA RÁPIDA DEL WEBHOOK

Uso:
    python quick_test.py

Requisitos:
1. Backend ejecutándose: python main.py
2. n8n configurado con N8N_WEBHOOK_URL
3. Variables de entorno configuradas

Configuración rápida:
    export N8N_WEBHOOK_URL=https://tu-n8n.com/webhook/studyspark
    python quick_test.py
    """)

if __name__ == "__main__":
    if len(os.sys.argv) > 1 and os.sys.argv[1] in ["-h", "--help", "help"]:
        print_help()
    else:
        success = asyncio.run(quick_test())
        if success:
            print("\n🎉 ¡PRUEBA EXITOSA!")
        else:
            print("\n❌ PRUEBA FALLIDA")
            print("Revisa la configuración y servicios")
