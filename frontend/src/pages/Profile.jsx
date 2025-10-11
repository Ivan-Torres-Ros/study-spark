import React from 'react';

const Profile = () => {
  return (
    <div className="profile-page">
      <div className="profile-header">
        <h1>👤 My Profile</h1>
        <p>Manage your information and study preferences</p>
      </div>
      
      <div className="profile-content">
        <div className="profile-section">
          <h3>📊 Study Statistics</h3>
          <div className="stats-grid">
            <div className="stat-card">
              <div className="stat-number">0</div>
              <div className="stat-label">Files Processed</div>
            </div>
            <div className="stat-card">
              <div className="stat-number">0</div>
              <div className="stat-label">Quizzes Completed</div>
            </div>
            <div className="stat-card">
              <div className="stat-number">0%</div>
              <div className="stat-label">Average Score</div>
            </div>
          </div>
        </div>
        
        <div className="profile-section">
          <h3>⚙️ Settings</h3>
          <div className="settings-list">
            <div className="setting-item">
              <label>Interface Language</label>
              <select>
                <option value="en">English</option>
                <option value="es">Español</option>
              </select>
            </div>
            <div className="setting-item">
              <label>Quiz Difficulty Level</label>
              <select>
                <option value="beginner">Beginner</option>
                <option value="intermediate">Intermediate</option>
                <option value="advanced">Advanced</option>
              </select>
            </div>
          </div>
        </div>
        
        <div className="profile-section">
          <h3>📚 Study History</h3>
          <div className="history-placeholder">
            <p>Your history of processed files and quiz results will appear here.</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Profile;
