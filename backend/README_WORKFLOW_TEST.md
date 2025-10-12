# Test del Workflow de n8n - StudySpark

Este directorio contiene herramientas completas para probar el workflow de n8n antes de conectarlo con el frontend.

## 🎯 Objetivo

Verificar que el flujo completo de n8n funcione correctamente:
1. **Webhook** recibe texto
2. **HTTP Request Resumen** (Hugging Face) genera resumen
3. **Bifurcación**:
   - **Rama 1**: elevenlabs → Edit Fields (imagen) → HTTP Request Veed (video)
   - **Rama 2**: Code JS (párrafos) → hugging face preguntas → Code JS (extraer) → hugging face opciones → Function Parsear Opciones
4. **Respond to Webhook** (resumen + preguntas/respuestas + video)

## 📁 Archivos de Test

### 1. **`test_n8n_workflow_complete.py`** - Test Simulado Completo
- Simula todo el workflow paso a paso
- No requiere API keys reales
- Verifica la estructura del flujo
- **Uso**: `python test_n8n_workflow_complete.py`

### 2. **`test_n8n_real_connection.py`** - Test de Conexión Real
- Conecta con n8n real
- Envía datos al webhook
- Verifica la respuesta completa
- **Uso**: `python test_n8n_real_connection.py`

### 3. **`configure_n8n_url.py`** - Configurador de URL
- Ayuda a configurar la URL de n8n
- Verifica la configuración actual
- **Uso**: `python configure_n8n_url.py [URL]`

### 4. **`test_with_mock_apis.py`** - Test con APIs Simuladas
- Test básico sin API keys
- Verifica la estructura del código
- **Uso**: `python test_with_mock_apis.py`

## 🚀 Cómo Usar

### Paso 1: Test Simulado (Sin API Keys)
```bash
# Ejecutar test simulado
python test_n8n_workflow_complete.py

# O test básico
python test_with_mock_apis.py
```

### Paso 2: Configurar n8n
```bash
# Verificar configuración actual
python configure_n8n_url.py

# Configurar URL de n8n (reemplaza con tu URL real)
python configure_n8n_url.py https://tu-n8n-instancia.com/webhook/studyspark
```

### Paso 3: Test con n8n Real
```bash
# Probar conexión real con n8n
python test_n8n_real_connection.py
```

## 📊 Resultados de los Tests

### Test Simulado Exitoso ✅
```
📈 RESULTADO FINAL: 11/11 pasos exitosos
🎉 ¡WORKFLOW COMPLETO EXITOSO!

✅ WEBHOOK_INPUT: ÉXITO
✅ SUMMARY: ÉXITO
✅ AUDIO: ÉXITO
✅ IMAGE: ÉXITO
✅ VIDEO: ÉXITO
✅ PARAGRAPHS: ÉXITO
✅ QUESTIONS: ÉXITO
✅ EXTRACT_QUESTIONS: ÉXITO
✅ OPTIONS: ÉXITO
✅ PARSE_OPTIONS: ÉXITO
✅ FINAL_RESPONSE: ÉXITO
```

### Test de Conexión Real
- Verifica que n8n esté ejecutándose
- Envía datos reales al webhook
- Recibe respuesta completa del workflow
- Valida que todos los componentes funcionen

## 🔧 Configuración Requerida

### Variables de Entorno (.env)
```env
# n8n Configuration
N8N_WEBHOOK_URL=https://tu-n8n-instancia.com/webhook/studyspark

# APIs para el workflow (opcional para test simulado)
HUGGINGFACE_API_KEY=tu_api_key
ELEVENLABS_API_KEY=tu_api_key
VEED_API_KEY=tu_api_key
```

### n8n Workflow
1. **Webhook Node**: Recibe POST con texto
2. **HTTP Request Resumen**: Hugging Face para resumir
3. **elevenlabs**: Generar audio del resumen
4. **Edit Fields**: Incluir imagen (hombre/mujer)
5. **HTTP Request Veed**: Generar video
6. **Code JS**: Separar párrafos
7. **hugging face preguntas**: Generar preguntas
8. **Code JS**: Extraer preguntas
9. **hugging face opciones**: Generar respuestas
10. **Function Parsear Opciones**: Procesar Q&A
11. **Respond to Webhook**: Enviar respuesta completa

## 📋 Estructura de la Respuesta

El webhook debe devolver:
```json
{
  "success": true,
  "job_id": "uuid",
  "summary": {
    "text": "Resumen generado...",
    "original_length": 948,
    "summary_length": 282
  },
  "video": {
    "video_id": "video_123",
    "video_url": "https://veed.io/videos/video_123",
    "thumbnail_url": "https://veed.io/thumbnails/video_123.jpg"
  },
  "questions_and_answers": [
    {
      "question": "¿Pregunta generada?",
      "options": ["Opción A", "Opción B", "Opción C"],
      "correct_answer": "Opción A"
    }
  ],
  "statistics": {
    "total_questions": 3,
    "video_generated": true,
    "summary_generated": true
  }
}
```

## 🐛 Solución de Problemas

### Error: "N8N_WEBHOOK_URL no configurado"
```bash
python configure_n8n_url.py https://tu-url-real.com/webhook/studyspark
```

### Error: "Connection Error"
- Verifica que n8n esté ejecutándose
- Comprueba que la URL del webhook sea correcta
- Asegúrate de que el workflow esté activo

### Error: "Timeout"
- El workflow puede tardar varios minutos
- Verifica que las API keys estén configuradas en n8n
- Comprueba que Hugging Face, Eleven Labs y Veed.io estén funcionando

### Error: "HTTP 401/403"
- Verifica las API keys en n8n
- Asegúrate de que los servicios externos estén configurados

## 📈 Próximos Pasos

1. **Ejecutar test simulado** para verificar estructura
2. **Configurar n8n** con el workflow completo
3. **Probar conexión real** con n8n
4. **Conectar con frontend** una vez verificado

## 🎉 Estado Actual

✅ **Test Simulado**: Funcionando perfectamente
✅ **Estructura del Workflow**: Implementada
✅ **Test de Conexión**: Listo para usar
⏳ **Conexión Real**: Pendiente de configuración de n8n

El workflow está listo para ser probado con n8n real. Una vez configurado, podrás verificar que todo el flujo funcione correctamente antes de conectarlo con el frontend.
