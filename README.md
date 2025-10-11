# 🧠 StudySpark - Asistente de Estudio Inteligente

StudySpark es una aplicación web que utiliza inteligencia artificial para transformar tus notas de estudio en resúmenes estructurados y cuestionarios interactivos.

## ✨ Características

- 📄 **Procesamiento de PDFs**: Sube tus notas en formato PDF
- 🤖 **IA Inteligente**: Análisis automático del contenido con OpenAI
- 📝 **Resúmenes por Tema**: Organización automática del contenido
- 🧩 **Cuestionarios Interactivos**: Preguntas de opción múltiple personalizadas
- 🎨 **Interfaz Moderna**: Diseño responsive y fácil de usar
- 🇪🇸 **Completamente en Español**: Optimizado para estudiantes hispanohablantes

## 🚀 Tecnologías

### Frontend
- React 18
- React Router
- Axios para peticiones HTTP
- CSS moderno con gradientes y animaciones

### Backend
- FastAPI (Python)
- PyPDF2 para procesamiento de PDFs
- OpenAI GPT-3.5-turbo para IA
- CORS habilitado para desarrollo

## 📦 Instalación y Configuración

### Prerrequisitos
- Node.js 16+ y npm
- Python 3.8+
- Cuenta de OpenAI con API key

### 1. Clonar el repositorio
```bash
git clone <repository-url>
cd study-spark
```

### 2. Configurar el Backend

```bash
cd backend
pip install -r requirements.txt
```

Crear archivo `.env`:
```bash
cp env.example .env
```

Editar `.env` y agregar tu API key de OpenAI:
```
OPENAI_API_KEY=tu_api_key_aqui
```

Ejecutar el servidor:
```bash
python main.py
```

El backend estará disponible en `http://localhost:8000`

### 3. Configurar el Frontend

```bash
cd frontend
npm install
npm start
```

El frontend estará disponible en `http://localhost:3000`

## 🎯 Uso

1. **Subir PDF**: Arrastra o selecciona un archivo PDF con tus notas
2. **Procesamiento**: La IA analiza el contenido y genera resúmenes
3. **Revisar Resumen**: Explora los temas organizados con puntos clave
4. **Tomar Cuestionario**: Pon a prueba tu conocimiento con preguntas interactivas
5. **Ver Resultados**: Revisa tus respuestas y aprende de las explicaciones

## 🔧 API Endpoints

### `POST /process`
Procesa un archivo PDF y devuelve resumen y cuestionario.

**Request:**
- `file`: Archivo PDF (multipart/form-data)

**Response:**
```json
{
  "summary": {
    "topics": [
      {
        "title": "Título del tema",
        "summary": "Resumen del tema",
        "keyPoints": ["Punto 1", "Punto 2"]
      }
    ]
  },
  "quiz": {
    "questions": [
      {
        "question": "¿Pregunta?",
        "options": ["A", "B", "C", "D"],
        "correctAnswer": 0,
        "explanation": "Explicación"
      }
    ]
  }
}
```

### `GET /health`
Verifica el estado del servidor.

## 🛠️ Desarrollo

### Estructura del Proyecto
```
study-spark/
├── frontend/
│   ├── src/
│   │   ├── components/     # Componentes React
│   │   ├── pages/         # Páginas
│   │   └── styles.css     # Estilos globales
│   └── package.json
├── backend/
│   ├── main.py           # Servidor FastAPI
│   ├── requirements.txt  # Dependencias Python
│   └── env.example      # Variables de entorno
└── README.md
```

### Características Técnicas

- **Frontend**: Componentes modulares con React hooks
- **Backend**: API REST con FastAPI y validación Pydantic
- **IA**: Integración con OpenAI GPT-3.5-turbo
- **PDF**: Procesamiento con PyPDF2
- **CORS**: Configurado para desarrollo local

## 🚀 Despliegue

### Frontend (Vercel)
```bash
cd frontend
npm run build
# Desplegar en Vercel
```

### Backend (Render/Railway)
```bash
cd backend
# Configurar variables de entorno en la plataforma
# Desplegar con el archivo requirements.txt
```

## 🔮 Próximas Características

- 👤 Sistema de autenticación de usuarios
- 📊 Historial de estudio y estadísticas
- 🎥 Resúmenes en video
- 📱 Aplicación móvil
- 🔄 Sincronización entre dispositivos
- 📚 Biblioteca de documentos

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 🆘 Soporte

Si tienes problemas o preguntas:

1. Revisa la documentación
2. Busca en los issues existentes
3. Crea un nuevo issue con detalles del problema

---

**StudySpark** - Transformando el estudio con inteligencia artificial 🧠✨
