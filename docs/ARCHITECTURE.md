# Local LLM PDF → PPT Converter Architecture

## Goals
- Convert each PDF page into an editable PowerPoint slide.
- Preserve text and images with layout fidelity.
- Run fully local with optional LLM assistance for OCR and semantic parsing.

## High-Level Architecture
```
Frontend (Upload/Status/Download)
        │
        ▼
API Layer (FastAPI/Go/Node)
        │
        ▼
Conversion Orchestrator (sync/async worker)
        │
        ▼
Conversion Pipeline
  1) PDF Ingest & Type Detection
  2) OCR + Layout Extraction
  3) LLM Semantic Grouping
  4) Layout Mapping
  5) PPTX Generation
        │
        ▼
Storage (temp + output)
```

## Pipeline Details
### 1) PDF Ingest & Type Detection
- Detect if PDF is text-based or image-based.
- If text-based: extract text blocks + coordinates.
- If image-based: render pages to images and OCR.

### 2) OCR + Layout Extraction
- Use PyMuPDF/pdfplumber to extract text blocks and images with bounding boxes.
- For scanned PDFs, run OCR to get text + bounding boxes.
- Optional: Use an OCR-focused local LLM to enhance text content.

### 3) LLM Semantic Grouping
- Use a local LLM to group blocks into logical regions.
- Identify title, subtitle, body, bullets, captions, etc.
- Produce normalized blocks with reading order hints.

### 4) Layout Mapping
- Normalize PDF coordinates to slide dimensions.
- Decide layout strategy:
  - Direct mapping using bounding boxes.
  - Template mapping (title/body) if semantic grouping is strong.

### 5) PPTX Generation
- Generate slides with python-pptx.
- Add text boxes and images at mapped positions.
- Apply basic font defaults and fallbacks.

## Local LLM Integration
- OCR LLM (e.g., deepseek-ocr via Ollama) for scanned pages.
- Small parsing LLM for block grouping and semantic labeling.
- Use JSON schema outputs for stability.

## Non-Goals (MVP)
- Perfect reconstruction of complex vector graphics.
- Fully editable tables/charts.
- Font fidelity beyond reasonable defaults.
