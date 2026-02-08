#!/usr/bin/env python3
"""
PRUEBA RÁPIDA DE CLONACIÓN DE VOZ
Este script usa un audio de ejemplo de internet para que veas el sistema funcionando.
"""

import torch
import soundfile as sf
from qwen_tts import Qwen3TTSModel
import sys

print("\n" + "=" * 60)
print("🧪 PRUEBA RÁPIDA DE CLONACIÓN DE VOZ")
print("=" * 60)
print("\nEste ejemplo usa audio de referencia de internet")
print("para que veas el sistema funcionando sin necesidad de")
print("tener tu propio audio primero.\n")

# Audio de ejemplo de internet
ref_audio = "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/clone.wav"
ref_text = "Okay. Yeah. I resent you. I love you. I respect you. But you know what? You blew it! And thanks to you."

print("📁 Audio de referencia: Ejemplo de internet")
print(f"📝 Transcripción: \"{ref_text[:50]}...\"")
print(f"🌍 Idioma: English\n")

# Texto a sintetizar
text = "Hello! This is a quick test of voice cloning with Qwen3-TTS. The quality is amazing and the system works perfectly!"

print(f"💬 Texto a generar:")
print(f"   \"{text}\"\n")

print("🔄 Cargando modelo Qwen3-TTS...")
print("   (Esto puede tardar 1-2 minutos)\n")

try:
    # Cargar modelo (usa el más rápido para la prueba)
    model = Qwen3TTSModel.from_pretrained(
        "Qwen/Qwen3-TTS-12Hz-0.6B-Base",  # Modelo más rápido para prueba
        device_map="auto",
        dtype=torch.bfloat16,
    )

    print("✅ Modelo cargado!\n")
    print("🎵 Generando audio con voz clonada...\n")

    # Generar audio
    wavs, sr = model.generate_voice_clone(
        text=text,
        language="English",
        ref_audio=ref_audio,
        ref_text=ref_text,
    )

    # Guardar
    output = "prueba_voz_clonada.wav"
    sf.write(output, wavs[0], sr)

    duration = len(wavs[0]) / sr

    print("\n" + "=" * 60)
    print("✅ ¡ÉXITO! PRUEBA COMPLETADA")
    print("=" * 60)
    print(f"\n📂 Archivo guardado: {output}")
    print(f"📊 Calidad: {sr} Hz")
    print(f"⏱️  Duración: {duration:.2f} segundos")
    print("\n🎧 Reproduce el archivo para escuchar el resultado!")
    print("\n" + "=" * 60)
    print("💡 SIGUIENTE PASO:")
    print("   Ahora usa ./iniciar_clonar_voz.sh con tu propio audio")
    print("=" * 60 + "\n")

except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\n💡 Posibles causas:")
    print("   • No hay conexión a internet (para audio de ejemplo)")
    print("   • El modelo está descargándose")
    print("   • Memoria RAM insuficiente")
    sys.exit(1)
