from __future__ import annotations

from dataclasses import dataclass

from pdf2ppt_local_llm.schemas import OCRPage, PageBlocks, SemanticPage, SlideLayout


@dataclass
class ConversionConfig:
    slide_width_in: float = 13.333
    slide_height_in: float = 7.5
    use_llm_grouping: bool = True
    use_ocr_llm_cleanup: bool = True


class ConversionPipeline:
    def __init__(self, config: ConversionConfig) -> None:
        self.config = config

    def extract_blocks(self, pdf_path: str) -> list[PageBlocks]:
        raise NotImplementedError("Implement PDF text/image extraction.")

    def run_ocr(self, pdf_path: str) -> list[OCRPage]:
        raise NotImplementedError("Implement OCR for scanned PDFs.")

    def semantic_grouping(self, pages: list[PageBlocks]) -> list[SemanticPage]:
        raise NotImplementedError("Implement LLM-based semantic grouping.")

    def map_layout(self, pages: list[PageBlocks], semantics: list[SemanticPage]) -> list[SlideLayout]:
        raise NotImplementedError("Implement layout mapping to slide objects.")

    def build_pptx(self, layouts: list[SlideLayout], output_path: str) -> None:
        raise NotImplementedError("Implement PPTX generation.")

    def convert(self, pdf_path: str, output_path: str) -> None:
        pages = self.extract_blocks(pdf_path)
        semantics = self.semantic_grouping(pages) if self.config.use_llm_grouping else []
        layouts = self.map_layout(pages, semantics)
        self.build_pptx(layouts, output_path)
