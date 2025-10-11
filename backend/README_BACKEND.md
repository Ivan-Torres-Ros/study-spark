# 🎥 StudyBuddy Video - Backend API

Backend completo para el procesamiento de contenido educativo y generación de videos interactivos.

## 🚀 Características

- **Procesamiento de PDFs**: Extracción de texto y análisis con IA
- **Integración con n8n**: Workflows de orquestación
- **Integración con SLNG.ai**: Conversión de texto a audio y resumización
- **Integración con Veed.io**: Generación de videos interactivos
- **API REST**: Endpoints para frontend y integraciones
- **Procesamiento asíncrono**: Jobs en segundo plano

## 🏗️ Arquitectura

```
Frontend → Backend → n8n → SLNG.ai → Veed.io → Backend → Frontend
```

### Componentes

- **`main_complete.py`**: Servidor FastAPI principal
- **`src/services/`**: Servicios de integración con APIs externas
- **`src/models/`**: Modelos de datos y validación
- **`src/api/`**: Funciones de integración (futuro)

## 📦 Instalación

### 1. Instalar dependencias
```bash
cd backend
pip install -r requirements.txt
```

### 2. Configurar variables de entorno
```bash
cp env.example .env
```

Editar `.env` con tus API keys:
```env
# OpenAI (requerido)
OPENAI_API_KEY=tu_openai_api_key

# n8n (requerido)
N8N_BASE_URL=https://tu-instancia-n8n.com
N8N_WEBHOOK_URL=https://tu-instancia-n8n.com/webhook/studyspark
N8N_API_KEY=tu_n8n_api_key

# SLNG.ai (requerido)
SLNG_API_KEY=tu_slng_api_key
SLNG_BASE_URL=https://api.slng.ai

# Veed.io (opcional - modo mock disponible)
VEED_API_KEY=tu_veed_api_key
VEED_BASE_URL=https://api.veed.io
```

### 3. Ejecutar servidor
```bash
python main_complete.py
```

El servidor estará disponible en `http://localhost:8000`

## 🔧 Endpoints

### Procesamiento Completo (Nuevo)

#### `POST /process-complete`
Inicia el procesamiento completo: PDF/Texto → Audio → Video

**Request:**
```json
{
  "content": "Texto a procesar",
  "content_type": "text",
  "user_id": "usuario123"
}
```

**Response:**
```json
{
  "job_id": "uuid-del-job",
  "message": "Procesamiento iniciado",
  "estimated_time": "3-5 minutos"
}
```

#### `POST /process-complete-file`
Procesa un archivo PDF y genera video completo

**Request:** `multipart/form-data`
- `file`: Archivo PDF
- `user_id`: ID del usuario (opcional)

#### `GET /status/{job_id}`
Obtiene el estado y resultado de un job

**Response:**
```json
{
  "job_id": "uuid-del-job",
  "status": "completed",
  "summary": {
    "text": "Resumen del contenido",
    "key_points": ["Punto 1", "Punto 2"]
  },
  "audio": {
    "url": "https://audio-url.com",
    "duration": 120.5
  },
  "video": {
    "id": "video_id",
    "url": "https://video-url.com",
    "thumbnail": "https://thumbnail-url.com",
    "duration": 120.5,
    "status": "completed"
  }
}
```

### Endpoints Existentes (Compatibilidad)

#### `POST /process`
Procesa PDF y genera resumen + quiz (endpoint original)

#### `GET /health`
Estado del servidor

## 🧪 Pruebas

### Ejecutar pruebas de integración
```bash
python test_integration.py
```

Este script verifica:
- ✅ Conexión con n8n
- ✅ Conexión con SLNG.ai  
- ✅ Conexión con Veed.io (modo mock si no hay API key)
- ✅ Flujo completo de procesamiento

### Probar endpoints
```bash
# Ver documentación interactiva
curl http://localhost:8000/docs

# Probar health check
curl http://localhost:8000/health
```

## 🔧 Configuración de n8n

### 1. Crear workflow en n8n

1. Accede a tu instancia de n8n
2. Crea un nuevo workflow
3. Añade un nodo **Webhook** como trigger
4. Configura la URL del webhook: `https://tu-instancia-n8n.com/webhook/studyspark`

### 2. Configurar nodos del workflow

```
Webhook → SLNG.ai → Veed.io → Response
```

**Nodo Webhook:**
- Method: POST
- Path: `/webhook/studyspark`
- Response: JSON

**Nodo SLNG.ai:**
- Configurar con tu API key
- Input: `{{ $json.content }}`
- Output: Audio URL + Summary

**Nodo Veed.io:**
- Configurar con tu API key  
- Input: Audio URL + Text content
- Output: Video URL

### 3. Activar workflow
- Guardar y activar el workflow
- Copiar la URL del webhook a `N8N_WEBHOOK_URL`

## 📊 Estados de Procesamiento

- **`pending`**: Job creado, esperando procesamiento
- **`processing`**: En proceso (n8n → SLNG → Veed)
- **`completed`**: Procesamiento exitoso
- **`failed`**: Error en el procesamiento

## 🚨 Manejo de Errores

### Errores comunes

1. **API Key faltante**
   ```
   ValueError: Missing required environment variables
   ```
   → Verificar archivo `.env`

2. **Error de conexión con n8n**
   ```
   Error de conexión con n8n: Connection timeout
   ```
   → Verificar `N8N_BASE_URL` y `N8N_WEBHOOK_URL`

3. **Error de SLNG.ai**
   ```
   SLNG API error: 401 - Unauthorized
   ```
   → Verificar `SLNG_API_KEY`

### Logs y debugging

```bash
# Ejecutar con logs detallados
python main_complete.py --log-level debug

# Verificar estado de jobs
curl http://localhost:8000/status/{job_id}
```

## 🔄 Flujo de Datos

1. **Frontend** envía PDF/texto
2. **Backend** crea job y envía a **n8n**
3. **n8n** procesa con **SLNG.ai** (texto → audio + resumen)
4. **n8n** envía a **Veed.io** (audio → video)
5. **Veed.io** devuelve video a **n8n**
6. **n8n** devuelve resultado a **Backend**
7. **Backend** actualiza job y notifica a **Frontend**

## 📈 Próximas Mejoras

- [ ] Base de datos para persistir jobs
- [ ] WebSocket para notificaciones en tiempo real
- [ ] Cache de resultados
- [ ] Métricas y analytics
- [ ] Rate limiting
- [ ] Autenticación de usuarios

## 🤝 Integración con Frontend

El frontend puede usar estos endpoints:

```javascript
// Iniciar procesamiento
const response = await fetch('/process-complete', {
  method: 'POST',
  body: JSON.stringify({
    content: textContent,
    content_type: 'text'
  })
});

const { job_id } = await response.json();

// Verificar estado
const status = await fetch(`/status/${job_id}`);
const result = await status.json();

if (result.status === 'completed') {
  // Mostrar video
  console.log('Video URL:', result.video.url);
}
```

---

**StudyBuddy Video Backend** - Transformando estudio con IA y video 🎥✨
