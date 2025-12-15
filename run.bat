@echo off
echo ========================================
echo  Playbook DevOps - Streamlit App
echo ========================================
echo.

REM Verifica se o Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo Por favor, instale o Python 3.8 ou superior.
    pause
    exit /b 1
)

echo [1/3] Verificando ambiente virtual...

REM Verifica se o ambiente virtual existe
if not exist "venv\" (
    echo [INFO] Criando ambiente virtual...
    python -m venv venv
    if errorlevel 1 (
        echo [ERRO] Falha ao criar ambiente virtual
        pause
        exit /b 1
    )
)

echo [2/3] Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo [3/3] Instalando/atualizando dependencias...
pip install -q -r requirements.txt

echo.
echo ========================================
echo  Iniciando aplicacao Streamlit...
echo ========================================
echo.
echo A aplicacao abrira em: http://localhost:8501
echo.
echo Pressione Ctrl+C para parar o servidor
echo.

streamlit run app.py

pause

