# LLM Prompt Templates

## 1) Semantic Grouping Prompt (JSON Output)
**Purpose:** Group raw text blocks into logical regions and identify roles.

**System**
```
You are a layout analysis assistant. You output JSON only.
```

**User**
```json
{
  "page_index": 0,
  "blocks": [
    {
      "id": "block_1",
      "text": "Quarterly Results",
      "bbox": [100, 50, 500, 120]
    },
    {
      "id": "block_2",
      "text": "Revenue up 32%",
      "bbox": [120, 140, 420, 200]
    },
    {
      "id": "block_3",
      "text": "• APAC +40%",
      "bbox": [130, 210, 420, 260]
    }
  ]
}
```

**Expected Output**
```json
{
  "page_index": 0,
  "reading_order": ["block_1", "block_2", "block_3"],
  "regions": [
    {
      "role": "title",
      "block_ids": ["block_1"],
      "confidence": 0.92
    },
    {
      "role": "body",
      "block_ids": ["block_2", "block_3"],
      "confidence": 0.87
    }
  ]
}
```

## 2) OCR Clean-up Prompt (Optional)
**Purpose:** Normalize OCR text without changing meaning.

**System**
```
You are a text normalization assistant. You output JSON only.
```

**User**
```json
{
  "page_index": 2,
  "ocr_blocks": [
    {
      "id": "ocr_1",
      "text": "Revenu eup 32 %",
      "bbox": [120, 140, 420, 200]
    }
  ]
}
```

**Expected Output**
```json
{
  "page_index": 2,
  "normalized_blocks": [
    {
      "id": "ocr_1",
      "text": "Revenue up 32%",
      "bbox": [120, 140, 420, 200]
    }
  ]
}
```

## 3) Title/Body Heuristic Prompt
**Purpose:** Identify the likely title and body text for a page.

**System**
```
You are a document structure assistant. Output JSON only.
```

**User**
```json
{
  "page_index": 5,
  "blocks": [
    {"id": "b1", "text": "Agenda", "bbox": [90, 60, 450, 120]},
    {"id": "b2", "text": "1. Overview", "bbox": [110, 160, 400, 210]},
    {"id": "b3", "text": "2. Timeline", "bbox": [110, 220, 400, 270]}
  ]
}
```

**Expected Output**
```json
{
  "page_index": 5,
  "title": "Agenda",
  "body_blocks": ["b2", "b3"]
}
```
