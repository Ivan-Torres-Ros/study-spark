@echo off
echo Starting StudySpark Application...
echo.

echo Starting Backend (Port 8000)...
start "Backend" cmd /k "python backend\simple_backend.py"

echo.
echo Waiting 3 seconds for backend to start...
timeout /t 3 /nobreak > nul

echo Starting Frontend (Port 3000)...
start "Frontend" cmd /k "cd frontend && C:\Program Files\nodejs\node.exe C:\Program Files\nodejs\node_modules\npm\bin\npm-cli.js run dev"

echo.
echo Both services are starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Press any key to exit this window...
pause > nul
