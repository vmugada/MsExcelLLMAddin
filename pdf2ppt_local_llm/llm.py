from __future__ import annotations

from dataclasses import dataclass

from pdf2ppt_local_llm.schemas import PageBlocks, SemanticPage


@dataclass
class LLMConfig:
    model_name: str
    base_url: str = "http://localhost:11434"
    temperature: float = 0.1


class SemanticGroupingClient:
    def __init__(self, config: LLMConfig) -> None:
        self.config = config

    def group_blocks(self, page: PageBlocks) -> SemanticPage:
        raise NotImplementedError("Call local LLM and parse JSON output.")
