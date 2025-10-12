import React, { useState, useRef, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';

const Profile = ({ isLoggedIn = false, profile: initialProfile, setProfile: setGlobalProfile, loadingProfile }) => {
  const navigate = useNavigate();
  const [profile, setLocalProfile] = useState({
    name: 'Demo User',
    email: 'demo@studyspark.com',
    language: 'English',
    studyLevel: '',
    contentType: [],
    learningStyle: [],
    studyGoal: [],
    fieldOfStudy: ''
  });

  // Sincroniza el perfil inicial con el estado local cuando cambie
  useEffect(() => {
    if (initialProfile) {
      console.log('Updating local profile with:', initialProfile);
      setLocalProfile(initialProfile);
      setInputValues(prev => ({
        ...prev,
        name: initialProfile.name || 'Demo User',
        email: initialProfile.email || 'demo@studyspark.com',
        language: initialProfile.language || 'English',
        studyLevel: initialProfile.studyLevel || '',
        contentType: initialProfile.contentType || [],
        learningStyle: initialProfile.learningStyle || [],
        studyGoal: initialProfile.studyGoal || [],
        fieldOfStudy: initialProfile.fieldOfStudy || ''
      }));
      // Resetear cambios pendientes al cargar perfil
      setHasUnsavedChanges(false);
    }
  }, [initialProfile]);

  // Detectar cambios en el perfil
  useEffect(() => {
    if (profile && initialProfile) {
      const hasChanges = JSON.stringify(profile) !== JSON.stringify(initialProfile);
      setHasUnsavedChanges(hasChanges);
    }
  }, [profile, initialProfile]);

  const [showSuggestions, setShowSuggestions] = useState({
    studyLevel: false,
    contentType: false,
    learningStyle: false,
    studyGoal: false,
    fieldOfStudy: false
  });

  const [inputValues, setInputValues] = useState({
    language: 'English',
    studyLevel: '',
    contentType: [],
    learningStyle: [],
    studyGoal: [],
    fieldOfStudy: ''
  });

  const inputRefs = {
    language: useRef(null),
    studyLevel: useRef(null),
    contentType: useRef(null),
    learningStyle: useRef(null),
    studyGoal: useRef(null),
    fieldOfStudy: useRef(null)
  };

  const languages = [
    'English', 'Español'
  ];

  const studyLevels = [
    'Middle School', 'High School', 'University', 'PhD/Doctorate', 'Professional'
  ];

  const contentTypes = [
    'Theoretical', 'Written', 'Multiple Choice', 'Exam Correction', 'Video'
  ];

  const learningStyles = [
    'Visual Learner', 'Auditory Learner', 'Kinesthetic Learner', 'Reading/Writing'
  ];

  const studyGoals = [
    'Exam Preparation', 'Research', 'Professional Development', 'General Learning', 'Skill Building'
  ];

  const studyFields = [
    // Technology & Computer Science
    'Computer Science', 'Software Engineering', 'Information Technology', 'Data Science', 
    'Artificial Intelligence', 'Machine Learning', 'Cybersecurity', 'Computer Engineering',
    'Information Systems', 'Web Development', 'Mobile App Development', 'Game Development',
    'Database Administration', 'Network Engineering', 'Cloud Computing', 'DevOps',
    'Blockchain Technology', 'Quantum Computing', 'Robotics', 'Human-Computer Interaction',
    
    // Engineering
    'Engineering', 'Mechanical Engineering', 'Electrical Engineering', 'Civil Engineering',
    'Chemical Engineering', 'Aerospace Engineering', 'Biomedical Engineering', 'Environmental Engineering',
    'Industrial Engineering', 'Materials Engineering', 'Nuclear Engineering', 'Petroleum Engineering',
    'Automotive Engineering', 'Marine Engineering', 'Agricultural Engineering', 'Systems Engineering',
    
    // Medicine & Health Sciences
    'Medicine', 'Nursing', 'Pharmacy', 'Dentistry', 'Veterinary Medicine', 'Physical Therapy',
    'Occupational Therapy', 'Public Health', 'Epidemiology', 'Biomedical Sciences',
    'Anatomy', 'Physiology', 'Pathology', 'Pharmacology', 'Neuroscience', 'Genetics',
    'Immunology', 'Cardiology', 'Oncology', 'Pediatrics', 'Psychiatry', 'Surgery',
    
    // Business & Economics
    'Business Administration', 'Economics', 'Finance', 'Accounting', 'Marketing',
    'International Business', 'Entrepreneurship', 'Management', 'Human Resources',
    'Supply Chain Management', 'Operations Research', 'Real Estate', 'Insurance',
    'Banking', 'Investment Management', 'Corporate Finance', 'Business Analytics',
    
    // Social Sciences
    'Psychology', 'Sociology', 'Anthropology', 'Political Science', 'International Relations',
    'Criminology', 'Social Work', 'Communication Studies', 'Journalism', 'Public Relations',
    'Linguistics', 'Cultural Studies', 'Gender Studies', 'Urban Studies', 'Demographics',
    
    // Natural Sciences
    'Mathematics', 'Physics', 'Chemistry', 'Biology', 'Geology', 'Astronomy',
    'Environmental Science', 'Marine Biology', 'Botany', 'Zoology', 'Microbiology',
    'Biochemistry', 'Biotechnology', 'Ecology', 'Meteorology', 'Oceanography',
    'Paleontology', 'Forensic Science', 'Agricultural Science', 'Food Science',
    
    // Humanities & Arts
    'Literature', 'History', 'Philosophy', 'Art & Design', 'Fine Arts', 'Graphic Design',
    'Architecture', 'Music', 'Theater', 'Film Studies', 'Creative Writing', 'Poetry',
    'Classical Studies', 'Religious Studies', 'Mythology', 'Archaeology', 'Art History',
    'Digital Arts', 'Photography', 'Sculpture', 'Painting', 'Dance', 'Fashion Design',
    
    // Education
    'Education', 'Early Childhood Education', 'Elementary Education', 'Secondary Education',
    'Special Education', 'Educational Psychology', 'Curriculum Development', 'Educational Technology',
    'Adult Education', 'Higher Education Administration', 'Teaching', 'Educational Leadership',
    
    // Law & Legal Studies
    'Law', 'Criminal Law', 'Civil Law', 'Constitutional Law', 'International Law',
    'Environmental Law', 'Corporate Law', 'Intellectual Property Law', 'Human Rights Law',
    'Legal Studies', 'Paralegal Studies', 'Criminology', 'Forensic Psychology',
    
    // Languages & Communication
    'English Literature', 'Spanish Literature', 'French Literature', 'German Literature',
    'Comparative Literature', 'Linguistics', 'Translation Studies', 'Interpretation',
    'Communication Studies', 'Mass Communication', 'Digital Media', 'Broadcasting',
    'Public Speaking', 'Technical Writing', 'Creative Writing', 'Journalism',
    
    // Applied Sciences
    'Agriculture', 'Food Science', 'Nutrition', 'Kinesiology', 'Sports Science',
    'Exercise Physiology', 'Recreation Management', 'Tourism', 'Hospitality Management',
    'Culinary Arts', 'Fashion Design', 'Textile Design', 'Interior Design',
    'Landscape Architecture', 'Urban Planning', 'Construction Management',
    
    // Emerging Fields
    'Sustainability Studies', 'Climate Science', 'Renewable Energy', 'Green Technology',
    'Digital Marketing', 'E-commerce', 'Social Media Management', 'Content Creation',
    'User Experience Design', 'Product Management', 'Project Management',
    'Quality Assurance', 'Risk Management', 'Compliance', 'Ethics',
    
    // Interdisciplinary
    'Bioinformatics', 'Computational Biology', 'Digital Humanities', 'Environmental Engineering',
    'Health Informatics', 'Medical Technology', 'Biostatistics', 'Epidemiology',
    'Public Policy', 'International Development', 'Global Studies', 'Area Studies',
    'Cognitive Science', 'Behavioral Economics', 'Neuroeconomics', 'Psycholinguistics'
  ];

  const handleInputChange = (field, value) => {
    setInputValues(prev => ({
      ...prev,
      [field]: value
    }));
    
    setShowSuggestions(prev => ({
      ...prev,
      [field]: value.length > 0
    }));
  };

  const handleSuggestionClick = (field, value) => {
    setInputValues(prev => ({
      ...prev,
      [field]: value
    }));
    
    setLocalProfile(prev => ({
      ...prev,
      [field]: value
    }));
    
    setShowSuggestions(prev => ({
      ...prev,
      [field]: false
    }));
  };

  const handleVisualOptionClick = (field, value) => {
    // Si ya está seleccionado, lo deselecciona
    if (profile[field] === value) {
      setLocalProfile(prev => ({
        ...prev,
        [field]: ''
      }));
      setInputValues(prev => ({
        ...prev,
        [field]: ''
      }));
    } else {
      // Si no está seleccionado, lo selecciona
      setLocalProfile(prev => ({
        ...prev,
        [field]: value
      }));
      setInputValues(prev => ({
        ...prev,
        [field]: value
      }));
    }
  };

  const handleMultipleSelection = (field, value) => {
    setLocalProfile(prev => {
      const currentArray = prev[field] || [];
      const isSelected = currentArray.includes(value);
      
      if (isSelected) {
        // Remove from array
        return {
          ...prev,
          [field]: currentArray.filter(item => item !== value)
        };
      } else {
        // Add to array
        return {
          ...prev,
          [field]: [...currentArray, value]
        };
      }
    });
    
    setInputValues(prev => {
      const currentArray = prev[field] || [];
      const isSelected = currentArray.includes(value);
      
      if (isSelected) {
        return {
          ...prev,
          [field]: currentArray.filter(item => item !== value)
        };
      } else {
        return {
          ...prev,
          [field]: [...currentArray, value]
        };
      }
    });
  };

  const getFilteredSuggestions = (field, value) => {
    const options = {
      studyLevel: studyLevels,
      contentType: contentTypes,
      learningStyle: learningStyles,
      studyGoal: studyGoals,
      fieldOfStudy: studyFields
    };
    
    return options[field].filter(option =>
      option.toLowerCase().includes(value.toLowerCase())
    );
  };

  const handleInputFocus = (field) => {
    setShowSuggestions(prev => ({
      ...prev,
      [field]: true
    }));
  };

  const handleInputBlur = (field) => {
    setTimeout(() => {
      setShowSuggestions(prev => ({
        ...prev,
        [field]: false
      }));
    }, 200);
  };

  // Estado para controlar si hay cambios pendientes
  const [hasUnsavedChanges, setHasUnsavedChanges] = useState(false);

  // Función para guardar manualmente (Mock - solo localStorage)
  const handleSaveProfile = () => {
    if (!profile) return;

    try {
      console.log('Saving profile to localStorage:', profile);
      
      // MVP: Guardar en localStorage
      localStorage.setItem('studyspark-profile', JSON.stringify(profile));
      console.log('Profile saved successfully!');
      
      // Actualizar el estado global para sincronizar con App.jsx
      setGlobalProfile(profile);
      
      // Marcar como guardado
      setHasUnsavedChanges(false);
      
    } catch (error) {
      console.error('Error saving profile:', error);
      alert('Error saving profile: ' + error.message);
    }
  };

  return (
    <div className="profile-page">
      <div className="profile-header">
        <h1>👤 Profile Settings</h1>
        <p>Personalize your AI-powered learning experience</p>
      </div>

      <div className="profile-content">
        <div className="card">
          <div className="card-header">
            <h3 className="card-title">📊 Learning Analytics</h3>
          </div>
          <div className="card-content">
            <div className="stats-grid">
              <div className="stat-card">
                <div className="stat-number">47</div>
                <div className="stat-label">Files Processed</div>
              </div>
              <div className="stat-card">
                <div className="stat-number">23</div>
                <div className="stat-label">Summaries Generated</div>
              </div>
              <div className="stat-card">
                <div className="stat-number">87%</div>
                <div className="stat-label">Average Score</div>
              </div>
            </div>
          </div>
        </div>
        
        <div className="card">
          <div className="card-header">
            <h3 className="card-title">👤 Personal Information</h3>
          </div>
          <div className="card-content">
            <div className="settings-list">
              <div className="setting-item">
                <label>Full Name</label>
                <input
                  type="text"
                  value={profile.name || ''}
                  onChange={(e) => {
                    setLocalProfile(prev => ({ ...prev, name: e.target.value }));
                    setInputValues(prev => ({ ...prev, name: e.target.value }));
                  }}
                  placeholder="Enter your full name"
                  className="modern-input"
                />
              </div>

              <div className="setting-item">
                <label>Email Address</label>
                <input
                  type="email"
                  value={profile.email || ''}
                  onChange={(e) => {
                    setLocalProfile(prev => ({ ...prev, email: e.target.value }));
                    setInputValues(prev => ({ ...prev, email: e.target.value }));
                  }}
                  placeholder="Enter your email address"
                  className="modern-input"
                />
              </div>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="card-header">
            <h3 className="card-title">⚙️ Study Preferences</h3>
          </div>
          <div className="card-content">
            <div className="settings-list">
            <div className="setting-item">
              <label>Interface Language</label>
              <div className="language-switch-container">
                <div className="language-switch">
                  <button
                    className={`language-btn ${profile.language === 'English' ? 'active' : ''}`}
                    onClick={() => {
                      setLocalProfile(prev => ({ ...prev, language: 'English' }));
                      setInputValues(prev => ({ ...prev, language: 'English' }));
                    }}
                  >
                    🇺🇸 English
                  </button>
                  <button
                    className={`language-btn ${profile.language === 'Español' ? 'active' : ''}`}
                    onClick={() => {
                      setLocalProfile(prev => ({ ...prev, language: 'Español' }));
                      setInputValues(prev => ({ ...prev, language: 'Español' }));
                    }}
                  >
                    🇪🇸 Español
                  </button>
                </div>
              </div>
            </div>
            
            <div className="setting-item">
              <label>Field of Study</label>
              <div className="autocomplete-container">
                <input
                  ref={inputRefs.fieldOfStudy}
                  type="text"
                  value={inputValues.fieldOfStudy}
                  onChange={(e) => handleInputChange('fieldOfStudy', e.target.value)}
                  onFocus={() => handleInputFocus('fieldOfStudy')}
                  onBlur={() => handleInputBlur('fieldOfStudy')}
                  placeholder="Type to search your field of study..."
                  className="modern-input"
                />
                {showSuggestions.fieldOfStudy && (
                  <div className="suggestions-dropdown">
                    {getFilteredSuggestions('fieldOfStudy', inputValues.fieldOfStudy).map((field, index) => (
                      <div
                        key={index}
                        className="suggestion-item"
                        onClick={() => handleSuggestionClick('fieldOfStudy', field)}
                      >
                        {field}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>

            <div className="setting-item">
              <label>Current Study Level</label>
              <div className="visual-selector">
                {studyLevels.map((level, index) => (
                  <button
                    key={index}
                    className={`visual-option ${profile.studyLevel === level ? 'selected' : ''}`}
                    onClick={() => handleVisualOptionClick('studyLevel', level)}
                  >
                    <div className="option-icon">
                      {index === 0 && '🏫'}
                      {index === 1 && '🎓'}
                      {index === 2 && '📚'}
                      {index === 3 && '👨‍🎓'}
                      {index === 4 && '💼'}
                    </div>
                    <span className="option-text">{level}</span>
                  </button>
                ))}
              </div>
            </div>

            <div className="setting-item">
              <label>Preferred Content Type</label>
              <div className="visual-selector">
                {contentTypes.map((type, index) => (
                  <button
                    key={index}
                    className={`visual-option ${profile.contentType.includes(type) ? 'selected' : ''}`}
                    onClick={() => handleMultipleSelection('contentType', type)}
                  >
                    <div className="option-icon">
                      {index === 0 && '📖'}
                      {index === 1 && '✍️'}
                      {index === 2 && '📝'}
                      {index === 3 && '✅'}
                      {index === 4 && '🎥'}
                    </div>
                    <span className="option-text">{type}</span>
                  </button>
                ))}
              </div>
            </div>

            <div className="setting-item">
              <label>Learning Style</label>
              <div className="visual-selector">
                {learningStyles.map((style, index) => (
                  <button
                    key={index}
                    className={`visual-option ${profile.learningStyle.includes(style) ? 'selected' : ''}`}
                    onClick={() => handleMultipleSelection('learningStyle', style)}
                  >
                    <div className="option-icon">
                      {index === 0 && '👁️'}
                      {index === 1 && '👂'}
                      {index === 2 && '✋'}
                      {index === 3 && '✍️'}
                    </div>
                    <span className="option-text">{style}</span>
                  </button>
                ))}
              </div>
            </div>

            <div className="setting-item">
              <label>Study Goal</label>
              <div className="visual-selector">
                {studyGoals.map((goal, index) => (
                  <button
                    key={index}
                    className={`visual-option ${profile.studyGoal.includes(goal) ? 'selected' : ''}`}
                    onClick={() => handleMultipleSelection('studyGoal', goal)}
                  >
                    <div className="option-icon">
                      {index === 0 && '📝'}
                      {index === 1 && '🔬'}
                      {index === 2 && '💼'}
                      {index === 3 && '📚'}
                      {index === 4 && '🛠️'}
                    </div>
                    <span className="option-text">{goal}</span>
                  </button>
                ))}
              </div>
            </div>
          </div>
          </div>
        </div>
        
        <div className="card">
          <div className="card-header">
            <h3 className="card-title">📚 Study History</h3>
          </div>
          <div className="card-content">
            <div className="conversations-list">
              <div className="conversation-item">
                <div className="conversation-info">
                  <div className="conversation-header">
                    <h4>🧠 Machine Learning Basics</h4>
                    <span className="conversation-date">2024-01-15</span>
                  </div>
                  <p>Introduction to ML concepts and algorithms</p>
                  <div className="conversation-stats">
                    <div className="stats-group">
                      <span className="stat">📊 3 Topics</span>
                      <span className="stat">❓ 5 Questions</span>
                      <span className="stat">⏱️ 12 min</span>
                    </div>
                    <button className="btn btn-primary">Show More</button>
                  </div>
                </div>
              </div>
              
              <div className="conversation-item">
                <div className="conversation-info">
                  <div className="conversation-header">
                    <h4>⚛️ React Components</h4>
                    <span className="conversation-date">2024-01-10</span>
                  </div>
                  <p>Understanding React component lifecycle</p>
                  <div className="conversation-stats">
                    <div className="stats-group">
                      <span className="stat">📊 2 Topics</span>
                      <span className="stat">❓ 3 Questions</span>
                      <span className="stat">⏱️ 8 min</span>
                    </div>
                    <button className="btn btn-primary">Show More</button>
                  </div>
                </div>
              </div>
              
              <div className="conversation-item">
                <div className="conversation-info">
                  <div className="conversation-header">
                    <h4>🗄️ Database Design</h4>
                    <span className="conversation-date">2024-01-05</span>
                  </div>
                  <p>SQL and NoSQL database principles</p>
                  <div className="conversation-stats">
                    <div className="stats-group">
                      <span className="stat">📊 4 Topics</span>
                      <span className="stat">❓ 7 Questions</span>
                      <span className="stat">⏱️ 15 min</span>
                    </div>
                    <button className="btn btn-primary">Show More</button>
                  </div>
                </div>
              </div>
              
              <div className="conversation-item">
                <div className="conversation-info">
                  <div className="conversation-header">
                    <h4>🎨 UI/UX Design</h4>
                    <span className="conversation-date">2024-01-02</span>
                  </div>
                  <p>User interface and experience design principles</p>
                  <div className="conversation-stats">
                    <div className="stats-group">
                      <span className="stat">📊 3 Topics</span>
                      <span className="stat">❓ 4 Questions</span>
                      <span className="stat">⏱️ 10 min</span>
                    </div>
                    <button className="btn btn-primary">Show More</button>
                  </div>
                </div>
              </div>
              
              <div className="conversation-item">
                <div className="conversation-info">
                  <div className="conversation-header">
                    <h4>🔐 Cybersecurity</h4>
                    <span className="conversation-date">2023-12-28</span>
                  </div>
                  <p>Network security and data protection</p>
                  <div className="conversation-stats">
                    <div className="stats-group">
                      <span className="stat">📊 5 Topics</span>
                      <span className="stat">❓ 8 Questions</span>
                      <span className="stat">⏱️ 18 min</span>
                    </div>
                    <button className="btn btn-primary">Show More</button>
                  </div>
                </div>
              </div>
              
              <div className="conversation-item">
                <div className="conversation-info">
                  <div className="conversation-header">
                    <h4>🌐 Web Development</h4>
                    <span className="conversation-date">2023-12-20</span>
                  </div>
                  <p>Modern web development with React and Node.js</p>
                  <div className="conversation-stats">
                    <div className="stats-group">
                      <span className="stat">📊 4 Topics</span>
                      <span className="stat">❓ 6 Questions</span>
                      <span className="stat">⏱️ 14 min</span>
                    </div>
                    <button className="btn btn-primary">Show More</button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div className="profile-footer">
          <div className="save-section">
            <button className="btn btn-primary save-profile-btn" onClick={handleSaveProfile}>
              💾 Save Profile
            </button>
            {hasUnsavedChanges && (
              <span className="unsaved-changes-indicator">
                ⚠️ Unsaved changes
              </span>
            )}
          </div>
          <button className="btn btn-secondary back-to-home-btn" onClick={() => navigate('/')}>
            🏠 Back to Main Menu
          </button>
        </div>
      </div>
    </div>
  );
};

export default Profile;