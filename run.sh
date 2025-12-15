#!/bin/bash

echo "========================================"
echo " Playbook DevOps - Streamlit App"
echo "========================================"
echo ""

# Verifica se o Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "[ERRO] Python3 não encontrado!"
    echo "Por favor, instale o Python 3.8 ou superior."
    exit 1
fi

echo "[1/3] Verificando ambiente virtual..."

# Verifica se o ambiente virtual existe
if [ ! -d "venv" ]; then
    echo "[INFO] Criando ambiente virtual..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERRO] Falha ao criar ambiente virtual"
        exit 1
    fi
fi

echo "[2/3] Ativando ambiente virtual..."
source venv/bin/activate

echo "[3/3] Instalando/atualizando dependências..."
pip install -q -r requirements.txt

echo ""
echo "========================================"
echo " Iniciando aplicação Streamlit..."
echo "========================================"
echo ""
echo "A aplicação abrirá em: http://localhost:8501"
echo ""
echo "Pressione Ctrl+C para parar o servidor"
echo ""

streamlit run app.py

