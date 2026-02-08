#!/usr/bin/env python3
"""
🎤 INTERFAZ WEB PARA CLONACIÓN DE VOZ
Aplicación Flask para clonar voces de forma profesional
"""

from flask import Flask, render_template, request, send_file, jsonify, session
import torch
import soundfile as sf
from qwen_tts import Qwen3TTSModel
import os
import uuid
from pathlib import Path
from datetime import datetime
import tempfile
import shutil
import librosa
import numpy as np
import whisper

app = Flask(__name__)
app.secret_key = 'clonar-voz-qwen3-tts-secret-key-2026'

# Directorios
UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Configuración
MODELS = {
    "1.7B": {
        "name": "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
        "description": "Alta Calidad (Recomendado)",
        "size": "~3.5GB"
    },
    "0.6B": {
        "name": "Qwen/Qwen3-TTS-12Hz-0.6B-Base",
        "description": "Rápido",
        "size": "~1.2GB"
    }
}

LANGUAGES = [
    "Spanish", "English", "Chinese", "Japanese", "Korean",
    "German", "French", "Russian", "Portuguese", "Italian"
]

AUDIO_FORMATS = ['.wav', '.mp3', '.flac', '.ogg', '.m4a', '.opus', '.webm', '.aac', '.3gp', '.amr']

# Caché de modelos
model_cache = {}
whisper_model = None


def get_model(model_key):
    """Carga o retorna el modelo en caché"""
    if model_key not in model_cache:
        print(f"🔄 Cargando modelo {model_key}...")
        model_name = MODELS[model_key]["name"]

        # Detectar dispositivo disponible (GPU Mac, CUDA, o CPU)
        if torch.backends.mps.is_available():
            device = "mps"  # GPU de Mac (Apple Silicon)
            print("🚀 Usando GPU de Mac (MPS) - Generación RÁPIDA")
        elif torch.cuda.is_available():
            device = "cuda"  # GPU NVIDIA
            print("🚀 Usando GPU NVIDIA (CUDA) - Generación RÁPIDA")
        else:
            device = "cpu"   # CPU (lento)
            print("⚠️  Usando CPU - Generación LENTA (5-10 min)")

        model_cache[model_key] = Qwen3TTSModel.from_pretrained(
            model_name,
            device_map=device if device != "mps" else "auto",
            dtype=torch.bfloat16 if device != "cpu" else torch.float32,
        )

        # Si es MPS, mover manualmente el modelo
        if device == "mps":
            try:
                model_cache[model_key].to("mps")
                print("✅ Modelo movido a GPU MPS")
            except Exception as e:
                print(f"⚠️  No se pudo usar MPS, usando CPU: {e}")

        print(f"✅ Modelo {model_key} cargado en {device.upper()}!")
    return model_cache[model_key]


def cleanup_old_files():
    """Limpia archivos antiguos (más de 1 hora)"""
    try:
        now = datetime.now().timestamp()
        for folder in [UPLOAD_FOLDER, OUTPUT_FOLDER]:
            for file in os.listdir(folder):
                file_path = os.path.join(folder, file)
                if os.path.isfile(file_path):
                    if now - os.path.getmtime(file_path) > 3600:  # 1 hora
                        os.remove(file_path)
    except Exception as e:
        print(f"⚠️  Error en limpieza: {e}")


@app.route('/')
def index():
    """Página principal"""
    cleanup_old_files()
    return render_template('index.html',
                         models=MODELS,
                         languages=LANGUAGES)


