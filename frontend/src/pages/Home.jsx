import React from 'react';

const Home = () => {
  return (
    <div className="home-page">
      <div className="hero-section">
        <h1>Welcome to StudySpark! 🧠</h1>
        <p>Your intelligent study assistant that transforms your notes into structured knowledge.</p>
      </div>
      
      <div className="features-grid">
        <div className="feature-card">
          <div className="feature-icon">📚</div>
          <h3>Upload PDFs</h3>
          <p>Drag and drop your study notes in PDF format</p>
        </div>
        
        <div className="feature-card">
          <div className="feature-icon">🤖</div>
          <h3>Smart AI</h3>
          <p>Our AI analyzes and organizes your content automatically</p>
        </div>
        
        <div className="feature-card">
          <div className="feature-icon">📝</div>
          <h3>Topic Summaries</h3>
          <p>Get structured summaries and organized key points</p>
        </div>
        
        <div className="feature-card">
          <div className="feature-icon">🧩</div>
          <h3>Interactive Quizzes</h3>
          <p>Test your knowledge with interactive quizzes</p>
        </div>
      </div>
    </div>
  );
};

export default Home;
