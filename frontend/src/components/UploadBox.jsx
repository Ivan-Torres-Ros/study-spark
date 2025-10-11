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
        alert('Por favor, sube solo archivos PDF.');
      }
    }
  };

  const handleFileInput = (e) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0];
      if (file.type === 'application/pdf') {
        onFileUpload(file);
      } else {
        alert('Por favor, sube solo archivos PDF.');
      }
    }
  };

  return (
    <div className="upload-container">
      <div className="upload-header">
        <h2>📚 Sube tus notas de estudio</h2>
        <p>Arrastra un archivo PDF o haz clic para seleccionar</p>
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
            {dragActive ? 'Suelta el archivo aquí' : 'Haz clic o arrastra tu PDF aquí'}
          </p>
          <p className="upload-hint">Solo archivos PDF</p>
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
        <h3>✨ ¿Qué hace StudySpark?</h3>
        <ul>
          <li>📝 Genera resúmenes inteligentes por tema</li>
          <li>🧩 Crea cuestionarios interactivos</li>
          <li>🎯 Te ayuda a estudiar de forma más eficiente</li>
        </ul>
      </div>
    </div>
  );
};

export default UploadBox;
