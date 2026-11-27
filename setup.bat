@echo off
cd /d "%~dp0"
echo === 1/4 Git ===
git init -b main
git add .
git commit -m "Esquelet inicial del projecte mini-TCP"
echo.
echo === 2/4 Entorn virtual ===
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
echo.
echo === 3/4 GitHub ===
where gh >nul 2>nul
if %errorlevel%==0 (
  gh repo create mini-tcp --private --source . --remote origin --push
) else (
  echo No tens GitHub CLI. Crea el repo buit "mini-tcp" a github.com i executa:
  echo   git remote add origin https://github.com/TU_USUARI/mini-tcp.git
  echo   git push -u origin main
)
echo.
echo === 4/4 VS Code ===
where code >nul 2>nul
if %errorlevel%==0 ( code . ) else ( echo No s'ha trobat "code" al PATH: obre la carpeta des de VS Code. )
pause
