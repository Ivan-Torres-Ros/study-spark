import React, { useState, useEffect } from 'react';

const Loader = () => {
  const [currentStep, setCurrentStep] = useState(0);
  const [isAnimating, setIsAnimating] = useState(false);
  
  const steps = [
    { icon: '📄', text: 'Extracting content from your documents...' },
    { icon: '🤖', text: 'AI is analyzing your study material...' },
    { icon: '📝', text: 'Generating intelligent summaries...' },
    { icon: '🧩', text: 'Creating personalized quizzes...' },
    { icon: '✨', text: 'Finalizing your AI-powered study guide...' }
  ];

  useEffect(() => {
    const interval = setInterval(() => {
      setIsAnimating(true);
      
      setTimeout(() => {
        setCurrentStep(prev => (prev + 1) % steps.length);
        setIsAnimating(false);
      }, 300);
    }, 2500);

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="loader-container">
      <div className="loader-content">
        <div className="ai-loader">
          <div className="ai-brain">
            <div className="brain-pulse"></div>
            <div className="brain-core">🧠</div>
          </div>
        </div>
        
        <div className="loader-text">
          <h3>Creating your AI-powered study summary</h3>
          <p>Our intelligent system is processing your content to create personalized learning materials</p>
        </div>

        <div className="dynamic-step-container">
          <div className={`dynamic-step ${isAnimating ? 'fade-out' : 'fade-in'}`}>
            <span className="step-icon">{steps[currentStep].icon}</span>
            <span className="step-text">{steps[currentStep].text}</span>
          </div>
        </div>

        <div className="progress-bar">
          <div className="progress-fill"></div>
        </div>
      </div>
    </div>
  );
};

export default Loader;
