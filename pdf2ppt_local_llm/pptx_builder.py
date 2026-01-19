from __future__ import annotations

from dataclasses import dataclass

from pdf2ppt_local_llm.schemas import SlideLayout


@dataclass
class PPTXConfig:
    author: str | None = None


class PPTXBuilder:
    def __init__(self, config: PPTXConfig) -> None:
        self.config = config

    def build(self, layouts: list[SlideLayout], output_path: str) -> None:
        raise NotImplementedError("Implement PPTX generation with python-pptx.")
