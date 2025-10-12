#!/usr/bin/env python3
"""
Script para ejecutar el test del flujo completo de n8n
Uso: python run_n8n_test.py
"""

import os
import sys
import subprocess
import asyncio
from pathlib import Path

def check_dependencies():
    """
    Verifica que las dependencias estén instaladas
    """
    print("🔍 Verificando dependencias...")
    
    required_packages = [
        "httpx",
        "python-dotenv",
        "pydantic"
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace("-", "_"))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Dependencias faltantes: {', '.join(missing_packages)}")
        print("Instalando dependencias...")
        
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", *missing_packages
            ])
            print("✅ Dependencias instaladas correctamente")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error instalando dependencias: {e}")
            return False
    
    return True

def check_environment():
    """
    Verifica que las variables de entorno estén configuradas
    """
    print("🔍 Verificando configuración...")
    
    required_vars = [
        "HUGGINGFACE_API_KEY",
        "ELEVENLABS_API_KEY",
        "VEED_API_KEY",
        "N8N_WEBHOOK_URL"
    ]
    
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print("❌ Variables de entorno faltantes:")
        for var in missing_vars:
            print(f"  - {var}")
        print("\n💡 Soluciones:")
        print("1. Copia test_config_example.env como .env")
        print("2. Configura tus API keys en el archivo .env")
        print("3. O configura las variables de entorno en tu sistema")
        return False
    
    print("✅ Configuración verificada")
    return True

def main():
    """
    Función principal
    """
    print("🧪 Test del flujo completo de StudySpark")
    print("=" * 50)
    
    # Verificar dependencias
    if not check_dependencies():
        print("❌ No se pueden instalar las dependencias necesarias")
        return 1
    
    # Verificar configuración
    if not check_environment():
        print("❌ Configuración incompleta")
        return 1
    
    # Ejecutar el test
    print("\n🚀 Ejecutando test del flujo completo...")
    print("-" * 50)
    
    try:
        # Importar y ejecutar el test
        from test_n8n_complete_flow import main as run_test
        asyncio.run(run_test())
        print("\n✅ Test completado")
        return 0
        
    except Exception as e:
        print(f"\n❌ Error ejecutando el test: {e}")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
