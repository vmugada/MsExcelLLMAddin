from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal


@dataclass(frozen=True)
class FontStyle:
    name: str | None = None
    size: float | None = None
    color: str | None = None
    bold: bool = False
    italic: bool = False


@dataclass(frozen=True)
class TextBlock:
    id: str
    text: str
    bbox: tuple[float, float, float, float]
    page_width: float
    page_height: float
    font: FontStyle | None = None


@dataclass(frozen=True)
class ImageBlock:
    id: str
    path: str
    bbox: tuple[float, float, float, float]
    page_width: float
    page_height: float


@dataclass(frozen=True)
class PageBlocks:
    page_index: int
    text_blocks: list[TextBlock] = field(default_factory=list)
    image_blocks: list[ImageBlock] = field(default_factory=list)


@dataclass(frozen=True)
class OCRBlock:
    id: str
    text: str
    bbox: tuple[float, float, float, float]
    confidence: float


@dataclass(frozen=True)
class OCRPage:
    page_index: int
    blocks: list[OCRBlock] = field(default_factory=list)


@dataclass(frozen=True)
class SemanticRegion:
    role: Literal["title", "subtitle", "body", "caption", "footer", "list"]
    block_ids: list[str]
    confidence: float


@dataclass(frozen=True)
class SemanticPage:
    page_index: int
    reading_order: list[str]
    regions: list[SemanticRegion]


@dataclass(frozen=True)
class SlideObject:
    kind: Literal["text", "image"]
    text: str | None
    path: str | None
    bbox_in: tuple[float, float, float, float]
    font: FontStyle | None = None


@dataclass(frozen=True)
class SlideLayout:
    page_index: int
    slide_width_in: float
    slide_height_in: float
    objects: list[SlideObject]
