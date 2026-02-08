#!/usr/bin/env python3
"""
📦 CLONACIÓN DE VOZ EN BATCH CON QWEN3-TTS
===========================================
Script optimizado para generar múltiples audios con la misma voz clonada.
Ideal para crear lotes de contenido con tu voz.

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
from datetime import datetime

# Configuración de modelos
MODELS = {
    "1": {
        "name": "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
        "description": "Alta Calidad (1.7B)",
        "size": "~3.5GB"
    },
    "2": {
        "name": "Qwen/Qwen3-TTS-12Hz-0.6B-Base",
        "description": "Rápido (0.6B)",
        "size": "~1.2GB"
    }
}

LANGUAGES = ["Spanish", "English", "Chinese", "Japanese", "Korean",
             "German", "French", "Russian", "Portuguese", "Italian"]

AUDIO_FORMATS = [".wav", ".mp3", ".flac", ".ogg", ".m4a"]


def print_header():
    """Imprime el encabezado del programa"""
    print("\n" + "=" * 60)
    print("📦 CLONACIÓN DE VOZ EN BATCH CON QWEN3-TTS")
    print("=" * 60)
    print("Genera múltiples audios con la misma voz clonada\n")


def select_model():
    """Permite seleccionar el modelo"""
    print("📦 SELECCIÓN DE MODELO:")
    print("-" * 60)
    for key, model in MODELS.items():
        print(f"  {key}. {model['description']} - Tamaño: {model['size']}")

    choice = input("\nElige el modelo [1-2] (1): ").strip() or "1"

    if choice not in MODELS:
        print("⚠️  Usando modelo por defecto (1)")
        choice = "1"

    selected = MODELS[choice]
    print(f"✅ Seleccionado: {selected['description']}\n")
    return selected["name"]


def validate_audio_file(file_path):
    """Valida el archivo de audio"""
    path = Path(file_path)

    if not path.exists():
        print(f"❌ El archivo no existe: {file_path}")
        return False

    if path.suffix.lower() not in AUDIO_FORMATS:
        print(f"❌ Formato no soportado: {path.suffix}")
        print(f"   Formatos válidos: {', '.join(AUDIO_FORMATS)}")
        return False

    return True


def get_audio_reference():
    """Solicita y valida el audio de referencia"""
    print("📁 AUDIO DE REFERENCIA:")
    print("-" * 60)
    print("Este audio se usará para todos los textos del batch")
    print()

    while True:
        ref_audio_path = input("Ruta al archivo: ").strip().strip('"').strip("'")

        if not ref_audio_path:
            print("❌ Debes proporcionar una ruta")
            continue

        ref_audio_path = os.path.expanduser(ref_audio_path)
        ref_audio_path = os.path.abspath(ref_audio_path)

        if validate_audio_file(ref_audio_path):
            return ref_audio_path

        retry = input("\n¿Intentar otro archivo? (s/n): ").strip().lower()
        if retry != 's':
            sys.exit(1)


def get_transcription():
    """Solicita la transcripción"""
    print("\n📝 TRANSCRIPCIÓN DEL AUDIO:")
    print("-" * 60)
    ref_text = input("Transcripción exacta: ").strip()

    if not ref_text:
        print("❌ Debes proporcionar la transcripción")
        sys.exit(1)

    return ref_text


def get_language():
    """Solicita el idioma"""
    print("\n🌍 IDIOMA:")
    print("-" * 60)
    print("Idiomas: " + ", ".join(LANGUAGES))
    language = input("\nIdioma (Spanish): ").strip() or "Spanish"

    if language not in LANGUAGES:
        matches = [l for l in LANGUAGES if language.lower() in l.lower()]
        if matches:
            language = matches[0]
            print(f"✅ Usando: {language}")
        else:
            print("⚠️  Usando 'Spanish' por defecto")
            language = "Spanish"

    return language


def get_texts_from_input():
    """Recolecta textos mediante entrada interactiva"""
    print("\n💬 TEXTOS A SINTETIZAR:")
    print("-" * 60)
    print("Escribe cada texto y presiona ENTER")
    print("Deja una línea vacía para terminar\n")

    texts = []
    i = 1
    while True:
        text = input(f"{i:2d}. ").strip()
        if not text:
            break
        texts.append(text)
        i += 1

    return texts


def get_texts_from_file():
    """Lee textos desde un archivo"""
    print("\n📄 CARGAR TEXTOS DESDE ARCHIVO:")
    print("-" * 60)
    file_path = input("Ruta al archivo de texto: ").strip().strip('"').strip("'")

    if not os.path.exists(file_path):
        print(f"❌ El archivo no existe: {file_path}")
        return []

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            texts = [line.strip() for line in f if line.strip()]

        print(f"✅ {len(texts)} textos cargados desde el archivo")
        return texts

    except Exception as e:
        print(f"❌ Error al leer el archivo: {e}")
        return []


def get_texts():
    """Obtiene los textos a sintetizar"""
    print("\n📝 MÉTODO DE ENTRADA:")
    print("-" * 60)
    print("  1. Escribir textos manualmente")
    print("  2. Cargar desde archivo de texto")

    choice = input("\nElige método [1-2] (1): ").strip() or "1"

    if choice == "2":
        texts = get_texts_from_file()
        if not texts:
            print("\n⚠️  Cambiando a entrada manual...")
            texts = get_texts_from_input()
    else:
        texts = get_texts_from_input()

    if not texts:
        print("❌ Error: Debes proporcionar al menos un texto")
        sys.exit(1)

    print(f"\n📊 Total de textos: {len(texts)}")
    return texts


def create_output_directory():
    """Crea directorio para los archivos de salida"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = f"batch_output_{timestamp}"

    os.makedirs(output_dir, exist_ok=True)
    print(f"\n📁 Directorio de salida: {output_dir}/")
    return output_dir


