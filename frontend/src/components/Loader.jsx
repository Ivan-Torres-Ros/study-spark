import React from 'react';

const Loader = () => {
  return (
    <div className="loader-container">
      <div className="loader-content">
        <div className="loader-spinner">
          <div className="spinner"></div>
        </div>
        <h3>🧠 Processing your study material...</h3>
        <p>Our AI is analyzing your content and generating personalized summaries and quizzes.</p>
        <div className="loader-steps">
          <div className="step">📄 Extracting text from PDF</div>
          <div className="step">🤖 Analyzing with AI</div>
          <div className="step">📝 Generating summaries</div>
          <div className="step">🧩 Creating quizzes</div>
        </div>
      </div>
    </div>
  );
};

export default Loader;
