#!/usr/bin/env python3
"""
Script de configuración y prueba rápida
Configura el .env y ejecuta las pruebas
"""

import os
import sys
import subprocess
from pathlib import Path

def create_env_file():
    """Crea el archivo .env con la configuración"""
    env_content = """# Configuración para StudySpark
# Copia este archivo a .env y configura tus valores

# n8n Configuration - CAMBIA ESTA URL
N8N_WEBHOOK_URL=https://tu-n8n-instancia.com/webhook/studyspark
N8N_API_KEY=your_n8n_api_key_here

# APIs utilizadas en tu workflow de n8n:
HUGGINGFACE_API_KEY=your_huggingface_api_key_here
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
VEED_API_KEY=your_veed_api_key_here

# Backend Configuration
OPENAI_API_KEY=your_openai_api_key_here
"""
    
    env_file = Path(".env")
    if not env_file.exists():
        with open(env_file, "w", encoding="utf-8") as f:
            f.write(env_content)
        print("✅ Archivo .env creado")
        print("📝 Edita el archivo .env con tus valores reales")
    else:
        print("✅ Archivo .env ya existe")
    
    return env_file.exists()

def install_dependencies():
    """Instala las dependencias necesarias"""
    print("📦 Instalando dependencias...")
    
    try:
        # Instalar dependencias básicas
        subprocess.run([sys.executable, "-m", "pip", "install", "httpx", "PyPDF2"], check=True)
        print("✅ Dependencias instaladas")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error instalando dependencias: {e}")
        return False

def run_test():
    """Ejecuta la prueba"""
    print("\n🧪 Ejecutando prueba...")
    
    try:
        # Ejecutar la prueba específica
        result = subprocess.run([sys.executable, "test_with_your_apis.py"], 
                              capture_output=True, text=True, timeout=300)
        
        print("📋 RESULTADO DE LA PRUEBA:")
        print("=" * 50)
        print(result.stdout)
        if result.stderr:
            print("ERRORES:")
            print(result.stderr)
        print("=" * 50)
        
        return result.returncode == 0
        
    except subprocess.TimeoutExpired:
        print("⏰ La prueba tardó demasiado (timeout)")
        return False
    except Exception as e:
        print(f"❌ Error ejecutando prueba: {str(e)}")
        return False

def main():
    """Función principal"""
    print("🚀 CONFIGURACIÓN Y PRUEBA DE STUDYSPARK")
    print("=" * 50)
    
    # Verificar que estamos en el directorio correcto
    if not Path("requirements.txt").exists():
        print("❌ Error: Ejecuta desde el directorio backend/")
        print("cd backend && python setup_and_test.py")
        return False
    
    # 1. Crear archivo .env
    print("\n1️⃣ Configurando archivo .env...")
    if not create_env_file():
        print("❌ No se pudo crear el archivo .env")
        return False
    
    # 2. Instalar dependencias
    print("\n2️⃣ Instalando dependencias...")
    if not install_dependencies():
        print("❌ No se pudieron instalar las dependencias")
        return False
    
    # 3. Mostrar instrucciones
    print("\n3️⃣ INSTRUCCIONES:")
    print("=" * 50)
    print("1. Edita el archivo .env con tus valores reales:")
    print("   - N8N_WEBHOOK_URL: URL de tu webhook de n8n")
    print("   - API Keys: Tus claves de Hugging Face, Eleven Labs, Veed")
    print()
    print("2. Asegúrate de que tu backend esté ejecutándose:")
    print("   python main.py")
    print()
    print("3. Ejecuta la prueba:")
    print("   python test_with_your_apis.py")
    print("=" * 50)
    
    # 4. Preguntar si ejecutar la prueba
    try:
        response = input("\n¿Quieres ejecutar la prueba ahora? (y/n): ").lower().strip()
        if response in ['y', 'yes', 'sí', 'si']:
            print("\n4️⃣ Ejecutando prueba...")
            success = run_test()
            
            if success:
                print("\n🎉 ¡PRUEBA EXITOSA!")
                print("Tu webhook está funcionando correctamente")
            else:
                print("\n❌ PRUEBA FALLIDA")
                print("Revisa la configuración y los errores anteriores")
        else:
            print("\n✅ Configuración completada")
            print("Ejecuta 'python test_with_your_apis.py' cuando estés listo")
    except KeyboardInterrupt:
        print("\n⏹️  Configuración interrumpida")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
