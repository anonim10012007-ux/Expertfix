@echo off
echo Starting ExpertFixServices AI Chat Server...

:: Load .env file
for /f "tokens=1,2 delims==" %%a in (.env) do (
    if "%%a"=="ANTHROPIC_API_KEY" set ANTHROPIC_API_KEY=%%b
)

python server.py
pause
