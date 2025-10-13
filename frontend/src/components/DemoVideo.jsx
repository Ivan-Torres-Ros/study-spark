import React from 'react';

const DemoVideo = () => {
  return (
    <div className="demo-video-container">
      <div className="demo-video-header">
        <h3>🎥 AI Generated Video Explanation</h3>
        <p>Watch the AI-generated video explanation of your study material</p>
      </div>
      
      <div className="demo-video-wrapper">
        <div className="demo-video-placeholder">
          <div className="video-icon">🎬</div>
          <h4>AI Video Generation in Progress</h4>
          <p>Our AI is creating a personalized video explanation based on your content</p>
          <div className="video-loading">
            <div className="loading-bar">
              <div className="loading-progress"></div>
            </div>
            <span>Generating video... 85% complete</span>
          </div>
        </div>
      </div>
      
      <div className="video-features">
        <div className="feature-item">
          <span className="feature-icon">🎯</span>
          <span>Personalized content</span>
        </div>
        <div className="feature-item">
          <span className="feature-icon">🔊</span>
          <span>Audio narration</span>
        </div>
        <div className="feature-item">
          <span className="feature-icon">📊</span>
          <span>Visual diagrams</span>
        </div>
        <div className="feature-item">
          <span className="feature-icon">⏱️</span>
          <span>2-3 minutes duration</span>
        </div>
      </div>
    </div>
  );
};

export default DemoVideo;
