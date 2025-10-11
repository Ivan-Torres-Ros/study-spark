@echo off
echo Starting StudySpark Development Environment...
echo.

echo Starting Backend Server...
start "StudySpark Backend" cmd /k "cd backend && python main.py"

echo Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo Starting Frontend Server...
start "StudySpark Frontend" cmd /k "cd frontend && npm start"

echo.
echo StudySpark is starting up!
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Press any key to exit...
pause > nul
