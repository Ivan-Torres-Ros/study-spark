import React from 'react';

const VideoSection = () => {
  return (
    <div className="video-section">
      <div className="video-header">
        <h3>🎥 AI Generated Video Summary</h3>
        <p>Watch an AI-generated video explanation of this topic</p>
      </div>
      <div className="video-container">
        <div className="video-placeholder">
          <div className="video-icon">🎬</div>
          <h4>AI Video Coming Soon</h4>
          <p>Our AI is generating a personalized video explanation for this topic</p>
          <div className="video-features">
            <span className="feature">✨ AI-generated</span>
            <span className="feature">🎯 Personalized</span>
            <span className="feature">📚 Educational</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default VideoSection;