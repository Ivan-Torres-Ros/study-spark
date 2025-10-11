# 🚀 Guía de Configuración - StudySpark

Esta guía te ayudará a configurar y ejecutar StudySpark en tu máquina local.

## 📋 Prerrequisitos

### Software Necesario
- **Node.js 16+** y npm
- **Python 3.8+** y pip
- **Git** (opcional, para clonar el repositorio)
- **Cuenta de OpenAI** con API key

### Obtener API Key de OpenAI
1. Ve a [OpenAI Platform](https://platform.openai.com/)
2. Crea una cuenta o inicia sesión
3. Ve a "API Keys" en el menú
4. Crea una nueva API key
5. Copia la clave (la necesitarás para el backend)

## 🛠️ Instalación Paso a Paso

### 1. Preparar el Backend

```bash
# Navegar a la carpeta del backend
cd backend

# Instalar dependencias de Python
pip install -r requirements.txt

# Crear archivo de configuración
copy env.example .env
```

**Editar el archivo `.env`:**
```
OPENAI_API_KEY=tu_api_key_de_openai_aqui
```

### 2. Preparar el Frontend

```bash
# Navegar a la carpeta del frontend
cd frontend

# Instalar dependencias de Node.js
npm install
```

### 3. Ejecutar la Aplicación

#### Opción A: Scripts Automáticos

**Windows:**
```bash
# Desde la raíz del proyecto
start-dev.bat
```

**Linux/Mac:**
```bash
# Desde la raíz del proyecto
./start-dev.sh
```

#### Opción B: Manual

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

## 🌐 Acceso a la Aplicación

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Documentación API**: http://localhost:8000/docs

## 🧪 Probar la Aplicación

1. **Abrir el navegador** en http://localhost:3000
2. **Subir un PDF** de notas de estudio
3. **Esperar el procesamiento** (puede tomar 10-30 segundos)
4. **Revisar el resumen** generado por la IA
5. **Tomar el cuestionario** interactivo
6. **Ver los resultados** y explicaciones

## 🔧 Solución de Problemas

### Error: "No se puede conectar al backend"
- Verifica que el backend esté ejecutándose en el puerto 8000
- Revisa la consola del backend para errores
- Asegúrate de que no hay firewall bloqueando la conexión

### Error: "OpenAI API key not found"
- Verifica que el archivo `.env` existe en la carpeta `backend`
- Confirma que la API key es correcta
- Asegúrate de que tienes créditos en tu cuenta de OpenAI

### Error: "Module not found" en el frontend
- Ejecuta `npm install` en la carpeta `frontend`
- Verifica que Node.js está instalado correctamente

### Error: "PDF processing failed"
- Asegúrate de que el archivo es un PDF válido
- Verifica que el PDF no está protegido con contraseña
- Prueba con un PDF más pequeño (menos de 10MB)

## 📁 Estructura del Proyecto

```
study-spark/
├── frontend/                 # Aplicación React
│   ├── src/
│   │   ├── components/      # Componentes reutilizables
│   │   ├── pages/          # Páginas de la aplicación
│   │   └── styles.css      # Estilos globales
│   ├── public/             # Archivos estáticos
│   └── package.json        # Dependencias del frontend
├── backend/                # API FastAPI
│   ├── main.py            # Servidor principal
│   ├── requirements.txt   # Dependencias Python
│   └── env.example       # Variables de entorno
├── README.md              # Documentación principal
├── SETUP.md              # Esta guía
└── start-dev.bat/sh      # Scripts de desarrollo
```

## 🚀 Despliegue en Producción

### Frontend (Vercel)
1. Conecta tu repositorio a Vercel
2. Configura el directorio de build como `frontend`
3. Ajusta la URL del backend en las variables de entorno

### Backend (Render/Railway)
1. Conecta tu repositorio
2. Configura las variables de entorno:
   - `OPENAI_API_KEY`
3. El directorio raíz debe ser `backend`

## 💡 Consejos de Desarrollo

- **Hot Reload**: El frontend se recarga automáticamente al hacer cambios
- **API Docs**: Visita http://localhost:8000/docs para ver la documentación interactiva
- **Logs**: Revisa la consola del backend para debug
- **CORS**: El backend está configurado para aceptar peticiones del frontend

## 🆘 Obtener Ayuda

Si encuentras problemas:

1. **Revisa los logs** en ambas consolas
2. **Verifica las dependencias** están instaladas
3. **Confirma la API key** de OpenAI
4. **Revisa la documentación** en README.md
5. **Crea un issue** en el repositorio con detalles del error

---

¡Listo! StudySpark debería estar funcionando en tu máquina local. 🎉
