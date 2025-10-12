# Test del Flujo Completo de n8n - StudySpark

Este directorio contiene las herramientas para probar el flujo completo de StudySpark que incluye:

1. **Resumen de texto** con Hugging Face
2. **Generación de audio** con Eleven Labs
3. **Creación de video** con Veed.io usando imagen del GitHub

## Archivos

- `test_n8n_complete_flow.py` - Script principal de pruebas
- `run_n8n_test.py` - Script de ejecución con verificaciones
- `test_config_example.env` - Configuración de ejemplo
- `README_N8N_TEST.md` - Esta documentación

## Configuración

### 1. Instalar dependencias

```bash
pip install httpx python-dotenv pydantic
```

### 2. Configurar variables de entorno

Copia el archivo de configuración de ejemplo:

```bash
cp test_config_example.env .env
```

Edita el archivo `.env` con tus API keys:

```env
# Hugging Face
HUGGINGFACE_API_KEY=tu_api_key_aqui

# Eleven Labs  
ELEVENLABS_API_KEY=tu_api_key_aqui
ELEVENLABS_VOICE_ID=21m00Tcm4TlvDq8ikWAM

# Veed.io
VEED_API_KEY=tu_api_key_aqui

# n8n Webhook
N8N_WEBHOOK_URL=https://tu-n8n-instancia.com/webhook/studyspark
```

### 3. Obtener API Keys

#### Hugging Face
1. Ve a https://huggingface.co/settings/tokens
2. Crea un nuevo token
3. Copia el token a `HUGGINGFACE_API_KEY`

#### Eleven Labs
1. Ve a https://elevenlabs.io/app/settings
2. Copia tu API key
3. Opcionalmente, cambia el `ELEVENLABS_VOICE_ID` por otro voice ID

#### Veed.io
1. Ve a https://www.veed.io/api
2. Obtén tu API key
3. Copia a `VEED_API_KEY`

#### n8n Webhook
1. Configura tu workflow en n8n
2. Copia la URL del webhook a `N8N_WEBHOOK_URL`

## Uso

### Ejecución simple

```bash
python run_n8n_test.py
```

### Ejecución directa

```bash
python test_n8n_complete_flow.py
```

## Flujo de Prueba

El test ejecuta los siguientes pasos:

1. **Resumen con Hugging Face**
   - Envía el texto de prueba a la API de Hugging Face
   - Usa el modelo `facebook/bart-large-cnn`
   - Genera un resumen del texto

2. **Audio con Eleven Labs**
   - Convierte el resumen a audio
   - Usa el voice ID configurado
   - Guarda el archivo de audio temporalmente

3. **Video con Veed.io**
   - Crea un video usando el audio generado
   - Usa una imagen del GitHub (hombre/mujer)
   - Genera un video MP4

4. **Flujo completo con n8n**
   - Envía el texto original al webhook de n8n
   - n8n ejecuta todo el flujo automáticamente
   - Verifica que el resultado sea correcto

## Resultados

El test genera:

- **Logs en consola** con el progreso de cada paso
- **Archivo JSON** con los resultados detallados
- **Archivos temporales** (audio) que se limpian automáticamente

### Ejemplo de salida

```
🚀 Iniciando pruebas del flujo completo de StudySpark
============================================================

📝 PASO 1: Resumen con Hugging Face
----------------------------------------
🔄 Probando resumen con Hugging Face...
✅ Resumen generado: La inteligencia artificial está revolucionando...

🎵 PASO 2: Generación de audio con Eleven Labs
----------------------------------------
🔄 Probando generación de audio con Eleven Labs...
✅ Audio generado: test_audio_abc123.mp3

🎬 PASO 3: Creación de video con Veed.io
----------------------------------------
🔄 Probando creación de video con Veed.io...
✅ Video creado: video_12345

📊 RESUMEN DE RESULTADOS
============================================================
HUGGINGFACE: ✅ ÉXITO
ELEVENLABS: ✅ ÉXITO
VEED: ✅ ÉXITO
N8N_FLOW: ✅ ÉXITO
```

## Solución de Problemas

### Error: "Variables de entorno faltantes"
- Verifica que el archivo `.env` existe
- Asegúrate de que todas las API keys estén configuradas

### Error: "HTTP 401" en Hugging Face
- Verifica que tu API key de Hugging Face sea válida
- Asegúrate de que tienes acceso al modelo

### Error: "HTTP 401" en Eleven Labs
- Verifica tu API key de Eleven Labs
- Asegúrate de que tienes créditos disponibles

### Error: "HTTP 401" en Veed.io
- Verifica tu API key de Veed.io
- Asegúrate de que tienes acceso a la API

### Error: "Connection timeout"
- Verifica tu conexión a internet
- Aumenta el timeout en la configuración si es necesario

## Personalización

### Cambiar el texto de prueba

Edita la variable `test_text` en `test_n8n_complete_flow.py`:

```python
self.test_text = """
Tu texto personalizado aquí...
"""
```

### Cambiar las imágenes

Edita las URLs en la clase `N8NFlowTester`:

```python
self.images = {
    "man": "https://tu-repo.com/imagen-hombre.png",
    "woman": "https://tu-repo.com/imagen-mujer.png"
}
```

### Cambiar el voice de Eleven Labs

Modifica `ELEVENLABS_VOICE_ID` en tu archivo `.env`:

```env
ELEVENLABS_VOICE_ID=otro_voice_id_aqui
```

## Notas Importantes

- Las pruebas pueden tardar varios minutos en completarse
- Se generan archivos temporales que se limpian automáticamente
- Los resultados se guardan en un archivo JSON con timestamp
- Asegúrate de tener suficiente espacio en disco para los archivos temporales
