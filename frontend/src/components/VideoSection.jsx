import React, { useState } from 'react';

const VideoSection = ({ isGenerating = true, onGenerateVideo }) => {
  const [isFullscreen, setIsFullscreen] = useState(false);

  const handleGenerateVideo = () => {
    if (onGenerateVideo) {
      onGenerateVideo();
    }
  };

  const handleFullscreen = () => {
    setIsFullscreen(!isFullscreen);
  };

  if (isFullscreen) {
    return (
      <div className="video-fullscreen">
        <div className="video-fullscreen-content">
          <div className="video-fullscreen-header">
            <h3>🎥 AI Generated Video Summary</h3>
            <button 
              className="close-fullscreen-btn"
              onClick={handleFullscreen}
            >
              ✕
            </button>
          </div>
          <div className="video-fullscreen-player">
            <div className="video-placeholder-fullscreen">
              <div className="video-icon">🎬</div>
              <h4>Video Player (Fullscreen Mode)</h4>
              <p>This is where the AI-generated video will be displayed</p>
              <div className="video-controls">
                <button className="btn btn-primary">▶️ Play</button>
                <button className="btn btn-secondary">⏸️ Pause</button>
                <button className="btn btn-secondary">⏹️ Stop</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="video-section">
      <div className="video-header">
        <h3>🎥 AI Generated Video Summary</h3>
        <p>Watch an intelligent video explanation of your study material</p>
      </div>
      <div className="video-container">
        <div className="video-placeholder">
          <div className="video-icon">🎬</div>
          <h4>
            {isGenerating ? 'Video Generation in Progress' : 'Ready to Generate Video'}
          </h4>
          <p>
            {isGenerating 
              ? 'Our AI is creating a personalized video explanation of your content'
              : 'Click the button below to generate an AI-powered video summary'
            }
          </p>
          {isGenerating && (
            <div className="video-loading">
              <div className="loading-dots">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          )}
          <div className="video-actions">
            <button 
              className="btn btn-secondary video-btn"
              onClick={handleGenerateVideo}
              disabled={isGenerating}
            >
              🎥 {isGenerating ? 'Generating...' : 'Generate Video'}
            </button>
            <button 
              className="btn btn-primary video-btn"
              onClick={handleFullscreen}
              disabled={isGenerating}
            >
              🔍 Fullscreen Preview
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default VideoSection;
