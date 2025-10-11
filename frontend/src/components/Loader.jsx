import React from 'react';

const Loader = () => {
  return (
    <div className="loader-container">
      <div className="loader-content">
        <div className="loader-spinner">
          <div className="spinner"></div>
        </div>
        <h3>🧠 Procesando tu material de estudio...</h3>
        <p>Nuestra IA está analizando tu contenido y generando resúmenes y cuestionarios personalizados.</p>
        <div className="loader-steps">
          <div className="step">📄 Extrayendo texto del PDF</div>
          <div className="step">🤖 Analizando con IA</div>
          <div className="step">📝 Generando resúmenes</div>
          <div className="step">🧩 Creando cuestionarios</div>
        </div>
      </div>
    </div>
  );
};

export default Loader;