@app.route('/clone', methods=['POST'])
def clone_voice():
    """Endpoint para clonar la voz"""
    try:
        # Validar datos del formulario
        if 'audio_file' not in request.files:
            return jsonify({'error': 'No se proporcionó archivo de audio'}), 400

        audio_file = request.files['audio_file']
        if audio_file.filename == '':
            return jsonify({'error': 'No se seleccionó archivo'}), 400

        # Validar formato de audio
        file_ext = Path(audio_file.filename).suffix.lower()
        if file_ext not in AUDIO_FORMATS:
            return jsonify({'error': f'Formato no soportado. Use: {", ".join(AUDIO_FORMATS)}'}), 400

        # Obtener parámetros
        ref_text = request.form.get('ref_text', '').strip()
        text_to_speak = request.form.get('text_to_speak', '').strip()
        language = request.form.get('language', 'Spanish')
        model_key = request.form.get('model', '1.7B')

        # Validaciones
        if not ref_text:
            return jsonify({'error': 'Debe proporcionar la transcripción del audio'}), 400

        if not text_to_speak:
            return jsonify({'error': 'Debe proporcionar el texto a sintetizar'}), 400

        if len(ref_text) < 10:
            return jsonify({'error': 'La transcripción es muy corta'}), 400

        if language not in LANGUAGES:
            return jsonify({'error': f'Idioma no soportado: {language}'}), 400

        if model_key not in MODELS:
            return jsonify({'error': f'Modelo no válido: {model_key}'}), 400

        # Guardar archivo de audio temporal
        unique_id = str(uuid.uuid4())
        audio_filename = f"{unique_id}{file_ext}"
        audio_path = os.path.join(UPLOAD_FOLDER, audio_filename)
        audio_file.save(audio_path)

        # Validar tamaño del audio
        file_size = os.path.getsize(audio_path) / (1024 * 1024)  # MB
        if file_size > 100:
            os.remove(audio_path)
            return jsonify({'error': f'Archivo muy grande ({file_size:.2f}MB). Máximo 100MB'}), 400

        # Validar y procesar el audio
        try:
            # Cargar audio y obtener duración
            audio_data, sample_rate = librosa.load(audio_path, sr=None, mono=True)
            duration = len(audio_data) / sample_rate

            # Validar duración (ÓPTIMO: 10-15 segundos para máxima similitud)
            if duration < 5.0:
                os.remove(audio_path)
                return jsonify({
                    'error': f'Audio muy corto ({duration:.1f}s). Para máxima similitud, graba al menos 10-15 segundos. Mínimo absoluto: 5 segundos.'
                }), 400

            if duration > 30.0:
                os.remove(audio_path)
                return jsonify({
                    'error': f'Audio muy largo ({duration:.1f}s). Máximo 30 segundos.'
                }), 400

            # Advertencia si el audio es corto (menos de 10 segundos)
            if duration < 10.0:
                print(f"⚠️  ADVERTENCIA: Audio de {duration:.1f}s. Para 99% de similitud, se recomienda 10-15 segundos.")

            # Verificar que el audio no esté vacío o sea silencio
            rms = np.sqrt(np.mean(audio_data**2))
            if rms < 0.001:  # Silencio casi total
                os.remove(audio_path)
                return jsonify({
                    'error': 'El audio parece estar vacío o en silencio. Asegúrate de hablar claramente durante la grabación.'
                }), 400

            # Preprocesamiento mejorado del audio
            # 1. Normalización RMS para mejor consistencia
            rms_target = 0.1  # Nivel RMS objetivo
            current_rms = np.sqrt(np.mean(audio_data**2))
            if current_rms > 0:
                audio_normalized = audio_data * (rms_target / current_rms)
            else:
                audio_normalized = audio_data

            # 2. Limitar picos para evitar clipping
            max_val = np.max(np.abs(audio_normalized))
            if max_val > 0.95:
                audio_normalized = audio_normalized * (0.95 / max_val)

            # 3. Aplicar fade in/out suave para evitar clicks
            fade_samples = int(sample_rate * 0.01)  # 10ms fade
            if len(audio_normalized) > fade_samples * 2:
                # Fade in
                fade_in = np.linspace(0, 1, fade_samples)
                audio_normalized[:fade_samples] *= fade_in
                # Fade out
                fade_out = np.linspace(1, 0, fade_samples)
                audio_normalized[-fade_samples:] *= fade_out

            # Guardar audio procesado como WAV
            processed_path = os.path.join(UPLOAD_FOLDER, f"{unique_id}_processed.wav")
            sf.write(processed_path, audio_normalized, sample_rate)

            # Usar el audio procesado
            os.remove(audio_path)
            audio_path = processed_path

        except Exception as e:
            if os.path.exists(audio_path):
                os.remove(audio_path)
            return jsonify({
                'error': f'Error al procesar el audio: {str(e)}. Intenta con un archivo diferente o graba de nuevo.'
            }), 400

        # Cargar modelo
        try:
            model = get_model(model_key)
        except Exception as e:
            os.remove(audio_path)
            return jsonify({'error': f'Error al cargar modelo: {str(e)}'}), 500

        # Generar audio clonado con parámetros BALANCEADOS (similitud + naturalidad)
        try:
            # IMPORTANTE: Balance perfecto entre fidelidad y naturalidad
            wavs, sr = model.generate_voice_clone(
                text=text_to_speak,
                language=language,
                ref_audio=audio_path,
                ref_text=ref_text,
                # Parámetros optimizados para voz NATURAL y SIMILAR
                temperature=0.6,          # Balance perfecto (0.6 = natural pero fiel)
                top_p=0.9,               # Suficiente diversidad para fluidez
                top_k=50,                # Permite variación natural
                repetition_penalty=1.08, # Evita repeticiones sin forzar
                max_new_tokens=2048,     # Permite textos largos
                do_sample=True,          # Muestreo activado para naturalidad
            )
        except Exception as e:
            os.remove(audio_path)
            error_msg = str(e)

            # Proporcionar mensajes de error más útiles
            if 'probability tensor' in error_msg or 'inf' in error_msg or 'nan' in error_msg:
                return jsonify({
                    'error': 'La transcripción no coincide con el audio. Asegúrate de escribir EXACTAMENTE lo que se dice en el audio, incluyendo puntuación correcta.'
                }), 400
            elif 'out of memory' in error_msg.lower():
                return jsonify({
                    'error': 'Memoria insuficiente. Intenta usar el modelo 0.6B (más pequeño) o cierra otras aplicaciones.'
                }), 500
            else:
                return jsonify({
                    'error': f'Error al generar voz: {error_msg}. Verifica que la transcripción sea exacta.'
                }), 500

        # Post-procesamiento del audio generado para mejor calidad
        generated_audio = wavs[0]

        # Normalización final para calidad óptima
        max_amplitude = np.max(np.abs(generated_audio))
        if max_amplitude > 0:
            # Normalizar a -1dB para evitar distorsión
            target_amplitude = 0.89  # -1dB aproximadamente
            generated_audio = generated_audio * (target_amplitude / max_amplitude)

        # Guardar resultado con calidad máxima
        output_filename = f"{unique_id}_output.wav"
        output_path = os.path.join(OUTPUT_FOLDER, output_filename)
        # Guardar con máxima calidad (subtype='PCM_24' para 24-bit audio)
        sf.write(output_path, generated_audio, sr, subtype='PCM_24')

        # Limpiar archivo de entrada
        os.remove(audio_path)

        # Estadísticas
        duration = len(generated_audio) / sr
        output_size = os.path.getsize(output_path) / (1024 * 1024)  # MB

        return jsonify({
            'success': True,
            'output_file': output_filename,
            'duration': round(duration, 2),
            'sample_rate': sr,
            'file_size': round(output_size, 2),
            'message': '¡Voz clonada exitosamente!'
        })

    except Exception as e:
        return jsonify({'error': f'Error inesperado: {str(e)}'}), 500


