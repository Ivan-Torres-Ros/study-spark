import React from 'react';

const Home = () => {
  return (
    <div className="home-page">
      <div className="hero-section">
        <h1>¡Bienvenido a StudySpark! 🧠</h1>
        <p>Tu asistente de estudio inteligente que transforma tus notas en conocimiento estructurado.</p>
      </div>
      
      <div className="features-grid">
        <div className="feature-card">
          <div className="feature-icon">📚</div>
          <h3>Sube tus PDFs</h3>
          <p>Arrastra y suelta tus notas de estudio en formato PDF</p>
        </div>
        
        <div className="feature-card">
          <div className="feature-icon">🤖</div>
          <h3>IA Inteligente</h3>
          <p>Nuestra IA analiza y organiza tu contenido automáticamente</p>
        </div>
        
        <div className="feature-card">
          <div className="feature-icon">📝</div>
          <h3>Resúmenes por Tema</h3>
          <p>Obtén resúmenes estructurados y puntos clave organizados</p>
        </div>
        
        <div className="feature-card">
          <div className="feature-icon">🧩</div>
          <h3>Cuestionarios</h3>
          <p>Pon a prueba tu conocimiento con cuestionarios interactivos</p>
        </div>
      </div>
    </div>
  );
};

export default Home;
