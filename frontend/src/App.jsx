import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import Profile from './pages/Profile';
import UploadBox from './components/UploadBox';
import SummaryView from './components/SummaryView';
import QuizView from './components/QuizView';
import Loader from './components/Loader';

function App() {
  const [currentStep, setCurrentStep] = useState('upload');
  const [uploadedFile, setUploadedFile] = useState(null);
  const [summary, setSummary] = useState(null);
  const [quiz, setQuiz] = useState(null);
  const [isLoading, setIsLoading] = useState(false);

  const handleFileUpload = async (file) => {
    setIsLoading(true);
    setUploadedFile(file);
    
    try {
      const formData = new FormData();
      formData.append('file', file);
      
      const response = await fetch('http://localhost:8000/process', {
        method: 'POST',
        body: formData,
      });
      
      const data = await response.json();
      setSummary(data.summary);
      setQuiz(data.quiz);
      setCurrentStep('summary');
    } catch (error) {
      console.error('Error processing file:', error);
      alert('Error al procesar el archivo. Por favor, inténtalo de nuevo.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleStartQuiz = () => {
    setCurrentStep('quiz');
  };

  const handleBackToSummary = () => {
    setCurrentStep('summary');
  };

  const handleNewUpload = () => {
    setCurrentStep('upload');
    setUploadedFile(null);
    setSummary(null);
    setQuiz(null);
  };

  return (
    <Router>
      <div className="app">
        <header className="app-header">
          <h1>🧠 StudySpark</h1>
          <p>Tu asistente de estudio inteligente</p>
        </header>
        
        <main className="app-main">
          {isLoading && <Loader />}
          
          {currentStep === 'upload' && !isLoading && (
            <UploadBox onFileUpload={handleFileUpload} />
          )}
          
          {currentStep === 'summary' && summary && (
            <SummaryView 
              summary={summary} 
              onStartQuiz={handleStartQuiz}
              onNewUpload={handleNewUpload}
            />
          )}
          
          {currentStep === 'quiz' && quiz && (
            <QuizView 
              quiz={quiz} 
              onBackToSummary={handleBackToSummary}
              onNewUpload={handleNewUpload}
            />
          )}
        </main>
        
        <Routes>
          <Route path="/profile" element={<Profile />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
