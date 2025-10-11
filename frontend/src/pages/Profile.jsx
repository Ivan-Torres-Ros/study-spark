import React from 'react';

const Profile = () => {
  return (
    <div className="profile-page">
      <div className="profile-header">
        <h1>👤 Mi Perfil</h1>
        <p>Gestiona tu información y preferencias de estudio</p>
      </div>
      
      <div className="profile-content">
        <div className="profile-section">
          <h3>📊 Estadísticas de Estudio</h3>
          <div className="stats-grid">
            <div className="stat-card">
              <div className="stat-number">0</div>
              <div className="stat-label">Archivos Procesados</div>
            </div>
            <div className="stat-card">
              <div className="stat-number">0</div>
              <div className="stat-label">Cuestionarios Completados</div>
            </div>
            <div className="stat-card">
              <div className="stat-number">0%</div>
              <div className="stat-label">Promedio de Puntuación</div>
            </div>
          </div>
        </div>
        
        <div className="profile-section">
          <h3>⚙️ Configuración</h3>
          <div className="settings-list">
            <div className="setting-item">
              <label>Idioma de la interfaz</label>
              <select>
                <option value="es">Español</option>
                <option value="en">English</option>
              </select>
            </div>
            <div className="setting-item">
              <label>Nivel de dificultad del cuestionario</label>
              <select>
                <option value="beginner">Principiante</option>
                <option value="intermediate">Intermedio</option>
                <option value="advanced">Avanzado</option>
              </select>
            </div>
          </div>
        </div>
        
        <div className="profile-section">
          <h3>📚 Historial de Estudio</h3>
          <div className="history-placeholder">
            <p>Aquí aparecerá tu historial de archivos procesados y resultados de cuestionarios.</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Profile;
