#!/bin/bash
# Menú principal para Qwen3-TTS

clear
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║     🎤 CLONACIÓN DE VOZ CON QWEN3-TTS                    ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""
echo "Selecciona una opción:"
echo ""
echo "  1️⃣  Clonar Mi Voz (audio propio)"
echo "  2️⃣  Clonar en Batch (múltiples textos)"
echo "  3️⃣  Interfaz Web (UI visual en navegador)"
echo "  4️⃣  Ver Documentación"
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
        cat README_ES.md | less
        echo ""
        echo "Presiona ENTER para continuar..."
        read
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
        sleep 2
        ./menu.sh
        ;;
esac