def main():
    """Función principal"""
    print_header()

    # Paso 1: Seleccionar modelo
    model_name = select_model()

    # Paso 2: Obtener audio de referencia
    ref_audio_path = get_audio_reference()

    # Paso 3: Obtener transcripción
    ref_text = get_transcription()

    # Paso 4: Seleccionar idioma
    language = get_language()

    # Paso 5: Obtener textos a sintetizar
    texts = get_texts()

    # Paso 6: Cargar modelo
    print("\n🔄 CARGANDO MODELO...")
    print("-" * 60)

    try:
        model = Qwen3TTSModel.from_pretrained(
            model_name,
            device_map="auto",
            dtype=torch.bfloat16,
        )
        print("✅ Modelo cargado!\n")

    except Exception as e:
        print(f"❌ Error al cargar el modelo: {e}")
        sys.exit(1)

    # Paso 7: Crear prompt de voz reutilizable
    print("🔧 CREANDO PROMPT DE VOZ REUTILIZABLE...")
    print("-" * 60)
    print("Esto optimiza el procesamiento batch\n")

    try:
        voice_clone_prompt = model.create_voice_clone_prompt(
            ref_audio=ref_audio_path,
            ref_text=ref_text,
            x_vector_only_mode=False,
        )
        print("✅ Prompt creado!\n")

    except Exception as e:
        print(f"❌ Error al crear prompt: {e}")
        sys.exit(1)

    # Paso 8: Generar audios
    print(f"🎵 GENERANDO {len(texts)} AUDIOS...")
    print("-" * 60)

    try:
        languages = [language] * len(texts)

        wavs, sr = model.generate_voice_clone(
            text=texts,
            language=languages,
            voice_clone_prompt=voice_clone_prompt,
        )

        # Crear directorio de salida
        output_dir = create_output_directory()

        # Guardar resultados
        print("\n✅ AUDIOS GENERADOS:")
        print("=" * 60)

        total_duration = 0
        total_size = 0

        for i, (wav, text) in enumerate(zip(wavs, texts), 1):
            output_path = os.path.join(output_dir, f"audio_{i:03d}.wav")
            sf.write(output_path, wav, sr)

            duration = len(wav) / sr
            file_size = os.path.getsize(output_path) / (1024 * 1024)  # MB

            total_duration += duration
            total_size += file_size

            preview = text[:50] + "..." if len(text) > 50 else text
            print(f"{i:3d}. {os.path.basename(output_path)} ({duration:.1f}s) - '{preview}'")

        # Resumen
        print("\n" + "=" * 60)
        print("📊 RESUMEN:")
        print("-" * 60)
        print(f"✅ Archivos generados: {len(texts)}")
        print(f"⏱️  Duración total: {total_duration:.2f} segundos")
        print(f"💾 Tamaño total: {total_size:.2f} MB")
        print(f"📊 Calidad: {sr} Hz")
        print(f"📁 Ubicación: {output_dir}/")
        print("=" * 60)
        print("\n🎧 Reproduce los archivos para escuchar tus audios!\n")

    except Exception as e:
        print(f"\n❌ Error al generar audios: {e}")
        print("\n💡 Consejos:")
        print("   • Verifica la transcripción del audio de referencia")
        print("   • Asegúrate de tener suficiente memoria RAM")
        print("   • Reduce el número de textos si tienes problemas")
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
