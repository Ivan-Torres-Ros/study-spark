import React from 'react';

const SummaryView = ({ summary, onStartQuiz, onNewUpload }) => {
  return (
    <div className="summary-container">
      <div className="summary-header">
        <h2>📝 Resumen Generado</h2>
        <p>Aquí tienes un resumen organizado de tu material de estudio:</p>
      </div>
      
      <div className="summary-content">
        {summary.topics && summary.topics.map((topic, index) => (
          <div key={index} className="topic-section">
            <h3 className="topic-title">📌 {topic.title}</h3>
            <div className="topic-content">
              <p className="topic-summary">{topic.summary}</p>
              {topic.keyPoints && topic.keyPoints.length > 0 && (
                <div className="key-points">
                  <h4>Puntos clave:</h4>
                  <ul>
                    {topic.keyPoints.map((point, pointIndex) => (
                      <li key={pointIndex}>{point}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          </div>
        ))}
      </div>
      
      <div className="summary-actions">
        <button 
          className="btn btn-primary" 
          onClick={onStartQuiz}
        >
          🧩 Comenzar Cuestionario
        </button>
        <button 
          className="btn btn-secondary" 
          onClick={onNewUpload}
        >
          📄 Subir Otro Archivo
        </button>
      </div>
    </div>
  );
};

export default SummaryView;
