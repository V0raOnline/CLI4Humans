# MemorIA v1.0

> Toolkit integral en Python para transformar exportaciones de conversaciones de ChatGPT en vaults estructurados y analizables de Obsidian

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## 🧠 Descripción

**MemorIA** convierte los exports caóticos de ChatGPT en vaults navegables de Obsidian para el análisis sistemático de conversaciones con LLMs.

Construido por una investigadora que gestiona más de 20GB de interacciones documentadas con IA, MemorIA proporciona herramientas probadas en producción para:

- Procesar exports complejos en JSON/HTML
- Extraer y deduplicar imágenes
- Humanizar bloques técnicos (tool calls, metadata)
- Generar índices navegables de conversaciones

**Probado en producción. Open source.**

---

## ✨ Características principales

- 🔄 **Parsing robusto** - Maneja exports ZIP, JSON y HTML con soporte para estructuras anidadas
- 🖼️ **Extracción de imágenes** - Deduplicación basada en SHA256 con enlazado automático
- 🧹 **Capa de humanización** - Convierte bloques técnicos de herramientas en narrativas legibles
- 📊 **Indexado automático** - Genera navegación basada en andamiajes y proyectos
- 3️⃣ **Tres vistas de vault** - RAW (forense), MERGED (canónico), REVERSE (cronología invertida)
- 🎯 **Orquestación por fases** - CLI4Humans te guía a través del pipeline completo

---

## 🚀 Inicio rápido

### Requisitos

- Python 3.9+
- Obsidian

### Instalación

```bash
pip install beautifulsoup4 lxml rich pyyaml
```

### Uso básico

```bash
python CLI4HumansV1.py
```

Sigue el menú por fases para:

1. Extraer y crear vaults (RAW + MERGED)
2. Humanizar bloques técnicos
3. Generar índices de navegación
4. Crear vista invertida (REVERSE)

---

## 📦 Arquitectura

**CLI4Humans** orquesta un pipeline modular:

### Fase 1: Comando de Extracción

- `batch_sequencer.py` - Orquestador maestro
- `split_chatgpt_export.py` - Parsing de exports y creación de notas
- `vault_cleaner.py` - Deduplicación y fusión
- `extract_images_from_zips_dedup.py` - Creación de banco de imágenes
- `ImageLinkInjector.py` - Reconstrucción de enlaces

### Fase 2: Escuadrón de Limpieza

- `RoleBlockExtractor.py` - Humanización de bloques tool
- `RenderTetherQuotes.py` - Renderizado de referencias a archivos
- `CleanImageToolBlocks.py` - Limpieza de metadatos
- `TidyBlankLines.py` - Normalización cosmética

### Fase 3: Cartógrafos de Élite

- `scaffolding_index.py` - Indexado de archivos de contexto
- `tree_index.py` - Navegación basada en proyectos

### Fase 4: Vistas Derivadas

- `vault_reverse_view.py` - Generación de cronología invertida

---

## 📚 Documentación

- **[Guía de Inicio Rápido](./docs/CLI4Humans_Guide.pdf)** - Setup y uso básico
- **[The Crew](./docs/THE_CREW.pdf)** - Explicación detallada de scripts
- **[README CLI4Humans](./docs/CLI4Humans_README.md)** - Guía de orquestación por fases

---

## 🎯 Caso de uso

**Análisis sistemático de comportamientos emergentes en interacción humano-IA sostenida.**

MemorIA permite a investigadores:

- Procesar datasets conversacionales a gran escala (1GB+)
- Rastrear patrones de comportamiento a través de interacciones extendidas
- Analizar andamiajes conversacionales y dependencias de contexto
- Generar datos estructurados para investigación en interpretabilidad

Construido como infraestructura de investigación para análisis de AI safety.

---

## 📋 Estado del proyecto

**v1.0** - Release estable con funcionalidad core

### Qué incluye

✅ Pipeline completo: extracción → limpieza → indexado  
✅ Orquestación CLI por fases  
✅ Manejo robusto de errores y logging  
✅ Tres vistas de vault (RAW/MERGED/REVERSE)

### Próximamente (v1.1+)

- Reorganización de vault basada en proyectos
- Editor interactivo de configuración
- Sistema de etiquetado inteligente
- Sincronización de índices de tags

Ver [Roadmap](./docs/CLI4Humans_Guide.pdf#page=9) para detalles.

---

## ⚙️ Configuración

Edita `memoria_config.yaml` (copia desde `memoria_config.yaml.example`) para definir:

- Ubicación del vault base
- Directorio de exports
- Mapeos de proyectos (gizmo_map.json)
- Mapeos de tags (sample_tag_map.json)

---

## 🧾 Logging

Todas las operaciones crean logs detallados en:

```
logs/memoria_YYYYMMDD_HHMM.log
```

Incluye comandos ejecutados, tiempos, errores y decisiones del usuario.

---

## 🌍 Idioma y localización

**Estado actual:** v1.0 se enfoca en la comunidad investigadora de habla hispana

- **Documentación core** (README principal, specs técnicas) → Inglés
- **Guías de usuario** (CLI4Humans, THE CREW) → Español
- **Interfaz CLI y mensajes** → Español
- **Comentarios en código** → Mixto (español con secciones críticas documentadas)

**Justificación:** MemorIA fue desarrollado para servir a investigadores hispanohablantes que analizan conversaciones con LLMs. Esta primera release prioriza esa comunidad mientras mantiene accesibilidad en inglés a través del README principal.

**Roadmap:** Internacionalización progresiva en releases futuras (v1.1+). Contribuciones bienvenidas.

Para documentación completa en inglés, ver [README.md](./README.md).

---

## 📜 Licencia

Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International

---

## 👤 Autora

**V0ra** - Investigación Independiente en AI Safety

Identidad de investigación para el estudio sistemático de comportamientos emergentes en interacción humano-IA.

GitHub: [github.com/V0raOnline/MemorIA](https://github.com/V0raOnline/MemorIA)

---

## 🙏 Agradecimientos

Construido para la comunidad de investigación en AI safety. Si estás analizando conversaciones con LLMs de forma sistemática, este toolkit puede ahorrarte meses de trabajo en infraestructura.

---

**¿Preguntas?** Abre un issue o consulta la documentación.

**¿Listo para vaults?** ✶▞▚▞✶
