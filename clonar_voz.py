#!/usr/bin/env python3
"""
🎤 CLONACIÓN PROFESIONAL DE VOZ CON QWEN3-TTS
================================================
Script optimizado para clonar tu voz con calidad profesional.
Solo necesitas 3+ segundos de audio de referencia.

Autor: Sistema de Clonación de Voz
Modelo: Qwen3-TTS (Alibaba Cloud)
Licencia: Apache 2.0
"""

import torch
import soundfile as sf
from qwen_tts import Qwen3TTSModel
import os
import sys
from pathlib import Path

# Configuración de modelos disponibles
MODELS = {
    "1": {
        "name": "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
        "description": "Alta Calidad (1.7B) - Recomendado",
        "size": "~3.5GB"
    },
    "2": {
        "name": "Qwen/Qwen3-TTS-12Hz-0.6B-Base",
        "description": "Rápido (0.6B) - Para hardware limitado",
        "size": "~1.2GB"
    }
}

# Idiomas soportados
LANGUAGES = ["Spanish", "English", "Chinese", "Japanese", "Korean",
             "German", "French", "Russian", "Portuguese", "Italian"]

# Formatos de audio soportados
AUDIO_FORMATS = [".wav", ".mp3", ".flac", ".ogg", ".m4a"]


def print_header():
    """Imprime el encabezado del programa"""
    print("\n" + "=" * 60)
    print("🎤 CLONACIÓN PROFESIONAL DE VOZ CON QWEN3-TTS")
    print("=" * 60)
    print("Solo necesitas 3+ segundos de audio para clonar tu voz\n")


def select_model():
    """Permite al usuario seleccionar el modelo a usar"""
    print("📦 SELECCIÓN DE MODELO:")
    print("-" * 60)
    for key, model in MODELS.items():
        print(f"  {key}. {model['description']} - Tamaño: {model['size']}")

    choice = input("\nElige el modelo [1-2] (1): ").strip() or "1"

    if choice not in MODELS:
        print("⚠️  Opción no válida, usando modelo por defecto (1)")
        choice = "1"

    selected = MODELS[choice]
    print(f"✅ Seleccionado: {selected['description']}\n")
    return selected["name"]


def validate_audio_file(file_path):
    """Valida que el archivo de audio existe y tiene formato correcto"""
    path = Path(file_path)

    if not path.exists():
        print(f"❌ Error: El archivo no existe: {file_path}")
        return False

    if not path.is_file():
        print(f"❌ Error: La ruta no es un archivo: {file_path}")
        return False

    if path.suffix.lower() not in AUDIO_FORMATS:
        print(f"❌ Error: Formato no soportado: {path.suffix}")
        print(f"   Formatos válidos: {', '.join(AUDIO_FORMATS)}")
        return False

    file_size = path.stat().st_size / (1024 * 1024)  # MB
    if file_size > 100:
        print(f"⚠️  Advertencia: Archivo muy grande ({file_size:.2f}MB)")
        confirm = input("   ¿Continuar? (s/n): ").strip().lower()
        if confirm != 's':
            return False

    return True


def get_audio_reference():
    """Solicita y valida el archivo de audio de referencia"""
    print("📁 AUDIO DE REFERENCIA:")
    print("-" * 60)
    print("Requisitos:")
    print("  • Duración: 3-10 segundos (ideal: 5 segundos)")
    print("  • Calidad: Sin ruido de fondo")
    print("  • Formato: WAV, MP3, FLAC, OGG, M4A")
    print()

    while True:
        ref_audio_path = input("Ruta al archivo de audio: ").strip().strip('"').strip("'")

        if not ref_audio_path:
            print("❌ Debes proporcionar una ruta")
            continue

        # Expandir ruta relativa si es necesario
        ref_audio_path = os.path.expanduser(ref_audio_path)
        ref_audio_path = os.path.abspath(ref_audio_path)

        if validate_audio_file(ref_audio_path):
            return ref_audio_path

        retry = input("\n¿Intentar con otro archivo? (s/n): ").strip().lower()
        if retry != 's':
            sys.exit(1)


def get_transcription():
    """Solicita la transcripción del audio de referencia"""
    print("\n📝 TRANSCRIPCIÓN DEL AUDIO DE REFERENCIA:")
    print("-" * 60)
    print("IMPORTANTE: La transcripción debe ser EXACTA")
    print("  • Incluye puntuación correcta")
    print("  • Respeta mayúsculas/minúsculas")
    print("  • Escribe exactamente lo que se dice en el audio")
    print()

    ref_text = input("Transcripción: ").strip()

    if not ref_text:
        print("❌ Error: Debes proporcionar la transcripción")
        sys.exit(1)

    if len(ref_text) < 10:
        print("⚠️  Advertencia: La transcripción parece muy corta")
        confirm = input("   ¿Es correcta? (s/n): ").strip().lower()
        if confirm != 's':
            return get_transcription()

    return ref_text


