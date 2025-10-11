import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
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
  const [inputMethod, setInputMethod] = useState('pdf'); // 'pdf' or 'text'
  const [textInput, setTextInput] = useState('');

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
      alert('Error processing file. Please try again.');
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

  const handleTextInput = async (text) => {
    setIsLoading(true);
    setTextInput(text);
    
    try {
      // TODO: Implement text processing API call
      console.log('Processing text input:', text);
      // Simulate processing
      setTimeout(() => {
        setSummary({
          topics: [{
            title: "Text Analysis",
            summary: "Your text has been processed and analyzed.",
            keyPoints: ["Key point 1", "Key point 2", "Key point 3"]
          }]
        });
        setQuiz({
          questions: [{
            question: "What was the main topic?",
            options: ["Option A", "Option B", "Option C", "Option D"],
            correctAnswer: 0,
            explanation: "The main topic was identified from your text."
          }]
        });
        setCurrentStep('summary');
        setIsLoading(false);
      }, 2000);
    } catch (error) {
      console.error('Error processing text:', error);
      alert('Error processing text. Please try again.');
      setIsLoading(false);
    }
  };

  const handleLoadConversation = (conversationId) => {
    // TODO: Implement conversation loading
    console.log('Loading conversation:', conversationId);
    alert('Loading conversation feature will be implemented soon!');
  };

  return (
    <Router>
      <div className="app">
        <header className="app-header">
          <div className="header-content">
            <div className="header-left">
              <h1>🧠 StudySpark</h1>
              <p>Your intelligent study assistant</p>
            </div>
            <div className="header-right">
              <Link to="/profile" className="profile-link">
                👤 Profile
              </Link>
            </div>
          </div>
        </header>
        
        <main className="app-main">
          {isLoading && <Loader />}
          
          {currentStep === 'upload' && !isLoading && (
            <UploadBox 
              onFileUpload={handleFileUpload}
              onTextInput={handleTextInput}
              onLoadConversation={handleLoadConversation}
              inputMethod={inputMethod}
              setInputMethod={setInputMethod}
            />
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
