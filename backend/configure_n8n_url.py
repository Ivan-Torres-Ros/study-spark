#!/usr/bin/env python3
"""
Script para configurar la URL de n8n
Ayuda a configurar N8N_WEBHOOK_URL en el archivo .env
"""

import os
import sys
from pathlib import Path

def check_env_file():
    """
    Verifica si existe el archivo .env
    """
    env_file = Path(".env")
    if env_file.exists():
        print("✅ Archivo .env encontrado")
        return True
    else:
        print("❌ Archivo .env no encontrado")
        return False

def read_current_config():
    """
    Lee la configuración actual del archivo .env
    """
    env_file = Path(".env")
    if not env_file.exists():
        return None
    
    config = {}
    try:
        with open(env_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    config[key] = value
        return config
    except Exception as e:
        print(f"❌ Error leyendo .env: {e}")
        return None

def update_n8n_url(new_url):
    """
    Actualiza la URL de n8n en el archivo .env
    """
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ Archivo .env no existe")
        return False
    
    try:
        # Leer el archivo actual
        with open(env_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Actualizar o agregar N8N_WEBHOOK_URL
        updated = False
        for i, line in enumerate(lines):
            if line.startswith('N8N_WEBHOOK_URL='):
                lines[i] = f'N8N_WEBHOOK_URL={new_url}\n'
                updated = True
                break
        
        if not updated:
            lines.append(f'N8N_WEBHOOK_URL={new_url}\n')
        
        # Escribir el archivo actualizado
        with open(env_file, 'w', encoding='utf-8') as f:
            f.writelines(lines)
        
        print(f"✅ URL de n8n actualizada: {new_url}")
        return True
        
    except Exception as e:
        print(f"❌ Error actualizando .env: {e}")
        return False

def main():
    """
    Función principal para configurar n8n
    """
    print("🔧 Configurador de URL de n8n")
    print("=" * 40)
    
    # Verificar archivo .env
    if not check_env_file():
        print("\n💡 Soluciones:")
        print("1. Ejecuta: copy test_config_example.env .env")
        print("2. O crea un archivo .env manualmente")
        return
    
    # Leer configuración actual
    config = read_current_config()
    if config is None:
        print("❌ No se pudo leer la configuración")
        return
    
    current_url = config.get('N8N_WEBHOOK_URL', 'No configurado')
    print(f"\n📋 Configuración actual:")
    print(f"   N8N_WEBHOOK_URL: {current_url}")
    
    # Verificar si necesita configuración
    if (current_url == 'No configurado' or 
        'your-n8n-instance.com' in current_url or 
        'tu-n8n-instancia.com' in current_url):
        
        print("\n⚠️  La URL de n8n no está configurada correctamente")
        print("\n🔧 Para configurar n8n:")
        print("1. Asegúrate de que n8n esté ejecutándose")
        print("2. Crea un workflow en n8n con un nodo Webhook")
        print("3. Copia la URL del webhook")
        print("4. Ejecuta este script con la URL")
        
        print("\n📝 Ejemplo de uso:")
        print("python configure_n8n_url.py https://tu-n8n.com/webhook/studyspark")
        
        # Si se proporciona URL como argumento
        if len(sys.argv) > 1:
            new_url = sys.argv[1]
            print(f"\n🔄 Configurando URL: {new_url}")
            if update_n8n_url(new_url):
                print("✅ Configuración completada")
                print("\n🧪 Ahora puedes ejecutar:")
                print("python test_n8n_real_connection.py")
            else:
                print("❌ Error en la configuración")
        else:
            print("\n💡 Para configurar automáticamente, ejecuta:")
            print("python configure_n8n_url.py https://tu-url-de-n8n.com/webhook/studyspark")
    else:
        print("\n✅ URL de n8n ya configurada")
        print(f"   URL: {current_url}")
        print("\n🧪 Para probar la conexión, ejecuta:")
        print("python test_n8n_real_connection.py")

if __name__ == "__main__":
    main()
