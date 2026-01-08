# MemorIA v1.0

> Comprehensive Python toolkit for transforming ChatGPT conversation exports into structured, analyzable Obsidian vaults

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## 🧠 Overview

**MemorIA** converts chaotic ChatGPT export files into clean, navigable Obsidian vaults for systematic analysis of LLM conversations.

Built by a researcher managing 20GB+ of documented AI interactions, MemorIA provides production-tested tools for:

- Processing complex JSON/HTML exports
- Extracting and deduplicating images
- Humanizing technical blocks (tool calls, metadata)
- Generating navigable conversation indexes

**Tested in production. Open source.**

---

## ✨ Key Features

- 🔄 **Robust parsing** - Handles ZIP, JSON, and HTML exports with nested structure support
- 🖼️ **Image extraction** - SHA256-based deduplication with automatic linking
- 🧹 **Humanization layer** - Converts technical tool blocks into readable narratives
- 📊 **Automatic indexing** - Generates scaffolding and project-based navigation
- 3️⃣ **Three vault views** - RAW (forensic), MERGED (canonical), REVERSE (inverted chronology)
- 🎯 **Phase-based orchestration** - CLI4Humans guides you through the complete pipeline

---

## 🚀 Quick Start

### Requirements

- Python 3.9+
- Obsidian

### Installation

```bash
pip install beautifulsoup4 lxml rich pyyaml
```

### Basic Usage

```bash
python CLI4HumansV1.py
```

Follow the phase-based menu to:

1. Extract & create vaults (RAW + MERGED)
2. Humanize technical blocks
3. Generate navigation indexes
4. Create inverted view (REVERSE)

---

## 📦 Architecture

**CLI4Humans** orchestrates a modular pipeline:

### Phase 1: Extraction Command

- `batch_sequencer.py` - Master orchestrator
- `split_chatgpt_export.py` - Export parsing & note creation
- `vault_cleaner.py` - Deduplication & merging
- `extract_images_from_zips_dedup.py` - Image bank creation
- `ImageLinkInjector.py` - Link reconstruction

### Phase 2: Cleaning Squad

- `RoleBlockExtractor.py` - Tool block humanization
- `RenderTetherQuotes.py` - File reference rendering
- `CleanImageToolBlocks.py` - Metadata cleanup
- `TidyBlankLines.py` - Cosmetic normalization

### Phase 3: Elite Cartographers

- `scaffolding_index.py` - Context file indexing
- `tree_index.py` - Project-based navigation

### Phase 4: Derived Views

- `vault_reverse_view.py` - Inverted chronology generation

---

## 📚 Documentation

- **[Quick Start Guide](./docs/CLI4Humans_Guide.pdf)** - Setup & basic usage
- **[The Crew](./docs/THE_CREW.pdf)** - Detailed script explanations
- **[CLI4Humans README](./docs/CLI4Humans_README.md)** - Phase orchestration guide

*Note: User guides are currently in Spanish. English translation in progress.*

---

## 🎯 Use Case

**Systematic analysis of emergent behaviors in sustained human-AI interaction.**

MemorIA enables researchers to:

- Process large-scale conversational datasets (1GB+)
- Track behavioral patterns across extended interactions
- Analyze conversation scaffolding and context dependencies
- Generate structured data for interpretability research

Built as research infrastructure for AI safety analysis.

---

## 📋 Project Status

**v1.0** - Stable release with core functionality

### What's Included

✅ Complete extraction → cleaning → indexing pipeline  
✅ Phase-based CLI orchestration  
✅ Robust error handling & logging  
✅ Three vault views (RAW/MERGED/REVERSE)

### What's Next (v1.1+)

- Project-based vault reorganization
- Interactive config editor
- Intelligent tagging system
- Tag index synchronization

See [Roadmap](./docs/CLI4Humans_Guide.pdf#page=9) for details.

---

## ⚙️ Configuration

Edit `memoria_config.yaml` (copy from `memoria_config.yaml.example`) to set:

- Base vault location
- Exports directory
- Project mappings (gizmo_map.json)
- Tag mappings (sample_tag_map.json)

---

## 🧾 Logging

All operations create detailed logs in:

```
logs/memoria_YYYYMMDD_HHMM.log
```

Includes commands executed, timings, errors, and user decisions.

---

## 🌍 Language & Localization

**Current Status:** v1.0 focuses on Spanish-speaking research community

- **Core documentation** (README.md, architecture overview) → English
- **User guides** (CLI4Humans, THE CREW) → Spanish
- **CLI interface & messages** → Spanish
- **Code comments** → Mixed (Spanish with critical sections documented)

**Rationale:** MemorIA was developed to serve Spanish-speaking researchers analyzing LLM conversations. This first release prioritizes that community while maintaining English accessibility through this README.

**Roadmap:** Progressive internationalization in future releases (v1.1+). Contributions welcome.

For full documentation in Spanish, see [README_ES.md](./README_ES.md).

---

## 📜 License

Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International

---

## 👤 Author

**V0ra** - Independent AI Safety Research

Research identity for systematic investigation of emergent behaviors in human-AI interaction.

GitHub: [github.com/V0raOnline/MemorIA](https://github.com/V0raOnline/MemorIA)

---

## 🙏 Acknowledgments

Built for the AI safety research community. If you're analyzing LLM conversations systematically, this toolkit might save you months of infrastructure work.

---

**Questions?** Open an issue or check the documentation.

**Ready to vault?** ✶▞▚▞✶
