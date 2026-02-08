# 🎤 Clonación de Voz Profesional con Qwen3-TTS

## 📋 Descripción

Este proyecto te permite clonar tu voz de forma profesional usando **Qwen3-TTS**, el modelo más avanzado de Alibaba para síntesis de voz. Solo necesitas **3 segundos de audio** para clonar tu voz con calidad 100%.

## 🌟 Características

- ✅ **Clonación con 3 segundos de audio**
- ✅ **10 idiomas soportados** (Español incluido)
- ✅ **Calidad ultra profesional** (supera a ElevenLabs)
- ✅ **Latencia ultra baja**: 97ms
- ✅ **Código abierto** (Apache 2.0)

## 🚀 Uso Rápido

### 1️⃣ Clonar voz (Script simple)

```bash
# Activar entorno
source venv_qwen/bin/activate

# Ejecutar script
python3 clonar_voz.py
```

**Pasos:**
1. Proporciona la ruta a tu audio de referencia (3+ segundos)
2. Escribe la transcripción exacta del audio
3. Selecciona el idioma (Spanish por defecto)
4. Escribe el texto que quieres sintetizar
5. ¡Listo! El audio se guardará como `voz_clonada_output.wav`

### 2️⃣ Clonar voz en BATCH (Múltiples textos)

```bash
python3 clonar_voz_batch.py
```

Ideal para generar varios audios con la misma voz clonada.

### 3️⃣ Interfaz Web (UI visual)

```bash
chmod +x demo_web_ui.sh
./demo_web_ui.sh
```

Abre tu navegador en `http://localhost:8000` y usa la interfaz visual para clonar tu voz.

## 📝 Ejemplo de Uso en Python

```python
import torch
import soundfile as sf
from qwen_tts import Qwen3TTSModel

# Cargar modelo
model = Qwen3TTSModel.from_pretrained(
    "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
    device_map="auto",
    dtype=torch.bfloat16,
)

# Clonar voz
wavs, sr = model.generate_voice_clone(
    text="Hola, esta es mi voz clonada con Qwen3-TTS",
    language="Spanish",
    ref_audio="mi_audio_referencia.wav",
    ref_text="Transcripción exacta del audio de referencia",
)

# Guardar resultado
sf.write("output.wav", wavs[0], sr)
```

## 🎯 Consejos para Mejor Calidad

1. **Audio de referencia:**
   - Mínimo 3 segundos (ideal: 5-10 segundos)
   - Calidad alta (sin ruido de fondo)
   - Voz clara y natural
   - Formato: WAV, MP3, FLAC

2. **Transcripción:**
   - Debe ser **exacta** al audio de referencia
   - Incluye puntuación correcta
   - Respeta mayúsculas/minúsculas

3. **Idioma:**
   - Usa el idioma nativo de tu audio de referencia
   - Soportado: Spanish, English, Chinese, Japanese, Korean, German, French, Russian, Portuguese, Italian

## 🔧 Modelos Disponibles

| Modelo | Tamaño | Velocidad | Calidad | Uso |
|--------|--------|-----------|---------|-----|
| **Qwen3-TTS-12Hz-1.7B-Base** | 1.7B | Media | ⭐⭐⭐⭐⭐ | **Recomendado** |
| Qwen3-TTS-12Hz-0.6B-Base | 0.6B | Rápida | ⭐⭐⭐⭐ | Uso rápido |

## 📊 Rendimiento

- **WER (Word Error Rate):** 1.24% en inglés (mejor que ElevenLabs)
- **Similitud de voz:** 0.789 (supera a MiniMax)
- **Latencia:** 97ms (streaming en tiempo real)

## 🆚 Comparación con Competidores

| Sistema | Calidad | Latencia | Precio |
|---------|---------|----------|--------|
| **Qwen3-TTS** | ⭐⭐⭐⭐⭐ | 97ms | **GRATIS** |
| ElevenLabs | ⭐⭐⭐⭐ | ~150ms | $$$$ |
| MiniMax | ⭐⭐⭐ | ~200ms | $$$ |

## 📚 Recursos Adicionales

- **GitHub:** https://github.com/QwenLM/Qwen3-TTS
- **Paper:** https://arxiv.org/abs/2601.15621
- **HuggingFace:** https://huggingface.co/collections/Qwen/qwen3-tts
- **Demo Online:** https://huggingface.co/spaces/Qwen/Qwen3-TTS

## ⚠️ Requisitos del Sistema

- **RAM:** Mínimo 8GB (recomendado 16GB)
- **GPU:** Opcional pero recomendado (CUDA compatible)
- **CPU:** Funciona en CPU (más lento)
- **Almacenamiento:** ~5GB para el modelo

## 🐛 Solución de Problemas

**Error: Out of memory**
```bash
# Usar modelo más pequeño
MODEL_NAME = "Qwen/Qwen3-TTS-12Hz-0.6B-Base"
```

**Error: Audio no se genera**
- Verifica que la transcripción sea exacta
- Asegúrate de que el archivo de audio existe
- Prueba con un audio más largo (5-10 segundos)

## 📄 Licencia

Apache 2.0 - Uso libre para proyectos comerciales y personales

## 🙏 Créditos

Desarrollado por el equipo Qwen de Alibaba Cloud
