import React, { useState } from 'react';

const UploadBox = ({ onFileUpload, onTextInput, onLoadConversation, inputMethod, setInputMethod }) => {
  const [dragActive, setDragActive] = useState(false);
  const [textInput, setTextInput] = useState('');
  const [showConversations, setShowConversations] = useState(false);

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

  const handleTextSubmit = () => {
    if (textInput.trim()) {
      onTextInput(textInput);
    }
  };

  const handleLoadOldConversation = (conversationId) => {
    onLoadConversation(conversationId);
    setShowConversations(false);
  };

  // Mock data for old conversations
  const oldConversations = [
    { id: 1, title: "Machine Learning Basics", date: "2024-01-15", summary: "Introduction to ML concepts" },
    { id: 2, title: "React Components", date: "2024-01-10", summary: "Understanding React component lifecycle" },
    { id: 3, title: "Database Design", date: "2024-01-05", summary: "SQL and NoSQL database principles" }
  ];

  return (
    <div className="upload-container">
      <div className="upload-header">
        <h2>📚 Upload your study notes</h2>
        <p>Choose your input method below</p>
      </div>

      {/* Input Method Selector */}
      <div className="input-method-selector">
        <button 
          className={`method-btn ${inputMethod === 'pdf' ? 'active' : ''}`}
          onClick={() => setInputMethod('pdf')}
        >
          📄 PDF Document
        </button>
        <button 
          className={`method-btn ${inputMethod === 'text' ? 'active' : ''}`}
          onClick={() => setInputMethod('text')}
        >
          ✍️ Direct Text Input
        </button>
        <button 
          className={`method-btn ${inputMethod === 'conversation' ? 'active' : ''}`}
          onClick={() => setInputMethod('conversation')}
        >
          💬 Load Old Conversation
        </button>
      </div>
      
      {/* PDF Upload Section */}
      {inputMethod === 'pdf' && (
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
      )}

      {/* Text Input Section */}
      {inputMethod === 'text' && (
        <div className="text-input-section">
          <div className="text-input-header">
            <h3>✍️ Enter your study text</h3>
            <p>Paste or type your study material directly</p>
          </div>
          <textarea
            className="text-input"
            placeholder="Enter your study notes, lecture content, or any text you want to analyze..."
            value={textInput}
            onChange={(e) => setTextInput(e.target.value)}
            rows={8}
          />
          <button 
            className="btn btn-primary"
            onClick={handleTextSubmit}
            disabled={!textInput.trim()}
          >
            🚀 Process Text
          </button>
        </div>
      )}

      {/* Old Conversations Section */}
      {inputMethod === 'conversation' && (
        <div className="conversations-section">
          <div className="conversations-header">
            <h3>💬 Your Previous Conversations</h3>
            <p>Load and continue from your previous study sessions</p>
          </div>
          <div className="conversations-list">
            {oldConversations.map((conversation) => (
              <div key={conversation.id} className="conversation-item">
                <div className="conversation-info">
                  <h4>{conversation.title}</h4>
                  <p>{conversation.summary}</p>
                  <span className="conversation-date">{conversation.date}</span>
                </div>
                <button 
                  className="btn btn-secondary"
                  onClick={() => handleLoadOldConversation(conversation.id)}
                >
                  Load
                </button>
              </div>
            ))}
          </div>
        </div>
      )}
      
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
