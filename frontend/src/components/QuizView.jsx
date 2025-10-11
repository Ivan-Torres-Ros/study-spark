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
      window.scrollTo(0, 0);
    } else {
      calculateScore();
      setShowResults(true);
      window.scrollTo(0, 0);
    }
  };

  const handlePreviousQuestion = () => {
    if (currentQuestion > 0) {
      setCurrentQuestion(currentQuestion - 1);
      window.scrollTo(0, 0);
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
    window.scrollTo(0, 0);
  };

  if (showResults) {
    return (
      <div className="quiz-results">
        <div className="results-header">
          <h2>🎉 Quiz Completed!</h2>
          <div className="score-display">
            <h3>Your score: {score}%</h3>
            <p>{score >= 70 ? 'Excellent work! 🎯' : score >= 50 ? 'Good try! 💪' : 'Keep studying! 📚'}</p>
          </div>
        </div>
        
        <div className="results-breakdown">
          <h4>Answer review:</h4>
          {quiz.questions.map((question, index) => {
            const userAnswer = selectedAnswers[index];
            const isCorrect = userAnswer === question.correctAnswer;
            return (
              <div key={index} className={`question-review ${isCorrect ? 'correct' : 'incorrect'}`}>
                <h5>Question {index + 1}: {question.question}</h5>
                <p>Your answer: {question.options[userAnswer]}</p>
                {!isCorrect && (
                  <p>Correct answer: {question.options[question.correctAnswer]}</p>
                )}
                <p className="explanation">{question.explanation}</p>
              </div>
            );
          })}
        </div>
        
        <div className="results-actions">
          <button className="btn btn-primary" onClick={resetQuiz}>
            🔄 Try Again
          </button>
          <button className="btn btn-secondary" onClick={onNewUpload}>
            🏠 Back to Main Menu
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
        <h2>🧩 Interactive Quiz</h2>
        <div className="quiz-progress">
          <div className="progress-bar">
            <div 
              className="progress-fill" 
              style={{ width: `${progress}%` }}
            ></div>
          </div>
          <p>Question {currentQuestion + 1} of {quiz.questions.length}</p>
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
          ← Previous
        </button>
        
        <button 
          className="btn btn-primary" 
          onClick={handleNextQuestion}
          disabled={selectedAnswers[currentQuestion] === undefined}
        >
          {currentQuestion === quiz.questions.length - 1 ? 'Finish' : 'Next →'}
        </button>
      </div>
    </div>
  );
};

export default QuizView;
