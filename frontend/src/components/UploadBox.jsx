import React, { useState } from 'react';

const UploadBox = ({ onFileUpload, onTextInput, onLoadConversation, onAddMoreContent, onAddMoreFiles, inputMethod, setInputMethod, isEditMode, onCancelEdit, existingText, existingFiles, showConversations = true }) => {
  const [dragActive, setDragActive] = useState(false);
  const [textInput, setTextInput] = useState('');
  const [showConversationsList, setShowConversationsList] = useState(false);
  const [addedFiles, setAddedFiles] = useState([]);

  // Inicializar el textInput con el texto existente cuando se abre en modo edición
  React.useEffect(() => {
    if (isEditMode && existingText) {
      setTextInput(existingText);
    }
  }, [isEditMode, existingText]);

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
      if (file.type === 'application/pdf' || file.type.startsWith('text/')) {
        // Añadir archivo a la lista local y notificar al padre
        setAddedFiles(prev => [...prev, file]);
        onFileUpload(file);
      } else {
        alert('Please upload only PDF or text files.');
      }
    }
  };

  const handleFileInput = (e) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0];
      if (file.type === 'application/pdf' || file.type.startsWith('text/')) {
        if (isEditMode) {
          onAddMoreFiles(file);
        } else {
          // Añadir archivo a la lista local y notificar al padre
          setAddedFiles(prev => [...prev, file]);
          onFileUpload(file);
        }
      } else {
        alert('Please upload only PDF or text files.');
      }
    }
  };

  const handleTextSubmit = () => {
    if (textInput.trim()) {
      if (isEditMode) {
        onAddMoreContent(textInput);
      } else {
        onTextInput(textInput);
      }
    }
  };

  const handleProcessAll = async () => {
    if (isEditMode) {
      // En modo edición, solo añadir contenido
      if (textInput.trim()) {
        onAddMoreContent(textInput);
      }
    } else {
      // En modo inicial, procesar todo el contenido
      if (textInput.trim() || addedFiles.length > 0) {
        // Crear un objeto con todo el contenido para enviar al backend
        const allContent = {
          textContent: textInput.trim(),
          files: addedFiles,
          inputMethod: 'combined' // Indicar que es contenido combinado
        };
        
        // Llamar a la función de procesamiento con todo el contenido
        onTextInput(allContent);
      }
    }
  };

  const handleLoadOldConversation = (conversationId) => {
    onLoadConversation(conversationId);
    setShowConversationsList(false);
  };

  // Mock data for old conversations
  const oldConversations = [
    { id: 1, title: "Machine Learning Basics", date: "2024-01-15", summary: "Introduction to ML concepts" },
    { id: 2, title: "React Components", date: "2024-01-10", summary: "Understanding React component lifecycle" },
    { id: 3, title: "Database Design", date: "2024-01-05", summary: "SQL and NoSQL database principles" }
  ];

  return (
    <div className="minimalist-upload">

      {/* Combined Input Interface */}
      <div className="combined-input-interface">
        <div className="input-sections">
          {/* PDF Upload Section */}
          <div className="pdf-upload-section">
            <div className="section-header">
              <h3>📄 Add PDF Documents</h3>
              <p>Upload PDF files to analyze</p>
            </div>
            
                {/* Existing Files Display */}
                {isEditMode && existingFiles && existingFiles.length > 0 && (
                  <div className="existing-files">
                    <h4>📁 Current Files ({existingFiles.length}):</h4>
                    <div className="files-list">
                      {existingFiles.map((file, index) => (
                        <div key={index} className="file-item">
                          <span className="file-name">📄 {file.name}</span>
                          <span className="file-size">({(file.size / 1024 / 1024).toFixed(2)} MB)</span>
                        </div>
                      ))}
                    </div>
                    <p className="add-more-hint">You can add more files below</p>
                  </div>
                )}

                {/* Added Files Display */}
                {!isEditMode && addedFiles.length > 0 && (
                  <div className="added-files">
                    <h4>✅ Added Files:</h4>
                    <div className="files-list">
                      {addedFiles.map((file, index) => (
                        <div key={index} className="file-item">
                          <span className="file-name">📄 {file.name}</span>
                          <span className="file-size">({(file.size / 1024 / 1024).toFixed(2)} MB)</span>
                        </div>
                      ))}
                    </div>
                    <p className="add-more-text">You can add more files or start the analysis</p>
                  </div>
                )}
            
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
                  {dragActive ? 'Drop the file here' : isEditMode ? 'Add more PDF files' : 'Click or drag your PDF here'}
                </p>
                <p className="upload-hint">PDF and text files (.txt, .md, .doc, .docx)</p>
              </div>
              
              <input
                id="file-input"
                type="file"
                accept=".pdf,.txt,.md,.doc,.docx"
                onChange={handleFileInput}
                style={{ display: 'none' }}
              />
            </div>
          </div>

              {/* Text Input Section */}
              <div className="text-input-section">
                <div className="section-header">
                  <h3>✍️ Add Text Content</h3>
                  <p>Paste or type your study material directly</p>
                </div>
                
                
                <textarea
                  className="text-input"
                  placeholder={isEditMode ? "Add more text content..." : "Enter your study notes, lecture content, or any text you want to analyze..."}
                  value={textInput}
                  onChange={(e) => setTextInput(e.target.value)}
                  rows={6}
                />
              </div>
        </div>

        {/* Process Button */}
        <div className="process-section">
            <button 
              className="btn btn-primary process-btn"
              onClick={handleProcessAll}
              disabled={!textInput.trim() && addedFiles.length === 0}
            >
              🚀 Start Analysis
            </button>
          <p className="process-hint">
            {textInput.trim() && addedFiles.length > 0
              ? 'Will process both text and PDFs together'
              : textInput.trim() 
                ? 'Will process your text content'
                : addedFiles.length > 0
                  ? 'Will process your PDF files'
                  : 'Add some content to get started'
            }
          </p>
        </div>
      </div>
      

    </div>
  );
};

export default UploadBox;
