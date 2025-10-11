# 🧠 StudySpark - Intelligent Study Assistant

StudySpark is a web application that uses artificial intelligence to transform your study notes into structured summaries and interactive quizzes.

## ✨ Features

- 📄 **PDF Processing**: Upload your study notes in PDF format
- 🤖 **Smart AI**: Automatic content analysis with OpenAI
- 📝 **Topic Summaries**: Automatic content organization
- 🧩 **Interactive Quizzes**: Personalized multiple choice questions
- 🎨 **Modern Interface**: Responsive design and easy to use
- 🌍 **International Ready**: Optimized for global students

## 🚀 Technologies

### Frontend
- React 18
- React Router
- Axios for HTTP requests
- Modern CSS with gradients and animations

### Backend
- FastAPI (Python)
- PyPDF2 for PDF processing
- OpenAI GPT-3.5-turbo for AI
- CORS enabled for development

## 📦 Installation and Setup

### Prerequisites
- Node.js 16+ and npm
- Python 3.8+
- OpenAI account with API key

### 1. Clone the repository
```bash
git clone <repository-url>
cd study-spark
```

### 2. Setup the Backend

```bash
cd backend
pip install -r requirements.txt
```

Create `.env` file:
```bash
cp env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your_api_key_here
```

Run the server:
```bash
python main.py
```

The backend will be available at `http://localhost:8000`

### 3. Setup the Frontend

```bash
cd frontend
npm install
npm start
```

The frontend will be available at `http://localhost:3000`

## 🎯 Usage

1. **Upload PDF**: Drag or select a PDF file with your notes
2. **Processing**: AI analyzes the content and generates summaries
3. **Review Summary**: Explore organized topics with key points
4. **Take Quiz**: Test your knowledge with interactive questions
5. **View Results**: Review your answers and learn from explanations

## 🔧 API Endpoints

### `POST /process`
Processes a PDF file and returns summary and quiz.

**Request:**
- `file`: PDF file (multipart/form-data)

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
Checks the server status.

## 🛠️ Development

### Project Structure
```
study-spark/
├── frontend/
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/         # Pages
│   │   └── styles.css     # Global styles
│   └── package.json
├── backend/
│   ├── main.py           # FastAPI server
│   ├── requirements.txt  # Python dependencies
│   └── env.example      # Environment variables
└── README.md
```

### Technical Features

- **Frontend**: Modular components with React hooks
- **Backend**: REST API with FastAPI and Pydantic validation
- **AI**: Integration with OpenAI GPT-3.5-turbo
- **PDF**: Processing with PyPDF2
- **CORS**: Configured for local development

## 🚀 Deployment

### Frontend (Vercel)
```bash
cd frontend
npm run build
# Deploy to Vercel
```

### Backend (Render/Railway)
```bash
cd backend
# Configure environment variables on the platform
# Deploy with requirements.txt file
```

## 🔮 Upcoming Features

- 👤 User authentication system
- 📊 Study history and statistics
- 🎥 Video summaries
- 📱 Mobile application
- 🔄 Cross-device synchronization
- 📚 Document library

## 🤝 Contributing

1. Fork the project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you have problems or questions:

1. Check the documentation
2. Search existing issues
3. Create a new issue with problem details

---

**StudySpark** - Transforming study with artificial intelligence 🧠✨
