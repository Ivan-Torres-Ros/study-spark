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
      // Si es contenido combinado (texto + archivos)
      if (typeof content === 'object' && content.inputMethod === 'combined') {
        console.log('Processing combined content:', content);
        
        // Guardar el texto original para la edición
        if (content.textContent) {
          setOriginalText(content.textContent);
        }
        
            // Verificar si hay archivos para procesar
            const textFiles = uploadedFiles.filter(file => file.type.startsWith('text/'));
            const pdfFiles = uploadedFiles.filter(file => file.type === 'application/pdf');
            
            // Simular carga de 8-10 segundos
            await new Promise(resolve => setTimeout(resolve, 8500));
            
            // Mock data específico para estructuras de datos
            const mockSummary = {
              topics: [
                {
                  title: "Data Structures Overview",
                  summary: "Data structures are the backbone of computer science. They define how data is organized, stored, and accessed efficiently.",
                  keyPoints: [
                    "Data structures are the backbone of computer science",
                    "They define how data is organized, stored, and accessed efficiently",
                    "Fundamental concept for writing better code",
                    "Essential for algorithm design and optimization"
                  ]
                },
                {
                  title: "Linear Data Structures",
                  summary: "Linear structures like arrays, linked lists, stacks, and queues arrange data in sequence. Arrays are fast for access but fixed in size; linked lists are flexible but slower; stacks follow the 'last in, first out' rule, while queues follow 'first in, first out.'",
                  keyPoints: [
                    "Arrays: Fast for access but fixed in size",
                    "Linked Lists: Flexible but slower access",
                    "Stacks: Follow 'last in, first out' rule",
                    "Queues: Follow 'first in, first out' rule"
                  ]
                },
                {
                  title: "Non-Linear Data Structures",
                  summary: "Non-linear structures, such as trees and graphs, represent data in hierarchies or networks. Trees organize information like folders on a computer, and graphs show relationships — for example, in social networks or maps.",
                  keyPoints: [
                    "Trees: Organize information like folders on a computer",
                    "Graphs: Show relationships in social networks or maps",
                    "Hierarchical data organization",
                    "Network representation and analysis"
                  ]
                },
                {
                  title: "Hash Tables",
                  summary: "Hash tables store data as key–value pairs and allow near-instant lookups, making them perfect for databases and caching.",
                  keyPoints: [
                    "Store data as key–value pairs",
                    "Allow near-instant lookups",
                    "Perfect for databases and caching",
                    "Efficient data retrieval system"
                  ]
                },
                {
                  title: "Choosing the Right Structure",
                  summary: "Each structure has strengths and weaknesses. Choosing the right one depends on the problem you need to solve.",
                  keyPoints: [
                    "Each structure has strengths and weaknesses",
                    "Choice depends on the problem to solve",
                    "Consider performance requirements",
                    "Balance between speed and flexibility"
                  ]
                },
                {
                  title: "Conclusion",
                  summary: "In short, mastering data structures means writing faster, smarter, and more efficient code.",
                  keyPoints: [
                    "Mastering data structures improves code quality",
                    "Enables writing faster, smarter code",
                    "Foundation for efficient programming",
                    "Essential skill for software development"
                  ]
                }
              ]
            };

            const mockQuiz = {
              questions: [
                {
                  question: "1. What is the primary purpose of data structures?",
                  options: [
                    "To organize and store data for efficient access and modification",
                    "To make programs run faster automatically",
                    "To reduce memory usage",
                    "To simplify programming languages"
                  ],
                  correctAnswer: 0,
                  explanation: "Data structures organize and store data so that it can be accessed and modified efficiently, affecting algorithm performance."
                },
                {
                  question: "2. Which linear data structure follows the LIFO principle?",
                  options: [
                    "Stack",
                    "Queue",
                    "Array",
                    "Linked List"
                  ],
                  correctAnswer: 0,
                  explanation: "Stacks follow the LIFO (Last In, First Out) principle, used in function calls, undo operations, and expression evaluation."
                },
                {
                  question: "3. What type of data structure is best for representing hierarchical relationships?",
                  options: [
                    "Trees",
                    "Arrays",
                    "Hash Tables",
                    "Stacks"
                  ],
                  correctAnswer: 0,
                  explanation: "Trees are hierarchical structures with nodes connected by edges, perfect for representing hierarchical data like file systems or syntax trees."
                },
                {
                  question: "4. Which data structure provides near O(1) time complexity for lookups?",
                  options: [
                    "Hash Tables",
                    "Linked Lists",
                    "Binary Trees",
                    "Stacks"
                  ],
                  correctAnswer: 0,
                  explanation: "Hash tables use hash functions to compute indices, providing near O(1) time for insertion, deletion, and lookup on average."
                },
                {
                  question: "5. When choosing a data structure, what should you consider first?",
                  options: [
                    "The types of operations needed most frequently",
                    "The programming language being used",
                    "The size of your development team",
                    "The color of your code editor"
                  ],
                  correctAnswer: 0,
                  explanation: "Choosing the right data structure depends on the types of operations needed most frequently, data size, and performance constraints."
                },
                {
                  question: "6. Why are data structures fundamental to computer science?",
                  options: [
                    "They form the basis for designing efficient algorithms and systems",
                    "They make code more readable",
                    "They reduce the need for testing",
                    "They eliminate the need for documentation"
                  ],
                  correctAnswer: 0,
                  explanation: "Data structures are fundamental because they form the basis for designing efficient algorithms and systems that can handle data effectively."
                }
              ]
            };

            // Establecer los datos mock
            setSummary(mockSummary);
            setQuiz(mockQuiz);
            setCurrentStep('summary');
        
        setIsLoading(false);
        
      } else {
        // Procesamiento de solo texto (compatibilidad) - usar el mismo mock
        setTextInput(content);
        console.log('Processing text input:', content);
        
        // Simular carga de 8-10 segundos
        setTimeout(async () => {
          await new Promise(resolve => setTimeout(resolve, 8500));
          
          // Usar el mismo mock data
          const mockSummary = {
            topics: [
              {
                title: "Data Structures Overview",
                summary: "Data structures are the backbone of computer science. They define how data is organized, stored, and accessed efficiently.",
                keyPoints: [
                  "Data structures are the backbone of computer science",
                  "They define how data is organized, stored, and accessed efficiently",
                  "Fundamental concept for writing better code",
                  "Essential for algorithm design and optimization"
                ]
              },
              {
                title: "Linear Data Structures",
                summary: "Linear structures like arrays, linked lists, stacks, and queues arrange data in sequence. Arrays are fast for access but fixed in size; linked lists are flexible but slower; stacks follow the 'last in, first out' rule, while queues follow 'first in, first out.'",
                keyPoints: [
                  "Arrays: Fast for access but fixed in size",
                  "Linked Lists: Flexible but slower access",
                  "Stacks: Follow 'last in, first out' rule",
                  "Queues: Follow 'first in, first out' rule"
                ]
              },
              {
                title: "Non-Linear Data Structures",
                summary: "Non-linear structures, such as trees and graphs, represent data in hierarchies or networks. Trees organize information like folders on a computer, and graphs show relationships — for example, in social networks or maps.",
                keyPoints: [
                  "Trees: Organize information like folders on a computer",
                  "Graphs: Show relationships in social networks or maps",
                  "Hierarchical data organization",
                  "Network representation and analysis"
                ]
              },
              {
                title: "Hash Tables",
                summary: "Hash tables store data as key–value pairs and allow near-instant lookups, making them perfect for databases and caching.",
                keyPoints: [
                  "Store data as key–value pairs",
                  "Allow near-instant lookups",
                  "Perfect for databases and caching",
                  "Efficient data retrieval system"
                ]
              },
              {
                title: "Choosing the Right Structure",
                summary: "Each structure has strengths and weaknesses. Choosing the right one depends on the problem you need to solve.",
                keyPoints: [
                  "Each structure has strengths and weaknesses",
                  "Choice depends on the problem to solve",
                  "Consider performance requirements",
                  "Balance between speed and flexibility"
                ]
              },
              {
                title: "Conclusion",
                summary: "In short, mastering data structures means writing faster, smarter, and more efficient code.",
                keyPoints: [
                  "Mastering data structures improves code quality",
                  "Enables writing faster, smarter code",
                  "Foundation for efficient programming",
                  "Essential skill for software development"
                ]
              }
            ]
          };

          const mockQuiz = {
            questions: [
              {
                question: "1. What is the primary purpose of data structures?",
                options: [
                  "To organize and store data for efficient access and modification",
                  "To make programs run faster automatically",
                  "To reduce memory usage",
                  "To simplify programming languages"
                ],
                correctAnswer: 0,
                explanation: "Data structures organize and store data so that it can be accessed and modified efficiently, affecting algorithm performance."
              },
              {
                question: "2. Which linear data structure follows the LIFO principle?",
                options: [
                  "Stack",
                  "Queue",
                  "Array",
                  "Linked List"
                ],
                correctAnswer: 0,
                explanation: "Stacks follow the LIFO (Last In, First Out) principle, used in function calls, undo operations, and expression evaluation."
              },
              {
                question: "3. What type of data structure is best for representing hierarchical relationships?",
                options: [
                  "Trees",
                  "Arrays",
                  "Hash Tables",
                  "Stacks"
                ],
                correctAnswer: 0,
                explanation: "Trees are hierarchical structures with nodes connected by edges, perfect for representing hierarchical data like file systems or syntax trees."
              },
              {
                question: "4. Which data structure provides near O(1) time complexity for lookups?",
                options: [
                  "Hash Tables",
                  "Linked Lists",
                  "Binary Trees",
                  "Stacks"
                ],
                correctAnswer: 0,
                explanation: "Hash tables use hash functions to compute indices, providing near O(1) time for insertion, deletion, and lookup on average."
              },
              {
                question: "5. When choosing a data structure, what should you consider first?",
                options: [
                  "The types of operations needed most frequently",
                  "The programming language being used",
                  "The size of your development team",
                  "The color of your code editor"
                ],
                correctAnswer: 0,
                explanation: "Choosing the right data structure depends on the types of operations needed most frequently, data size, and performance constraints."
              },
              {
                question: "6. Why are data structures fundamental to computer science?",
                options: [
                  "They form the basis for designing efficient algorithms and systems",
                  "They make code more readable",
                  "They reduce the need for testing",
                  "They eliminate the need for documentation"
                ],
                correctAnswer: 0,
                explanation: "Data structures are fundamental because they form the basis for designing efficient algorithms and systems that can handle data effectively."
              }
            ]
          };
          
          setSummary(mockSummary);
          setQuiz(mockQuiz);
          setCurrentStep('summary');
          setIsLoading(false);
        }, 100);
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