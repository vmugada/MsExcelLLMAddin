from __future__ import annotations

from dataclasses import dataclass

from pdf2ppt_local_llm.schemas import OCRPage


@dataclass
class OCRConfig:
    ocr_model: str = "deepseek-ocr"
    base_url: str = "http://localhost:11434"


class OCRClient:
    def __init__(self, config: OCRConfig) -> None:
        self.config = config

    def run_ocr(self, image_path: str) -> OCRPage:
        raise NotImplementedError("Implement OCR request and bbox parsing.")
