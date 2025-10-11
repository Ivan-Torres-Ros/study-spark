#!/usr/bin/env python3
"""
Script para instalar dependencias de prueba automáticamente
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description):
    """Ejecuta un comando y maneja errores"""
    print(f"📦 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completado")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error en {description}: {e}")
        print(f"Salida: {e.stdout}")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Verifica la versión de Python"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Se requiere Python 3.8 o superior")
        print(f"Versión actual: {version.major}.{version.minor}.{version.micro}")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detectado")
    return True

def install_requirements():
    """Instala dependencias desde requirements_test.txt"""
    if not os.path.exists("requirements_test.txt"):
        print("❌ Archivo requirements_test.txt no encontrado")
        return False
    
    return run_command(
        f"{sys.executable} -m pip install -r requirements_test.txt",
        "Instalando dependencias de prueba"
    )

def install_individual_packages():
    """Instala paquetes individuales si requirements_test.txt falla"""
    packages = [
        "httpx>=0.24.0",
        "reportlab>=4.0.0", 
        "Pillow>=10.0.0",
        "PyPDF2>=3.0.0",
        "pytest>=7.0.0",
        "pytest-asyncio>=0.21.0"
    ]
    
    print("📦 Instalando paquetes individuales...")
    
    for package in packages:
        if not run_command(f"{sys.executable} -m pip install {package}", f"Instalando {package}"):
            print(f"⚠️  No se pudo instalar {package}, continuando...")
    
    return True

def verify_installation():
    """Verifica que las dependencias estén instaladas"""
    print("\n🔍 Verificando instalación...")
    
    required_modules = [
        "httpx",
        "reportlab", 
        "PIL",  # Pillow
        "PyPDF2",
        "pytest"
    ]
    
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module} disponible")
        except ImportError:
            print(f"❌ {module} no disponible")
            missing_modules.append(module)
    
    if missing_modules:
        print(f"\n⚠️  Módulos faltantes: {', '.join(missing_modules)}")
        print("Intenta instalar manualmente:")
        for module in missing_modules:
            if module == "PIL":
                print(f"  pip install Pillow")
            else:
                print(f"  pip install {module}")
        return False
    
    print("\n✅ Todas las dependencias están instaladas correctamente")
    return True

def main():
    """Función principal"""
    print("🚀 INSTALADOR DE DEPENDENCIAS DE PRUEBA")
    print("=" * 50)
    
    # Verificar Python
    if not check_python_version():
        sys.exit(1)
    
    # Verificar que estamos en el directorio correcto
    if not os.path.exists("requirements.txt"):
        print("❌ Error: Ejecuta este script desde el directorio backend/")
        print("cd backend && python install_test_deps.py")
        sys.exit(1)
    
    # Intentar instalar desde requirements_test.txt
    if os.path.exists("requirements_test.txt"):
        if install_requirements():
            print("✅ Dependencias instaladas desde requirements_test.txt")
        else:
            print("⚠️  Falló la instalación desde requirements_test.txt, intentando individual...")
            install_individual_packages()
    else:
        print("⚠️  requirements_test.txt no encontrado, instalando paquetes individuales...")
        install_individual_packages()
    
    # Verificar instalación
    if verify_installation():
        print("\n🎉 ¡INSTALACIÓN COMPLETADA!")
        print("Ahora puedes ejecutar las pruebas:")
        print("  python run_webhook_test.py")
    else:
        print("\n❌ INSTALACIÓN INCOMPLETA")
        print("Algunas dependencias no se pudieron instalar")
        print("Intenta instalar manualmente los paquetes faltantes")
        sys.exit(1)

if __name__ == "__main__":
    main()
