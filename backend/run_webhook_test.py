#!/usr/bin/env python3
"""
Script principal para ejecutar las pruebas del webhook de StudySpark
"""

import asyncio
import sys
import os
from pathlib import Path

# Agregar el directorio actual al path para imports
sys.path.append(str(Path(__file__).parent))

from test_webhook_complete import WebhookTester
from test_config import TestConfig

async def main():
    """Función principal para ejecutar las pruebas"""
    print("🧪 PRUEBA DEL WEBHOOK COMPLETO DE STUDYSPARK")
    print("=" * 60)
    print("Flujo completo: PDF → Extracción → Resumen (Hugging Face) → Audio (Eleven Labs) → Video (Veed)")
    print("=" * 60)
    
    # Validar configuración
    print("\n🔧 Validando configuración...")
    if not TestConfig.validate_config():
        print("\n❌ Configuración inválida. Por favor:")
        print("1. Configura N8N_WEBHOOK_URL en tu archivo .env")
        print("2. Asegúrate de que el backend esté ejecutándose")
        print("3. Verifica que n8n esté funcionando")
        return False
    
    # Crear tester
    tester = WebhookTester()
    
    try:
        print("\n🚀 Iniciando pruebas...")
        
        # Ejecutar prueba completa
        success = await tester.test_complete_flow()
        
        if success:
            print("\n🎉 ¡PRUEBA EXITOSA!")
            print("✅ El webhook está funcionando correctamente")
            print("✅ PDF procesado y texto extraído")
            print("✅ Resumen generado con Hugging Face")
            print("✅ Audio generado con Eleven Labs")
            print("✅ Video creado con Veed")
            return True
        else:
            print("\n❌ PRUEBA FALLIDA")
            print("Revisa los errores anteriores para diagnosticar el problema")
            return False
    
    except KeyboardInterrupt:
        print("\n⏹️  Prueba interrumpida por el usuario")
        return False
    except Exception as e:
        print(f"\n💥 Error inesperado: {str(e)}")
        return False
    finally:
        # Limpiar archivos de prueba
        print("\n🧹 Limpiando archivos de prueba...")
        tester.cleanup()

def print_usage():
    """Muestra información de uso"""
    print("""
🧪 PRUEBA DEL WEBHOOK DE STUDYSPARK

Uso:
    python run_webhook_test.py

Requisitos previos:
1. Backend ejecutándose en http://localhost:8000
2. n8n configurado y funcionando
3. Variables de entorno configuradas:
   - N8N_WEBHOOK_URL
   - N8N_API_KEY (opcional)

Instalación de dependencias:
    pip install -r requirements_test.txt

Configuración:
1. Copia env.example a .env
2. Configura N8N_WEBHOOK_URL con tu URL de n8n
3. Opcionalmente configura N8N_API_KEY

Ejemplo de .env:
    N8N_WEBHOOK_URL=https://tu-n8n-instancia.com/webhook/studyspark
    N8N_API_KEY=tu_api_key_aqui
    """)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ["-h", "--help", "help"]:
        print_usage()
        sys.exit(0)
    
    # Verificar que estamos en el directorio correcto
    if not os.path.exists("requirements.txt"):
        print("❌ Error: Ejecuta este script desde el directorio backend/")
        print("cd backend && python run_webhook_test.py")
        sys.exit(1)
    
    # Ejecutar pruebas
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