def get_language():
    """Solicita el idioma para la síntesis"""
    print("\n🌍 IDIOMA:")
    print("-" * 60)
    print("Idiomas disponibles:")
    for i, lang in enumerate(LANGUAGES, 1):
        print(f"  {i:2d}. {lang}")
    print()

    language = input("Idioma (Spanish): ").strip() or "Spanish"

    # Validar idioma
    if language not in LANGUAGES:
        # Intentar encontrar coincidencia parcial
        matches = [l for l in LANGUAGES if language.lower() in l.lower()]
        if matches:
            language = matches[0]
            print(f"✅ Usando: {language}")
        else:
            print(f"⚠️  Idioma no reconocido, usando 'Spanish'")
            language = "Spanish"

    return language


def get_text_to_synthesize():
    """Solicita el texto a sintetizar"""
    print("\n💬 TEXTO A SINTETIZAR:")
    print("-" * 60)
    print("Escribe el texto que quieres que tu voz clonada diga:")
    print("(Puedes escribir varias líneas, termina con una línea vacía)")
    print()

    lines = []
    while True:
        line = input()
        if not line:
            break
        lines.append(line)

    text_to_speak = " ".join(lines).strip()

    if not text_to_speak:
        print("❌ Error: Debes proporcionar el texto a sintetizar")
        sys.exit(1)

    return text_to_speak


def generate_output_filename(base="voz_clonada"):
    """Genera un nombre de archivo único si ya existe"""
    counter = 1
    output_path = f"{base}_output.wav"

    while os.path.exists(output_path):
        output_path = f"{base}_output_{counter}.wav"
        counter += 1

    return output_path


def main():
    """Función principal del programa"""
    print_header()

    # Paso 1: Seleccionar modelo
    model_name = select_model()

    # Paso 2: Obtener audio de referencia
    ref_audio_path = get_audio_reference()

    # Paso 3: Obtener transcripción
    ref_text = get_transcription()

    # Paso 4: Seleccionar idioma
    language = get_language()

    # Paso 5: Obtener texto a sintetizar
    text_to_speak = get_text_to_synthesize()

    # Paso 6: Cargar modelo
    print("\n🔄 CARGANDO MODELO...")
    print("-" * 60)
    print("Esto puede tardar 1-2 minutos la primera vez")
    print("(El modelo se descargará automáticamente si es necesario)\n")

    try:
        model = Qwen3TTSModel.from_pretrained(
            model_name,
            device_map="auto",  # Auto-detecta GPU/CPU
            dtype=torch.bfloat16,
        )
        print("✅ Modelo cargado correctamente!\n")

    except Exception as e:
        print(f"❌ Error al cargar el modelo: {e}")
        sys.exit(1)

    # Paso 7: Generar audio
    print("🎵 GENERANDO AUDIO CON TU VOZ CLONADA...")
    print("-" * 60)

    try:
        wavs, sr = model.generate_voice_clone(
            text=text_to_speak,
            language=language,
            ref_audio=ref_audio_path,
            ref_text=ref_text,
        )

        # Guardar resultado con nombre único
        output_path = generate_output_filename()
        sf.write(output_path, wavs[0], sr)

        # Mostrar resultados
        duration = len(wavs[0]) / sr
        file_size = os.path.getsize(output_path) / (1024 * 1024)  # MB

        print("\n" + "=" * 60)
        print("✅ ¡VOZ CLONADA EXITOSAMENTE!")
        print("=" * 60)
        print(f"\n📂 Archivo: {output_path}")
        print(f"📊 Calidad: {sr} Hz")
        print(f"⏱️  Duración: {duration:.2f} segundos")
        print(f"💾 Tamaño: {file_size:.2f} MB")
        print(f"\n🎧 Reproduce el archivo para escuchar tu voz clonada!")
        print("=" * 60 + "\n")

    except Exception as e:
        print(f"\n❌ Error al generar audio: {e}")
        print("\n💡 Consejos:")
        print("   • Verifica que la transcripción sea exacta")
        print("   • Asegúrate de que el audio tenga al menos 3 segundos")
        print("   • Intenta con un archivo de audio de mejor calidad")
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Operación cancelada por el usuario")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        sys.exit(1)
