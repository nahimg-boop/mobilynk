# MOBILYNK · Generador Mensual de 30 Reels Bilingües (Instagram & Facebook)

Este módulo genera automáticamente lotes mensuales de **30 Reels verticales (`1080×1920`, H.264/AAC, 30 fps)** listos para programar en **Meta Business Suite** o **Metricool**, alternando **15 días en Español** y **15 días en Inglés**.

## Qué incluye cada lote
- **30 videos MP4 (`day_01_es_ahorro.mp4` … `day_30_en_coverage.mp4`)**:
  - Estética oficial **MOBILYNK** (modo oscuro ejecutivo, acentos T-Mobile / Verizon / WhatsApp).
  - Diseñados respetando la **zona segura** de Instagram y Facebook Reels (sin textos tapados por botones o descripción).
  - **Voz en off neuronal** en español de EE. UU. (`es-US-AlonsoNeural` / `es-US-PalomaNeural`) e inglés (`en-US-AndrewNeural` / `en-US-AvaNeural`).
  - **Música ambiental corporativa libre de derechos** sintetizada automáticamente (0 reclamos de copyright).
- **`calendar_metricool.csv`**: calendario listo con fechas, horarios, archivos, palabras clave de DM y descripciones.
- **`captions_meta_business_suite.md`**: guía día por día para copiar y pegar en Meta Business Suite.

---

## Cómo generar un lote nuevo cada mes (sin instalar nada)

1. Abre tu repositorio en GitHub → pestaña **Actions**.
2. Selecciona **Generate 30-Day Bilingual Reels Batch** (también corre solo el **día 1 de cada mes**).
3. Toca **Run workflow** (opcionalmente escribe la URL de tu página de Netlify y la fecha de inicio).
4. Cuando termine (~2 minutos), baja al apartado **Artifacts** y descarga **`mobilynk-reels-30days.zip`**.

*(Si prefieres correrlo en tu computadora con Python 3 y `ffmpeg`:)*
```bash
pip install pillow edge-tts
python3 reels/generate_reels.py --days 1-30 --start-date 2026-12-24 --time 11:00 --site-url https://tu-sitio.netlify.app
```

---

## Cómo programar los 30 Reels para que lleven clientes a tu página

### 1. Enlace en la biografía (obligatorio)
- Coloca tu enlace de Netlify en la biografía de **Instagram** y en el botón de sitio web de tu **Página de Facebook**.
- Si quieres enlazar directo a un idioma específico, usa:
  - Español: `https://tu-sitio.netlify.app/?lang=es`
  - Inglés: `https://tu-sitio.netlify.app/?lang=en`

### 2. Programación en lote (elige una opción)
- **Opción A — Meta Business Suite (100% gratis, oficial):**
  1. Entra a [business.facebook.com](https://business.facebook.com) → **Planificador (Planner)** → **Crear Reel**.
  2. Selecciona publicar en **Instagram y Facebook** a la vez.
  3. Sube el archivo `day_XX_...mp4`, pega el texto desde `captions_meta_business_suite.md` y toca **Programar** con la fecha y hora indicadas.
- **Opción B — Metricool (subida más rápida):**
  1. Entra a **Metricool** → **Planificación** → **Autolistas / Importar CSV**.
  2. Usa `calendar_metricool.csv` y adjunta los 30 MP4 (activando Instagram Reels y Facebook Reels).

### 3. Tip de oro: Automatizar Comentario → DM con enlace clicable
Como Instagram no hace clicables los enlaces en el texto del Reel, cada video cierra pidiendo comentar una palabra clave (`AHORRO`, `SAVE`, `COTIZAR`, `QUOTE`, `FACTURA`, `AUDIT`, etc.).
- Con **ManyChat** (plan gratuito hasta 1,000 contactos): crea una automatización *"Cuando alguien comente en cualquier Reel"* con esas palabras clave y configura la respuesta automática por DM enviando un botón directo a tu página de MOBILYNK (`?lang=es` para palabras en español y `?lang=en` para palabras en inglés).
