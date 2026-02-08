#!/usr/bin/env python3
"""
PRUEBA RÁPIDA CON MODELO 1.7B (MEJOR CALIDAD)
"""

import torch
import soundfile as sf
from qwen_tts import Qwen3TTSModel
import sys

print("\n" + "=" * 60)
print("🧪 PRUEBA RÁPIDA - MODELO 1.7B (MEJOR CALIDAD)")
print("=" * 60)
print("\nUsando el modelo de ALTA CALIDAD que ya tienes descargado.\n")

# Audio de ejemplo de internet
ref_audio = "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/clone.wav"
ref_text = "Okay. Yeah. I resent you. I love you. I respect you. But you know what? You blew it! And thanks to you."

print("📁 Audio de referencia: Ejemplo de internet")
print(f"📝 Transcripción: \"{ref_text[:50]}...\"")
print(f"🌍 Idioma: English\n")

# Texto a sintetizar
text = "Hello! This is a high quality voice cloning test with Qwen3-TTS. The 1.7B model provides amazing quality and sounds incredibly natural!"

print(f"💬 Texto a generar:")
print(f"   \"{text}\"\n")

print("🔄 Cargando modelo 1.7B (mejor calidad)...")
print("   Esto tomará 30-60 segundos...\n")

try:
    # Cargar modelo grande
    model = Qwen3TTSModel.from_pretrained(
        "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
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
    output = "prueba_voz_clonada_HQ.wav"
    sf.write(output, wavs[0], sr)

    duration = len(wavs[0]) / sr

    print("\n" + "=" * 60)
    print("✅ ¡ÉXITO! AUDIO DE ALTA CALIDAD GENERADO")
    print("=" * 60)
    print(f"\n📂 Archivo guardado: {output}")
    print(f"📊 Calidad: {sr} Hz")
    print(f"⏱️  Duración: {duration:.2f} segundos")
    print(f"🎯 Modelo: 1.7B (ALTA CALIDAD)")
    print("\n🎧 Reproduce el archivo para escuchar el resultado!")
    print("\n" + "=" * 60)
    print("💡 SIGUIENTE PASO:")
    print("   Ahora usa ./iniciar_clonar_voz.sh con tu propio audio")
    print("=" * 60 + "\n")

except Exception as e:
    print(f"\n❌ Error: {e}")
    sys.exit(1)
