from __future__ import annotations

from dataclasses import dataclass

from pdf2ppt_local_llm.schemas import PageBlocks, SemanticPage, SlideLayout


@dataclass
class LayoutConfig:
    slide_width_in: float = 13.333
    slide_height_in: float = 7.5


class LayoutMapper:
    def __init__(self, config: LayoutConfig) -> None:
        self.config = config

    def map_page(self, page: PageBlocks, semantics: SemanticPage | None) -> SlideLayout:
        raise NotImplementedError("Implement layout mapping logic.")
