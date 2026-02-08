#!/bin/bash
# Script para abrir interfaz web

cd /Users/joanrodriguez/voz
source Qwen3-TTS/venv_qwen/bin/activate

echo "🌐 Iniciando interfaz web de Qwen3-TTS..."
echo "================================================"
echo ""
echo "Una vez cargado, abre tu navegador en:"
echo "  👉 http://localhost:8000"
echo ""
echo "Presiona Ctrl+C para detener"
echo ""

qwen-tts-demo Qwen/Qwen3-TTS-12Hz-1.7B-Base --ip 0.0.0.0 --port 8000