@app.route('/download/<filename>')
def download_file(filename):
    """Descarga el archivo generado"""
    try:
        file_path = os.path.join(OUTPUT_FOLDER, filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'Archivo no encontrado'}), 404

        return send_file(
            file_path,
            as_attachment=True,
            download_name=f"voz_clonada_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
        )
    except Exception as e:
        return jsonify({'error': f'Error al descargar: {str(e)}'}), 500


@app.route('/audio/<filename>')
def play_audio(filename):
    """Reproduce el audio en el navegador"""
    try:
        file_path = os.path.join(OUTPUT_FOLDER, filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'Archivo no encontrado'}), 404

        return send_file(file_path, mimetype='audio/wav')
    except Exception as e:
        return jsonify({'error': f'Error: {str(e)}'}), 500


@app.route('/transcribe', methods=['POST'])
def transcribe_audio():
    """Transcribe automáticamente el audio usando Whisper"""
    global whisper_model

    try:
        # Validar que se envió un archivo
        if 'audio_file' not in request.files:
            return jsonify({'error': 'No se proporcionó archivo de audio'}), 400

        audio_file = request.files['audio_file']
        if audio_file.filename == '':
            return jsonify({'error': 'No se seleccionó archivo'}), 400

        # Guardar archivo temporal
        unique_id = str(uuid.uuid4())
        file_ext = Path(audio_file.filename).suffix.lower()
        temp_path = os.path.join(UPLOAD_FOLDER, f"{unique_id}_temp{file_ext}")
        audio_file.save(temp_path)

        # Cargar modelo Whisper (base = rápido y preciso)
        if whisper_model is None:
            print("🔄 Cargando modelo Whisper (primera vez tarda ~1 min)...")
            whisper_model = whisper.load_model("base")
            print("✅ Modelo Whisper cargado!")

        # Transcribir audio
        print(f"🎤 Transcribiendo audio: {audio_file.filename}...")
        result = whisper_model.transcribe(
            temp_path,
            language=None,  # Auto-detecta idioma
            fp16=False,     # Compatibilidad
            verbose=False
        )

        # Limpiar archivo temporal
        os.remove(temp_path)

        transcription = result['text'].strip()
        detected_language = result.get('language', 'unknown')

        print(f"✅ Transcripción completada ({detected_language}): {transcription[:50]}...")

        return jsonify({
            'success': True,
            'transcription': transcription,
            'language': detected_language,
            'message': 'Audio transcrito exitosamente'
        })

    except Exception as e:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        print(f"❌ Error en transcripción: {e}")
        return jsonify({'error': f'Error al transcribir: {str(e)}'}), 500


@app.route('/health')
def health():
    """Endpoint de salud"""
    return jsonify({
        'status': 'ok',
        'models_loaded': list(model_cache.keys()),
        'whisper_loaded': whisper_model is not None,
        'timestamp': datetime.now().isoformat()
    })


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🎤 SERVIDOR DE CLONACIÓN DE VOZ - QWEN3-TTS")
    print("=" * 60)
    print("\n📱 Abre tu navegador en: http://localhost:8080")
    print("🔄 Presiona Ctrl+C para detener el servidor\n")
    print("=" * 60 + "\n")

    # Iniciar servidor
    app.run(
        host='0.0.0.0',
        port=8080,
        debug=True,
        threaded=True
    )
