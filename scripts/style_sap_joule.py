"""Apply SAP Joule Studio 2026 structural visual chrome to distinguish decks from GCP layouts."""

from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches

DEEP_COBALT = RGBColor(0x00, 0x2A, 0x86)
HORIZON_BLUE = RGBColor(0x00, 0x70, 0xF2)
JOULE_INDIGO = RGBColor(0x5D, 0x36, 0xFF)
HORIZON_MIST = RGBColor(0xF3, 0xF6, 0xFB)
HEADER_LINE = RGBColor(0xB8, 0xCE, 0xE8)
FOOTER_LINE = RGBColor(0xC7, 0xD7, 0xEC)


def _send_to_back(slide, shape) -> None:
    """Move shape behind all foreground content while preserving group header nodes."""
    sp_tree = slide.shapes._spTree
    el = shape._element
    sp_tree.remove(el)
    sp_tree.insert(2, el)


def _add_bg_rect(slide, left, top, width, height, color: RGBColor, name: str):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.name = name
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    _send_to_back(slide, shape)
    return shape


def apply_sap_joule_chrome(pptx_path: Path, template_repo: Path, workspace: Path | None = None) -> None:
    """Add SAP Joule Studio structural framing (Deep Cobalt spine, Horizon Mist canvas)."""
    prs = Presentation(str(pptx_path))
    slide_w = prs.slide_width
    slide_h = prs.slide_height

    for slide in prs.slides:
        layout_name = slide.slide_layout.name or ""
        if layout_name.startswith(("M01_", "M02_", "M12_")):
            continue

        bg_fill = slide.background.fill
        bg_fill.solid()
        bg_fill.fore_color.rgb = HORIZON_MIST

        _add_bg_rect(slide, Inches(0.14), Inches(7.04), slide_w - Inches(0.14), Inches(0.02), FOOTER_LINE, "SAP Footer Rule")
        _add_bg_rect(slide, Inches(0.14), Inches(1.24), slide_w - Inches(0.14), Inches(0.025), HEADER_LINE, "SAP Header Divider")
        _add_bg_rect(slide, Inches(9.5), Inches(0.0), slide_w - Inches(9.5), Inches(0.06), JOULE_INDIGO, "SAP Joule Top Accent")
        _add_bg_rect(slide, Inches(0.14), Inches(0.0), Inches(9.36), Inches(0.06), HORIZON_BLUE, "SAP Horizon Top Bar")
        _add_bg_rect(slide, Inches(0.0), Inches(0.0), Inches(0.14), Inches(1.265), JOULE_INDIGO, "SAP Joule Spine Crown")
        _add_bg_rect(slide, Inches(0.0), Inches(1.265), Inches(0.14), slide_h - Inches(1.265), DEEP_COBALT, "SAP Cobalt Spine")

    prs.save(str(pptx_path))
