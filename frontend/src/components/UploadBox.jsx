import React, { useState } from 'react';

const UploadBox = ({ onFileUpload }) => {
  const [dragActive, setDragActive] = useState(false);

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const file = e.dataTransfer.files[0];
      if (file.type === 'application/pdf') {
        onFileUpload(file);
      } else {
        alert('Please upload only PDF files.');
      }
    }
  };

  const handleFileInput = (e) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0];
      if (file.type === 'application/pdf') {
        onFileUpload(file);
      } else {
        alert('Please upload only PDF files.');
      }
    }
  };

  return (
    <div className="upload-container">
      <div className="upload-header">
        <h2>📚 Upload your study notes</h2>
        <p>Drag a PDF file or click to select</p>
      </div>
      
      <div
        className={`upload-box ${dragActive ? 'drag-active' : ''}`}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
        onClick={() => document.getElementById('file-input').click()}
      >
        <div className="upload-content">
          <div className="upload-icon">📄</div>
          <p className="upload-text">
            {dragActive ? 'Drop the file here' : 'Click or drag your PDF here'}
          </p>
          <p className="upload-hint">PDF files only</p>
        </div>
        
        <input
          id="file-input"
          type="file"
          accept=".pdf"
          onChange={handleFileInput}
          style={{ display: 'none' }}
        />
      </div>
      
      <div className="upload-features">
        <h3>✨ What does StudySpark do?</h3>
        <ul>
          <li>📝 Generates intelligent topic-based summaries</li>
          <li>🧩 Creates interactive quizzes</li>
          <li>🎯 Helps you study more efficiently</li>
        </ul>
      </div>
    </div>
  );
};

export default UploadBox;
