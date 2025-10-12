# 🎨 Frontend Development Guide - Arnau Branch

This branch is dedicated to frontend development while the backend is handled separately.

## 🚀 Quick Start

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies (if not already done)
npm install

# Start development server
npm start
```

## 📁 Frontend Structure

```
frontend/
├── src/
│   ├── components/          # Reusable React components
│   │   ├── UploadBox.jsx   # PDF upload with drag & drop
│   │   ├── SummaryView.jsx # Display AI-generated summaries
│   │   ├── QuizView.jsx    # Interactive quiz interface
│   │   └── Loader.jsx      # Loading states and animations
│   ├── pages/              # Main application pages
│   │   ├── Home.jsx        # Landing page with features
│   │   └── Profile.jsx     # User profile and settings
│   ├── App.jsx            # Main application component
│   ├── index.jsx          # Application entry point
│   └── styles.css         # Global styles and components
├── public/                 # Static assets
└── package.json           # Dependencies and scripts
```

## 🎯 Development Focus Areas

### 1. **UI/UX Improvements**
- [ ] Enhanced drag & drop animations
- [ ] Better mobile responsiveness
- [ ] Loading state improvements
- [ ] Error handling UI
- [ ] Accessibility features

### 2. **Component Enhancements**
- [ ] UploadBox: Better file validation feedback
- [ ] SummaryView: Improved topic navigation
- [ ] QuizView: Enhanced quiz experience
- [ ] Loader: More engaging loading animations

### 3. **New Features**
- [ ] Dark mode toggle
- [ ] Progress tracking
- [ ] Export functionality
- [ ] Study session analytics
- [ ] Offline support

### 4. **Performance Optimizations**
- [ ] Code splitting
- [ ] Lazy loading
- [ ] Image optimization
- [ ] Bundle size reduction

## 🔧 Development Commands

```bash
# Start development server
npm start

# Build for production
npm run build

# Run tests
npm test

# Lint code
npm run lint

# Format code
npm run format
```

## 🎨 Design System

### Colors
- Primary: `#667eea` (Blue gradient)
- Secondary: `#764ba2` (Purple gradient)
- Success: `#48bb78` (Green)
- Error: `#f56565` (Red)
- Warning: `#ed8936` (Orange)

### Typography
- Font Family: `'Segoe UI', Tahoma, Geneva, Verdana, sans-serif`
- Headings: Bold, various sizes
- Body: Regular weight, readable line height

### Components
- Buttons: Rounded corners, hover effects
- Cards: Subtle shadows, rounded borders
- Forms: Clean inputs with focus states

## 📱 Responsive Design

- **Mobile First**: Design for mobile, enhance for desktop
- **Breakpoints**: 
  - Mobile: < 768px
  - Tablet: 768px - 1024px
  - Desktop: > 1024px

## 🔗 Backend Integration

The frontend communicates with the backend via:
- **Base URL**: `http://localhost:8000`
- **Main Endpoint**: `POST /process` for PDF processing
- **Health Check**: `GET /health` for server status

## 🚀 Deployment

### Development
```bash
npm start  # Runs on http://localhost:3000
```

### Production
```bash
npm run build  # Creates optimized build in /build
```

## 📝 Notes for Glovo Hackathon

- **English Interface**: All text is in English for international audience
- **Modern Design**: Clean, professional look suitable for presentation
- **Responsive**: Works on all devices
- **Fast Loading**: Optimized for quick demos
- **Accessible**: Good UX for all users

## 🤝 Collaboration

- **Branch**: `arnau` (frontend development)
- **Main**: `main` (stable releases)
- **Backend**: Separate branch for backend development
- **Merges**: Regular integration with main branch

---

**Happy coding! 🚀**
