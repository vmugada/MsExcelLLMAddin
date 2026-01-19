# Data Schema: PDF → PPT Conversion Pipeline

This schema describes the in-memory payloads exchanged between pipeline stages.

## 1) Ingest Manifest
```json
{
  "job_id": "string",
  "source_path": "string",
  "page_count": 0,
  "pdf_type": "text|image|mixed"
}
```

## 2) Page Raster (image-based PDFs)
```json
{
  "page_index": 0,
  "image_path": "string",
  "dpi": 300,
  "width_px": 2550,
  "height_px": 3300
}
```

## 3) Raw Block Extraction
```json
{
  "page_index": 0,
  "blocks": [
    {
      "id": "string",
      "type": "text|image|shape",
      "text": "string",
      "bbox": [0, 0, 0, 0],
      "page_width": 0,
      "page_height": 0,
      "font": {
        "name": "string",
        "size": 0,
        "color": "#000000"
      }
    }
  ]
}
```

## 4) OCR Output
```json
{
  "page_index": 0,
  "ocr_blocks": [
    {
      "id": "string",
      "text": "string",
      "bbox": [0, 0, 0, 0],
      "confidence": 0.0
    }
  ]
}
```

## 5) Semantic Grouping (LLM Output)
```json
{
  "page_index": 0,
  "reading_order": ["block_1", "block_2"],
  "regions": [
    {
      "role": "title|subtitle|body|caption|footer|list",
      "block_ids": ["block_1", "block_2"],
      "confidence": 0.0
    }
  ]
}
```

## 6) Layout Mapping (Normalized Slide Objects)
```json
{
  "page_index": 0,
  "slide_size": {
    "width_in": 13.333,
    "height_in": 7.5
  },
  "objects": [
    {
      "type": "text|image",
      "text": "string",
      "bbox_in": [0.0, 0.0, 0.0, 0.0],
      "style": {
        "font_name": "string",
        "font_size": 0,
        "color": "#000000",
        "bold": false,
        "italic": false,
        "align": "left|center|right"
      }
    }
  ]
}
```

## 7) Output Manifest
```json
{
  "job_id": "string",
  "output_path": "string",
  "slide_count": 0
}
```
