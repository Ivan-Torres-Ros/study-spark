# 🧪 Pruebas del Webhook de StudySpark

Este directorio contiene archivos para probar el webhook completo de StudySpark que incluye:

1. **PDF → Extracción de texto**
2. **Resumen con Hugging Face**
3. **Audio con Eleven Labs**
4. **Video con Veed.io**

## 📋 Flujo del Webhook

```
PDF → n8n → Hugging Face → Eleven Labs → Veed.io → Video Final
```

### Componentes del flujo:

1. **Webhook n8n**: Recibe el PDF y orquesta el proceso
2. **Extract from File**: Extrae texto del PDF
3. **Hugging Face API**: Genera resumen del texto
4. **Eleven Labs API**: Convierte resumen a audio
5. **Veed.io API**: Crea video con audio + imágenes
6. **Respond to Webhook**: Devuelve el resultado

## 🚀 Instalación y Configuración

### 1. Instalar dependencias

```bash
# Instalar dependencias de prueba
pip install -r requirements_test.txt

# O instalar manualmente
pip install httpx reportlab Pillow PyPDF2 pytest pytest-asyncio
```

### 2. Configurar variables de entorno

Copia `env.example` a `.env` y configura:

```bash
# n8n Configuration
N8N_WEBHOOK_URL=https://tu-n8n-instancia.com/webhook/studyspark
N8N_API_KEY=tu_api_key_aqui

# Backend Configuration
BACKEND_URL=http://localhost:8000
```

### 3. Verificar servicios

Asegúrate de que estén ejecutándose:

```bash
# Backend (en una terminal)
cd backend
python main.py

# n8n (en otra terminal)
# Tu instancia de n8n debe estar funcionando
```

## 🧪 Ejecutar Pruebas

### Prueba completa del webhook

```bash
# Ejecutar prueba completa
python run_webhook_test.py

# Con ayuda
python run_webhook_test.py --help
```

### Prueba manual paso a paso

```bash
# Solo probar el script de prueba
python test_webhook_complete.py
```

## 📁 Archivos de Prueba

### Archivos generados automáticamente:

- `test_document.pdf` - PDF de prueba con contenido educativo
- `test_woman.jpg` - Imagen de mujer para el video
- `test_man.jpg` - Imagen de hombre para el video
- `test_content.txt` - Contenido de texto alternativo

### Archivos de configuración:

- `test_config.py` - Configuración de pruebas
- `requirements_test.txt` - Dependencias adicionales
- `run_webhook_test.py` - Script principal de pruebas

## 🔧 Configuración de n8n

Tu workflow de n8n debe incluir estos nodos:

1. **Webhook** (entrada)
2. **Extract from File** (extrae PDF)
3. **HTTP Request** → Hugging Face (resumen)
4. **HTTP Request** → Eleven Labs (audio)
5. **HTTP Request** → Veed.io (video)
6. **Respond to Webhook** (salida)

### Payload esperado por n8n:

```json
{
  "content": "texto extraído del PDF",
  "content_type": "text",
  "user_id": "test_user",
  "job_id": "unique_job_id",
  "images": {
    "woman": "path/to/woman.jpg",
    "man": "path/to/man.jpg"
  },
  "voice_settings": {
    "voice": "spanish_female",
    "speed": 1.0,
    "pitch": 1.0
  },
  "video_settings": {
    "duration": 30.0,
    "quality": "high",
    "format": "mp4"
  }
}
```

### Respuesta esperada de n8n:

```json
{
  "success": true,
  "job_id": "unique_job_id",
  "summary": {
    "text": "resumen generado",
    "key_points": ["punto1", "punto2"]
  },
  "audio": {
    "url": "https://audio-url.com/file.mp3",
    "duration": 30.5
  },
  "video": {
    "url": "https://video-url.com/file.mp4",
    "thumbnail": "https://thumbnail-url.com/thumb.jpg",
    "duration": 30.5
  }
}
```

## 🐛 Solución de Problemas

### Error: "Backend no disponible"
- Verifica que el backend esté ejecutándose en `http://localhost:8000`
- Ejecuta: `python main.py`

### Error: "n8n webhook no responde"
- Verifica que `N8N_WEBHOOK_URL` esté configurado correctamente
- Asegúrate de que n8n esté funcionando
- Verifica que el workflow esté activo

### Error: "No se pueden crear archivos de prueba"
- Instala las dependencias: `pip install reportlab Pillow`
- Verifica permisos de escritura en el directorio

### Error: "Timeout en n8n"
- n8n puede tardar más de 2 minutos en procesar
- Aumenta el timeout en `test_config.py`

## 📊 Interpretación de Resultados

### ✅ Prueba Exitosa
```
🎉 ¡PRUEBA EXITOSA!
✅ El webhook está funcionando correctamente
✅ PDF procesado y texto extraído
✅ Resumen generado con Hugging Face
✅ Audio generado con Eleven Labs
✅ Video creado con Veed
```

### ❌ Prueba Fallida
Revisa los mensajes de error específicos:

- **Backend no responde**: Problema con el servidor local
- **n8n no responde**: Problema con la configuración de n8n
- **Timeout**: n8n está tardando demasiado (normal en primera ejecución)
- **Error de API**: Problema con Hugging Face, Eleven Labs o Veed

## 🔄 Pruebas Automatizadas

Para integrar en CI/CD:

```bash
# Ejecutar en modo silencioso
python run_webhook_test.py > test_results.log 2>&1

# Verificar resultado
echo $?  # 0 = éxito, 1 = fallo
```

## 📝 Logs y Debugging

Los archivos de prueba generan logs detallados:

- ✅ Operaciones exitosas
- ❌ Errores específicos
- 📊 Estadísticas de procesamiento
- 🔗 URLs y respuestas de APIs

Para debugging avanzado, modifica `test_config.py` para ajustar timeouts y configuraciones.
