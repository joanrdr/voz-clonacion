#!/bin/bash
# Script de inicio rápido para sistema de clonación de voz

clear
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║  🎤 SISTEMA DE CLONACIÓN DE VOZ - INICIO RÁPIDO            ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
echo "Este script te ayudará a configurar todo rápidamente."
echo ""

# Verificar que estamos en el directorio correcto
if [ ! -d "Qwen3-TTS" ]; then
    echo "❌ Error: No se encuentra el directorio Qwen3-TTS"
    echo "   Asegúrate de estar en el directorio correcto"
    exit 1
fi

# Verificar entorno virtual
if [ ! -d "Qwen3-TTS/venv_qwen" ]; then
    echo "❌ Error: No se encuentra el entorno virtual"
    echo "   Instala primero las dependencias"
    exit 1
fi

echo "✅ Entorno virtual encontrado"
echo ""
echo "Selecciona qué quieres hacer:"
echo ""
echo "  1️⃣  Clonar mi voz (audio propio)"
echo "  2️⃣  Clonación batch (múltiples textos)"
echo "  3️⃣  Interfaz web (UI visual)"
echo "  4️⃣  Menú completo"
echo ""
echo "  0️⃣  Salir"
echo ""
echo -n "Tu elección [1-4, 0]: "
read opcion

case $opcion in
    1)
        echo ""
        echo "🎙️  Iniciando clonación de voz..."
        ./iniciar_clonar_voz.sh
        ;;
    2)
        echo ""
        echo "📦 Iniciando clonación en batch..."
        cd /Users/joanrodriguez/voz
        source Qwen3-TTS/venv_qwen/bin/activate
        python3 clonar_voz_batch.py
        ;;
    3)
        echo ""
        echo "🌐 Iniciando interfaz web..."
        ./iniciar_web.sh
        ;;
    4)
        echo ""
        ./menu.sh
        ;;
    0)
        echo ""
        echo "👋 ¡Hasta luego!"
        exit 0
        ;;
    *)
        echo ""
        echo "❌ Opción no válida"
        exit 1
        ;;
esac
