import React, { useState } from 'react';
import VideoSection from './VideoSection';
import DemoVideo from './DemoVideo';
import AudioPlayer from './AudioPlayer';

const SummaryView = ({ summary, onStartQuiz, onNewUpload, onEditInput }) => {
  const [expandedCards, setExpandedCards] = useState({}); // All cards closed by default
  const [topicQuestions, setTopicQuestions] = useState({});
  const [userAnswers, setUserAnswers] = useState({});
  const [answerFeedback, setAnswerFeedback] = useState({});

  // Debug: Log the summary data
  console.log('SummaryView received summary:', summary);

  const toggleCard = (index) => {
    setExpandedCards(prev => ({
      ...prev,
      [index]: !prev[index]
    }));
  };

  // Generar una pregunta simple para cada tema
  const generateQuestionForTopic = (topic, topicIndex) => {
    if (topicQuestions[topicIndex]) return topicQuestions[topicIndex];
    
    const question = {
      id: `${topicIndex}-1`,
      question: `What is the main focus of "${topic.title}"?`,
      options: [
        topic.summary.split(' ').slice(0, 6).join(' '),
        "Advanced theoretical concepts",
        "Practical implementation strategies", 
        "Historical background and context"
      ],
      correct: 0,
      difficulty: 'easy'
    };
    
    setTopicQuestions(prev => ({
      ...prev,
      [topicIndex]: [question]
    }));
    
    return [question];
  };

  const handleAnswer = (topicIndex, questionId, selectedAnswer, correctAnswer) => {
    const isCorrect = selectedAnswer === correctAnswer;
    
    setUserAnswers(prev => ({
      ...prev,
      [`${topicIndex}-${questionId}`]: selectedAnswer
    }));
    
    setAnswerFeedback(prev => ({
      ...prev,
      [`${topicIndex}-${questionId}`]: isCorrect
    }));
  };

      return (
        <div className="summary-container">
          <div className="summary-header">
            <div className="summary-title-section">
              <h2>📝 Generated Summary</h2>
              <p>Here's an organized summary of your study material:</p>
            </div>
            <div className="summary-actions-header">
              <button 
                className="btn btn-outline edit-all-btn" 
                onClick={() => onEditInput('combined')}
              >
                ✏️ Edit Content
              </button>
            </div>
          </div>
      
      <div className="summary-content">
        <div className="topics-grid">
          {summary.topics && summary.topics.map((topic, index) => (
            <div key={index} className={`topic-card ${expandedCards[index] ? 'expanded' : 'collapsed'}`}>
              <div 
                className="topic-card-header"
                onClick={() => toggleCard(index)}
              >
                <div className="topic-header-content">
                  <div className="topic-icon">
                    {index === 0 && '🎯'}
                    {index === 1 && '📚'}
                    {index === 2 && '💡'}
                    {index === 3 && '🔬'}
                    {index === 4 && '⚡'}
                    {index > 4 && '📖'}
                  </div>
                  <div className="topic-title-section">
                    <h3 className="topic-title">{topic.title}</h3>
                    <p className="topic-subtitle">Click to {expandedCards[index] ? 'collapse' : 'expand'} details</p>
                  </div>
                </div>
                <div className="expand-icon">
                  {expandedCards[index] ? '−' : '+'}
                </div>
              </div>
              
              {expandedCards[index] && (
                <div className="topic-card-content">
                  <div className="topic-summary">
                    <p>{topic.summary}</p>
                  </div>
                  
                  {topic.keyPoints && topic.keyPoints.length > 0 && (
                    <div className="key-points-section">
                      <h4 className="key-points-title">Key Points</h4>
                      <div className="key-points-list">
                        {topic.keyPoints.map((point, pointIndex) => (
                          <div key={pointIndex} className="key-point-item">
                            <div className="key-point-bullet">•</div>
                            <span className="key-point-text">{point}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}

                  {/* Interactive Questions Section */}
                  <div className="questions-section">
                    <h4 className="questions-title">❓ Quick Question</h4>
                    <p className="questions-subtitle">One simple question to check understanding</p>
                    
                    {generateQuestionForTopic(topic, index).map((question, qIndex) => (
                      <div key={question.id} className="question-card">
                        <div className="question-header">
                          <h5 className="question-text">{question.question}</h5>
                          <span className={`difficulty-badge ${question.difficulty}`}>
                            {question.difficulty}
                          </span>
                        </div>
                        
                        <div className="question-instructions">
                          <p>Select the correct answer:</p>
                        </div>
                        
                        <div className="question-options">
                          {question.options.map((option, optionIndex) => {
                            const answerKey = `${index}-${question.id}`;
                            const userAnswer = userAnswers[answerKey];
                            const feedback = answerFeedback[answerKey];
                            const isSelected = userAnswer === optionIndex;
                            const isCorrect = optionIndex === question.correct;
                            
                            let optionClass = 'question-option';
                            
                            // Si ya se respondió la pregunta
                            if (userAnswer !== undefined) {
                              if (isSelected && isCorrect) {
                                optionClass += ' correct';
                              } else if (isSelected && !isCorrect) {
                                optionClass += ' incorrect';
                              } else if (!isSelected && isCorrect) {
                                optionClass += ' correct-answer';
                              }
                            } else {
                              // Si no se ha respondido, mostrar selección normal
                              if (isSelected) {
                                optionClass += ' selected';
                              }
                            }
                            
                            // Estilos inline para asegurar que se vean los colores
                            let inlineStyle = {};
                            
                            if (userAnswer !== undefined) {
                              if (isSelected && isCorrect) {
                                // Verde para respuesta correcta
                                inlineStyle = {
                                  backgroundColor: '#dcfce7',
                                  border: '3px solid #22c55e',
                                  color: '#166534',
                                  fontWeight: 'bold'
                                };
                              } else if (isSelected && !isCorrect) {
                                // Rojo para respuesta incorrecta
                                inlineStyle = {
                                  backgroundColor: '#fef2f2',
                                  border: '3px solid #ef4444',
                                  color: '#991b1b',
                                  fontWeight: 'bold'
                                };
                              } else if (!isSelected && isCorrect) {
                                // Verde para la respuesta correcta no seleccionada
                                inlineStyle = {
                                  backgroundColor: '#bbf7d0',
                                  border: '3px solid #22c55e',
                                  color: '#166534',
                                  fontWeight: 'bold'
                                };
                              }
                            } else if (isSelected) {
                              // Azul para opción seleccionada
                              inlineStyle = {
                                backgroundColor: '#dbeafe',
                                border: '3px solid #3b82f6',
                                color: '#1e40af',
                                fontWeight: 'bold'
                              };
                            }
                            
                            return (
                              <button
                                key={optionIndex}
                                className={optionClass}
                                style={inlineStyle}
                                onClick={() => handleAnswer(index, question.id, optionIndex, question.correct)}
                                disabled={userAnswer !== undefined}
                              >
                                <span 
                                  className="option-letter"
                                  style={{
                                    backgroundColor: userAnswer !== undefined && isSelected 
                                      ? (isCorrect ? '#22c55e' : '#ef4444')
                                      : userAnswer !== undefined && isCorrect
                                        ? '#22c55e'
                                        : isSelected 
                                          ? '#3b82f6'
                                          : '#6b7280',
                                    color: 'white',
                                    fontWeight: 'bold'
                                  }}
                                >
                                  {String.fromCharCode(65 + optionIndex)}
                                </span>
                                <span className="option-text">{option}</span>
                                {userAnswer !== undefined && (
                                  <span className="feedback-icon">
                                    {isSelected ? (feedback ? '✓' : '✗') : (isCorrect ? '✓' : '')}
                                  </span>
                                )}
                              </button>
                            );
                          })}
                        </div>
                        
                        {userAnswers[`${index}-${question.id}`] !== undefined && (
                          <div className={`feedback-message ${answerFeedback[`${index}-${question.id}`] ? 'correct' : 'incorrect'}`}>
                            {answerFeedback[`${index}-${question.id}`] 
                              ? '🎉 Correct! Great understanding!' 
                              : '💡 Review the content to better understand this topic.'
                            }
                          </div>
                        )}
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          ))}
        </div>
      </div>

      {/* Audio Player Section */}
      <AudioPlayer />
      
      {/* Video Section - Coming Soon */}
      <div className="video-coming-soon">
        <div className="coming-soon-header">
          <h3>🎥 AI Generated Video</h3>
          <p>Coming Soon - Video explanations will be available in future updates</p>
        </div>
        <div className="coming-soon-placeholder">
          <div className="coming-soon-icon">🚧</div>
          <h4>Video Generation in Development</h4>
          <p>We're working on AI-generated video explanations for your study materials</p>
        </div>
      </div>
      
          <div className="summary-actions">
            <div className="primary-actions">
              <button 
                className="btn btn-primary quiz-btn" 
                onClick={onStartQuiz}
              >
                🧩 Start Quiz
              </button>
            </div>
            
            <div className="secondary-actions">
              <button 
                className="btn btn-outline back-to-menu-btn" 
                onClick={onNewUpload}
              >
                🏠 Back to Menu
              </button>
            </div>
          </div>
    </div>
  );
};

export default SummaryView;
