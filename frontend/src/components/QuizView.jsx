import React, { useState } from 'react';

const QuizView = ({ quiz, onBackToSummary, onNewUpload }) => {
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [selectedAnswers, setSelectedAnswers] = useState({});
  const [showResults, setShowResults] = useState(false);
  const [score, setScore] = useState(0);

  const handleAnswerSelect = (questionIndex, answerIndex) => {
    setSelectedAnswers({
      ...selectedAnswers,
      [questionIndex]: answerIndex
    });
  };

  const handleNextQuestion = () => {
    if (currentQuestion < quiz.questions.length - 1) {
      setCurrentQuestion(currentQuestion + 1);
    } else {
      calculateScore();
      setShowResults(true);
    }
  };

  const handlePreviousQuestion = () => {
    if (currentQuestion > 0) {
      setCurrentQuestion(currentQuestion - 1);
    }
  };

  const calculateScore = () => {
    let correctAnswers = 0;
    quiz.questions.forEach((question, index) => {
      if (selectedAnswers[index] === question.correctAnswer) {
        correctAnswers++;
      }
    });
    setScore(Math.round((correctAnswers / quiz.questions.length) * 100));
  };

  const resetQuiz = () => {
    setCurrentQuestion(0);
    setSelectedAnswers({});
    setShowResults(false);
    setScore(0);
  };

  if (showResults) {
    return (
      <div className="quiz-results">
        <div className="results-header">
          <h2>🎉 ¡Cuestionario Completado!</h2>
          <div className="score-display">
            <h3>Tu puntuación: {score}%</h3>
            <p>{score >= 70 ? '¡Excelente trabajo! 🎯' : score >= 50 ? 'Buen intento! 💪' : 'Sigue estudiando! 📚'}</p>
          </div>
        </div>
        
        <div className="results-breakdown">
          <h4>Revisión de respuestas:</h4>
          {quiz.questions.map((question, index) => {
            const userAnswer = selectedAnswers[index];
            const isCorrect = userAnswer === question.correctAnswer;
            return (
              <div key={index} className={`question-review ${isCorrect ? 'correct' : 'incorrect'}`}>
                <h5>Pregunta {index + 1}: {question.question}</h5>
                <p>Tu respuesta: {question.options[userAnswer]}</p>
                {!isCorrect && (
                  <p>Respuesta correcta: {question.options[question.correctAnswer]}</p>
                )}
                <p className="explanation">{question.explanation}</p>
              </div>
            );
          })}
        </div>
        
        <div className="results-actions">
          <button className="btn btn-primary" onClick={resetQuiz}>
            🔄 Intentar de Nuevo
          </button>
          <button className="btn btn-secondary" onClick={onBackToSummary}>
            📝 Ver Resumen
          </button>
          <button className="btn btn-secondary" onClick={onNewUpload}>
            📄 Nuevo Archivo
          </button>
        </div>
      </div>
    );
  }

  const currentQ = quiz.questions[currentQuestion];
  const progress = ((currentQuestion + 1) / quiz.questions.length) * 100;

  return (
    <div className="quiz-container">
      <div className="quiz-header">
        <h2>🧩 Cuestionario Interactivo</h2>
        <div className="quiz-progress">
          <div className="progress-bar">
            <div 
              className="progress-fill" 
              style={{ width: `${progress}%` }}
            ></div>
          </div>
          <p>Pregunta {currentQuestion + 1} de {quiz.questions.length}</p>
        </div>
      </div>
      
      <div className="question-container">
        <h3 className="question-text">{currentQ.question}</h3>
        
        <div className="options-container">
          {currentQ.options.map((option, index) => (
            <button
              key={index}
              className={`option-button ${
                selectedAnswers[currentQuestion] === index ? 'selected' : ''
              }`}
              onClick={() => handleAnswerSelect(currentQuestion, index)}
            >
              {option}
            </button>
          ))}
        </div>
      </div>
      
      <div className="quiz-navigation">
        <button 
          className="btn btn-secondary" 
          onClick={handlePreviousQuestion}
          disabled={currentQuestion === 0}
        >
          ← Anterior
        </button>
        
        <button 
          className="btn btn-primary" 
          onClick={handleNextQuestion}
          disabled={selectedAnswers[currentQuestion] === undefined}
        >
          {currentQuestion === quiz.questions.length - 1 ? 'Finalizar' : 'Siguiente →'}
        </button>
      </div>
    </div>
  );
};

export default QuizView;
