# 🔧 Solución de Problemas - Clonación de Voz

## ❌ Error: "probability tensor contains either `inf`, `nan` or element < 0"

### 🎯 Causa Principal
Este error ocurre cuando la **transcripción NO coincide exactamente** con el audio de referencia.

### ✅ Solución

1. **Verifica la transcripción:**
   - Debe ser **EXACTAMENTE** lo que se dice en el audio
   - Incluye **puntuación correcta** (puntos, comas, signos de exclamación)
   - Respeta **mayúsculas y minúsculas**
   - No agregues ni quites palabras

2. **Ejemplo INCORRECTO:**
   ```
   Audio dice: "Hola, mi nombre es Juan."
   Transcripción: "hola mi nombre es juan"  ❌ (falta puntuación y mayúsculas)
   ```

3. **Ejemplo CORRECTO:**
   ```
   Audio dice: "Hola, mi nombre es Juan."
   Transcripción: "Hola, mi nombre es Juan."  ✅ (exacta)
   ```

---

## 🎙️ Problemas con la Grabación

### Audio muy corto
**Error:** "Audio muy corto (Xs). Se requieren al menos 3 segundos"

**Solución:**
- Graba durante **mínimo 5-10 segundos**
- Habla de forma continua, no hagas pausas largas
- Ejemplo: "Hola, mi nombre es [tu nombre] y estoy probando el sistema de clonación de voz con Qwen3-TTS"

### Audio en silencio
**Error:** "El audio parece estar vacío o en silencio"

**Solución:**
- Verifica que el micrófono esté funcionando
- Habla más cerca del micrófono
- Aumenta el volumen del micrófono en las configuraciones del sistema
- Prueba con otro micrófono

### No se activa el micrófono
**Problema:** El navegador no pide permiso para usar el micrófono

**Solución:**
1. Verifica que estés usando **localhost** o **HTTPS**
2. Revisa los permisos del navegador:
   - **Chrome:** Configuración → Privacidad → Configuración de sitios → Micrófono
   - **Firefox:** Preferencias → Privacidad → Permisos → Micrófono
   - **Safari:** Preferencias → Sitios web → Micrófono
3. Recarga la página (F5)
4. Prueba con otro navegador

---

## 🔊 Calidad del Audio

### Para mejor calidad:

1. **Ambiente:**
   - Graba en un lugar **silencioso**
   - Evita ruido de fondo (ventiladores, tráfico, etc.)
   - Evita eco (no grabes en baños o habitaciones vacías)

2. **Micrófono:**
   - Distancia ideal: **15-30 cm** de tu boca
   - Habla con **volumen normal**
   - No grites ni susurres

3. **Contenido:**
   - Habla de forma **natural**
   - No fuerces la voz
   - Mantén un **ritmo constante**
   - Evita pausas muy largas

---

## 💾 Problemas con Archivos

### Formato no soportado
**Error:** "Formato no soportado"

**Solución:**
- Usa formatos: **WAV, MP3, FLAC, OGG, M4A**
- Si tienes otro formato, conviértelo a WAV usando:
  - Online: https://cloudconvert.com/
  - Software: Audacity (gratis)

### Archivo muy grande
**Error:** "Archivo muy grande (XMB). Máximo 100MB"

**Solución:**
- Recorta el audio a 5-10 segundos
- Reduce la calidad del audio
- Usa formato WAV en lugar de formatos sin comprimir

---

## 🧠 Problemas con el Modelo

### Memoria insuficiente
**Error:** "Out of memory" o "Memoria insuficiente"

**Solución:**
1. Usa el modelo **0.6B** (más pequeño):
   - En la interfaz web, selecciona "0.6B - Rápido"
2. Cierra otras aplicaciones
3. Reinicia tu computadora

### Modelo tarda mucho en cargar
**Problema:** Primera vez tarda 5-10 minutos

**Explicación:**
- Es **normal** la primera vez
- El modelo se está **descargando** de internet (~3.5GB)
- Las próximas veces será instantáneo (usa caché)

**Solución:**
- Ten paciencia
- Verifica tu conexión a internet
- No cierres el navegador

---

## 🌍 Problemas con Idiomas

### Voz no suena bien
**Problema:** La voz generada no suena natural

**Solución:**
1. Verifica que el **idioma seleccionado** coincida con tu audio de referencia
2. Si grabas en español, selecciona "Spanish"
3. Si grabas en inglés, selecciona "English"
4. No mezcles idiomas en la misma generación

---

## 🔄 Reiniciar el Sistema

Si nada funciona:

1. **Recarga la página** (Ctrl + F5 o Cmd + Shift + R)
2. **Borra caché del navegador**
3. **Reinicia el servidor:**
   ```bash
   pkill -f "python3 app.py"
   ./iniciar_web_flask.sh
   ```

---

## 📊 Consejos para Éxito Garantizado

### ✅ Receta para Éxito:

1. **Graba 5-10 segundos** en ambiente silencioso
2. **Escribe transcripción EXACTA** (con puntuación)
3. **Usa modelo 1.7B** para mejor calidad
4. **Selecciona idioma correcto**
5. **Genera texto corto** la primera vez (1-2 frases)

### 📝 Ejemplo Completo:

**Audio de referencia (graba esto):**
> "Hola, mi nombre es María y estoy probando la clonación de voz con Qwen3-TTS."

**Transcripción (escribe exactamente):**
> Hola, mi nombre es María y estoy probando la clonación de voz con Qwen3-TTS.

**Idioma:**
> Spanish

**Texto a generar:**
> Esta es mi voz clonada. La calidad es excelente y suena muy natural.

**Resultado:**
> ✅ Éxito garantizado

---

## 🆘 Ayuda Adicional

Si el problema persiste:

1. Verifica los **logs del servidor**:
   ```bash
   tail -f /private/tmp/claude-501/-Users-joanrodriguez-voz/tasks/b692293.output
   ```

2. Verifica que el **servidor esté corriendo**:
   ```bash
   curl http://localhost:8080/health
   ```

3. **Prueba con el audio de ejemplo** de internet:
   - En lugar de grabar, descarga un audio de prueba
   - Usa la transcripción exacta proporcionada

---

**¡Con estas instrucciones deberías poder clonar tu voz exitosamente! 🎤✨**
