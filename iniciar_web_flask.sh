#!/bin/bash
# Script para iniciar la interfaz web de clonación de voz

cd /Users/joanrodriguez/voz
source Qwen3-TTS/venv_qwen/bin/activate

echo ""
echo "🎤 Iniciando Interfaz Web de Clonación de Voz..."
echo ""
echo "📦 Instalando Flask si es necesario..."
pip install -q flask

echo ""
echo "🚀 Iniciando servidor..."
echo ""

python3 app.py
