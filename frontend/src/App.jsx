import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
// Revertir a emojis originales
import Home from './pages/Home';
import Profile from './pages/Profile';

// Componente para hacer scroll al top cuando cambie la ruta
function ScrollToTop() {
  const { pathname } = useLocation();

  useEffect(() => {
    window.scrollTo(0, 0);
  }, [pathname]);

  return null;
}

function App() {
  const [session, setSession] = useState(null);
  const [profile, setProfile] = useState(null);
  const [loadingProfile, setLoadingProfile] = useState(true);
  const [showHistoryModal, setShowHistoryModal] = useState(false);

  useEffect(() => {
    // MVP: Simular usuario logueado automáticamente
    const mockUser = {
      id: 'mvp-user-123',
      email: 'demo@studyspark.com',
      name: 'Demo User'
    };
    
    setSession({ user: mockUser });
    getProfile(mockUser.id);
  }, []);

  const getProfile = (userId) => {
    setLoadingProfile(true);
    console.log('Loading profile for user:', userId);
    
    // MVP: Cargar desde localStorage o crear perfil por defecto
    try {
      const localProfile = localStorage.getItem('studyspark-profile');
      if (localProfile) {
        const parsedProfile = JSON.parse(localProfile);
        console.log('Profile found in localStorage:', parsedProfile);
        setProfile(parsedProfile);
      } else {
        console.log('No profile found, creating default');
        // Crear perfil por defecto para MVP
        const defaultProfile = {
          name: 'Demo User',
          email: 'demo@studyspark.com',
          language: 'English',
          studyLevel: 'University',
          contentType: ['Theoretical', 'Written'],
          learningStyle: ['Visual Learner'],
          studyGoal: ['Exam Preparation'],
          fieldOfStudy: 'Computer Science'
        };
        
        console.log('Default profile created:', defaultProfile);
        setProfile(defaultProfile);
      }
    } catch (error) {
      console.error('Error loading profile:', error.message);
      // MVP: Usar perfil por defecto si falla
      const defaultProfile = {
        name: 'Demo User',
        email: 'demo@studyspark.com',
        language: 'English',
        studyLevel: 'University',
        contentType: ['Theoretical', 'Written'],
        learningStyle: ['Visual Learner'],
        studyGoal: ['Exam Preparation'],
        fieldOfStudy: 'Computer Science'
      };
      setProfile(defaultProfile);
    } finally {
      setLoadingProfile(false);
    }
  };


  return (
    <Router>
      <div className="app">
        <ScrollToTop />
        <Header session={session} profile={profile} showHistoryModal={showHistoryModal} setShowHistoryModal={setShowHistoryModal} />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route
            path="/profile"
            element={
              <Profile
                isLoggedIn={!!session}
                profile={profile}
                setProfile={setProfile}
                loadingProfile={loadingProfile}
              />
            }
          />
        </Routes>
        
        {/* History Modal */}
        {showHistoryModal && (
          <div className="history-modal-overlay">
            <div className="history-modal">
              <div className="history-modal-header">
                <h3>📚 Your Study History</h3>
                <button 
                  className="close-btn"
                  onClick={() => setShowHistoryModal(false)}
                >
                  ✕
                </button>
              </div>
              <div className="history-modal-content">
                <div className="conversations-list">
                  <div className="conversation-item">
                    <div className="conversation-info">
                      <h4>Machine Learning Basics</h4>
                      <p>Introduction to ML concepts and algorithms</p>
                      <span className="conversation-date">2024-01-15</span>
                    </div>
                    <button className="btn btn-primary">Load</button>
                  </div>
                  <div className="conversation-item">
                    <div className="conversation-info">
                      <h4>React Components</h4>
                      <p>Understanding React component lifecycle</p>
                      <span className="conversation-date">2024-01-10</span>
                    </div>
                    <button className="btn btn-primary">Load</button>
                  </div>
                  <div className="conversation-item">
                    <div className="conversation-info">
                      <h4>Database Design</h4>
                      <p>SQL and NoSQL database principles</p>
                      <span className="conversation-date">2024-01-05</span>
                    </div>
                    <button className="btn btn-primary">Load</button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </Router>
  );
}

function Header({ session, profile, showHistoryModal, setShowHistoryModal }) {
  const location = useLocation();
  const isProfile = location.pathname === '/profile';

  return (
    <header className="app-header">
      <div className="header-content">
            <div className="header-left">
              <Link to="/" className="logo-link">
                <h1>🧠 StudySpark</h1>
                <p>Your intelligent study assistant</p>
              </Link>
            </div>
            <div className="header-right">
              <button 
                className="history-btn"
                onClick={() => setShowHistoryModal(true)}
              >
                📚 History
              </button>
              <Link
                to={isProfile ? "/" : "/profile"}
                className={`profile-link ${isProfile ? 'back-link' : ''}`}
              >
                <span>
                  {isProfile ? '🏠 Back to Home' : '👤 Profile'}
                </span>
              </Link>
            </div>
      </div>
    </header>
  );
}

export default App;