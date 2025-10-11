import React, { useState, useEffect } from 'react';
import UploadBox from '../components/UploadBox';
import SummaryView from '../components/SummaryView';
import QuizView from '../components/QuizView';
import Loader from '../components/Loader';

const Home = () => {
  const [currentStep, setCurrentStep] = useState('upload');
  const [uploadedFile, setUploadedFile] = useState(null);
  const [summary, setSummary] = useState(null);
  const [quiz, setQuiz] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [inputMethod, setInputMethod] = useState('pdf');
  const [textInput, setTextInput] = useState('');
  const [originalText, setOriginalText] = useState('');
  const [showEditInput, setShowEditInput] = useState(false);
  const [uploadedFiles, setUploadedFiles] = useState([]);
  const [editMode, setEditMode] = useState('text');

  // Scroll al top cuando cambie el paso
  useEffect(() => {
    window.scrollTo(0, 0);
  }, [currentStep]);

  // Scroll al top cuando se abra el modal de edición
  useEffect(() => {
    if (showEditInput) {
      window.scrollTo(0, 0);
    }
  }, [showEditInput]);

  const handleFileUpload = async (file) => {
    // Solo añadir el archivo a la lista, NO procesar automáticamente
    setUploadedFile(file);
    setUploadedFiles(prev => [...prev, file]);
    console.log('File added:', file.name);
  };

  const handleTextInput = async (content) => {
    setIsLoading(true);
    window.scrollTo(0, 0);
    
    try {
      // Si es contenido combinado (texto + PDFs)
      if (typeof content === 'object' && content.inputMethod === 'combined') {
        console.log('Processing combined content:', content);
        
        // Guardar el texto original para la edición
        if (content.textContent) {
          setOriginalText(content.textContent);
        }
        
        // Crear FormData para enviar todo al backend
        const formData = new FormData();
        
        // Añadir texto si existe
        if (content.textContent) {
          formData.append('text', content.textContent);
        }
        
        // Añadir archivos PDF si existen
        if (content.files && content.files.length > 0) {
          content.files.forEach((file, index) => {
            formData.append(`file_${index}`, file);
          });
        }
        
        // Añadir indicador de contenido combinado
        formData.append('input_type', 'combined');
        
        // MVP: Simular procesamiento sin backend
        console.log('Processing combined content (MVP mode):', content);
        
        // Simular tiempo de procesamiento
        setTimeout(() => {
          setSummary({
            topics: [
              {
                title: "Introduction to the Topic",
                summary: "This section covers the fundamental concepts and provides a comprehensive overview of the main subject matter. It establishes the foundation for understanding more advanced topics.",
                keyPoints: [
                  "Core concepts and definitions",
                  "Historical context and background",
                  "Key principles and methodologies",
                  "Practical applications and examples"
                ]
              },
              {
                title: "Advanced Concepts",
                summary: "Building upon the foundational knowledge, this section explores more complex ideas and their interconnections. It delves into sophisticated theories and their real-world implications.",
                keyPoints: [
                  "Complex theoretical frameworks",
                  "Advanced methodologies and techniques",
                  "Interdisciplinary connections",
                  "Future research directions"
                ]
              },
              {
                title: "Practical Applications",
                summary: "This section demonstrates how theoretical knowledge translates into practical solutions. It provides real-world examples and case studies that illustrate the concepts in action.",
                keyPoints: [
                  "Real-world implementation strategies",
                  "Case studies and examples",
                  "Best practices and methodologies",
                  "Common challenges and solutions"
                ]
              }
            ]
          });
          
          setQuiz({
            questions: [
              {
                question: "What is the main focus of the introduction section?",
                options: [
                  "Advanced theoretical frameworks",
                  "Fundamental concepts and overview",
                  "Practical implementation strategies",
                  "Future research directions"
                ],
                correctAnswer: 1,
                explanation: "The introduction section focuses on fundamental concepts and provides a comprehensive overview."
              },
              {
                question: "Which section covers real-world applications?",
                options: [
                  "Introduction to the Topic",
                  "Advanced Concepts",
                  "Practical Applications",
                  "All of the above"
                ],
                correctAnswer: 2,
                explanation: "The Practical Applications section demonstrates how theoretical knowledge translates into real-world solutions."
              }
            ]
          });
          
          setCurrentStep('summary');
          setIsLoading(false);
        }, 3000); // 3 segundos de simulación
        
      } else {
        // Procesamiento de solo texto (compatibilidad)
        setTextInput(content);
        console.log('Processing text input:', content);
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
      }
    } catch (error) {
      console.error('Error processing content:', error);
      alert('Error processing content. Please try again.');
      setIsLoading(false);
    }
  };

  const handleLoadConversation = (conversationId) => {
    console.log('Loading conversation:', conversationId);
    alert('Loading conversation feature will be implemented soon!');
  };

  const handleEditInput = (mode) => {
    setShowEditInput(true);
    setEditMode(mode);
    setInputMethod(mode);
  };

  const handleAddMoreContent = async (newContent) => {
    setIsLoading(true);
    window.scrollTo(0, 0);
    console.log('Adding more content:', newContent);
    
    // Usar el texto del textarea directamente (ya incluye el texto existente + nuevo)
    setOriginalText(newContent);
    setTextInput(newContent);
    
    console.log('Updated text:', newContent);
    
    setTimeout(() => {
      setSummary(prevSummary => ({
        ...prevSummary,
        topics: [
          ...prevSummary.topics,
          {
            title: "Additional Content",
            summary: "New content has been added to your study material.",
            keyPoints: ["New key point 1", "New key point 2"]
          }
        ]
      }));
      setShowEditInput(false);
      setIsLoading(false);
    }, 2000);
  };

  const handleAddMoreFiles = async (newFile) => {
    setIsLoading(true);
    window.scrollTo(0, 0);
    setUploadedFiles(prev => [...prev, newFile]);
    
    console.log('Adding more files:', newFile);
    console.log('Total files now:', uploadedFiles.length + 1);
    
    setTimeout(() => {
      setSummary(prevSummary => ({
        ...prevSummary,
        topics: [
          ...prevSummary.topics,
          {
            title: "Additional Files",
            summary: "New files have been added to your study material.",
            keyPoints: ["New file processed", "Content integrated"]
          }
        ]
      }));
      setShowEditInput(false);
      setIsLoading(false);
    }, 2000);
  };

  const handleStartQuiz = () => {
    setCurrentStep('quiz');
    window.scrollTo(0, 0);
  };

  const handleBackToSummary = () => {
    setCurrentStep('summary');
    window.scrollTo(0, 0);
  };

  const handleNewUpload = () => {
    setCurrentStep('upload');
    setUploadedFile(null);
    setSummary(null);
    setQuiz(null);
  };

  return (
    <div className="home-page">
      <main className="app-main">
        {isLoading && <Loader />}
        
        {currentStep === 'upload' && !isLoading && (
          <UploadBox 
            onFileUpload={handleFileUpload}
            onTextInput={handleTextInput}
            onLoadConversation={handleLoadConversation}
            onAddMoreContent={handleAddMoreContent}
            onAddMoreFiles={handleAddMoreFiles}
            inputMethod={inputMethod}
            setInputMethod={setInputMethod}
            isEditMode={false}
            onCancelEdit={() => setShowEditInput(false)}
            existingText={textInput}
            existingFiles={uploadedFiles}
          />
        )}
        
        {currentStep === 'summary' && summary && (
          <SummaryView 
            summary={summary} 
            onStartQuiz={handleStartQuiz}
            onNewUpload={handleNewUpload}
            onEditInput={handleEditInput}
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

      {/* Edit Panel Overlay */}
      {showEditInput && (
        <div className="edit-panel-overlay">
          <div className="edit-panel">
            <div className="edit-panel-header">
              <h3>📝 Add More Content</h3>
              <button 
                className="close-btn"
                onClick={() => setShowEditInput(false)}
              >
                ✕
              </button>
            </div>
            <div className="edit-panel-content">
              <UploadBox 
                onFileUpload={handleFileUpload}
                onTextInput={handleTextInput}
                onLoadConversation={handleLoadConversation}
                onAddMoreContent={handleAddMoreContent}
                onAddMoreFiles={handleAddMoreFiles}
                inputMethod={inputMethod}
                setInputMethod={setInputMethod}
                isEditMode={true}
                onCancelEdit={() => setShowEditInput(false)}
                existingText={originalText}
                existingFiles={uploadedFiles}
                showConversations={false}
              />
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Home;