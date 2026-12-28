"""Apply SAP Joule Studio 2026 structural visual chrome to distinguish decks from GCP layouts."""

from __future__ import annotations

import io
import re
from pathlib import Path

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
MAX_LOCAL_FIG_WIDTH_PX = 1400
LOCAL_FIG_JPEG_QUALITY = 80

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


def add_image_captions(pptx_path: Path, spec: dict) -> None:
    """Write `visual.pie` under the framed picture of its slide. The template compiler has no caption field."""
    captions = [
        lam["visual"].get("pie")
        for lam in spec["laminas"]
        if lam.get("tipo") == "concepto_visual" and lam.get("pasos") and (lam.get("visual") or {}).get("imagen")
    ]
    if not any(captions):
        return
    prs = Presentation(str(pptx_path))
    framed = [(slide, shape) for slide in prs.slides for shape in slide.shapes if shape.name == "!!Diagram frame"]
    if len(framed) != len(captions):
        raise ValueError(f"{pptx_path.name}: {len(framed)} framed pictures for {len(captions)} image slides in the spec")
    for (slide, frame), caption in zip(framed, captions):
        if not caption:
            continue
        font_name = next(s for s in slide.shapes if s.name == "Rail takeaway").text_frame.paragraphs[0].runs[0].font.name
        box = slide.shapes.add_textbox(frame.left, frame.top + frame.height + Inches(0.06), frame.width, Inches(0.30))
        box.name = "Image caption"
        tf = box.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        run = tf.paragraphs[0].add_run()
        run.text = caption
        run.font.name = font_name
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = DEEP_COBALT
    prs.save(str(pptx_path))


def _encode_local_figure(fig_path: Path) -> tuple[io.BytesIO, int, int]:
    """Resize and re-encode a local figure copy in memory so compiled decks stay under 5 MB."""
    with Image.open(fig_path) as im:
        if im.mode not in ("RGB", "L"):
            im = im.convert("RGB")
        if im.width > MAX_LOCAL_FIG_WIDTH_PX:
            new_h = round(im.height * MAX_LOCAL_FIG_WIDTH_PX / im.width)
            im = im.resize((MAX_LOCAL_FIG_WIDTH_PX, new_h), Image.Resampling.LANCZOS)
        w_px, h_px = im.size
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=LOCAL_FIG_JPEG_QUALITY, optimize=True)
        buf.seek(0)
    return buf, w_px, h_px


def replace_local_figures(pptx_path: Path, spec: dict, workspace: Path) -> None:
    """Replace placeholder images with compressed local figures from `figures/` while preserving layout, z-order, and animations."""
    targets = [
        (lam.get("visual") or {}).get("figura_local")
        for lam in spec["laminas"]
        if lam.get("tipo") == "concepto_visual" and lam.get("pasos") and (lam.get("visual") or {}).get("imagen")
    ]
    if not any(targets):
        return

    prs = Presentation(str(pptx_path))
    framed = [(slide, shape) for slide in prs.slides for shape in slide.shapes if shape.name == "!!Diagram frame"]
    if len(framed) != len(targets):
        raise ValueError(f"{pptx_path.name}: {len(framed)} framed pictures for {len(targets)} image slides in the spec")

    margin = Inches(0.24)
    for (slide, frame), fig_rel in zip(framed, targets):
        if not fig_rel:
            continue
        fig_path = workspace / fig_rel
        if not fig_path.is_file():
            raise FileNotFoundError(f"Local figure not found: {fig_path}")
        old_pic = next((s for s in slide.shapes if s.name.startswith("Photo|")), None)
        if old_pic is None:
            raise ValueError(f"{pptx_path.name}: missing placeholder picture on slide for {fig_rel}")

        buf, w_px, h_px = _encode_local_figure(fig_path)
        inner_w = frame.width - margin
        inner_h = frame.height - margin
        scale = min(inner_w / w_px, inner_h / h_px)
        pw = int(round(w_px * scale))
        ph = int(round(h_px * scale))
        left = int(round(frame.left + (frame.width - pw) / 2))
        top = int(round(frame.top + (frame.height - ph) / 2))

        pic = slide.shapes.add_picture(buf, left, top, pw, ph)
        pic.auto_shape_type = MSO_SHAPE.ROUNDED_RECTANGLE
        geom = pic._element.spPr.find(qn("a:prstGeom"))
        av = geom.find(qn("a:avLst"))
        if av is None:
            av = etree.SubElement(geom, qn("a:avLst"))
        for old_gd in list(av):
            av.remove(old_gd)
        etree.SubElement(av, qn("a:gd"), name="adj", fmla="val 5000")
        pic.name = f"Photo|{fig_rel}"

        sp_tree = slide.shapes._spTree
        old_el = old_pic._element
        new_el = pic._element
        idx = list(sp_tree).index(old_el)
        sp_tree.remove(new_el)
        sp_tree.insert(idx, new_el)

        old_id = str(old_pic.shape_id)
        new_id = str(pic.shape_id)
        blip = old_el.find(f".//{{{A_NS}}}blip")
        old_rid = blip.get(f"{{{R_NS}}}embed") if blip is not None else None
        timing = slide._element.find(f"{{{P_NS}}}timing")
        if timing is not None:
            for el in timing.iter():
                if el.get("spid") == old_id:
                    el.set("spid", new_id)
        sp_tree.remove(old_el)
        if old_rid:
            r_attrs = (f"{{{R_NS}}}embed", f"{{{R_NS}}}link", f"{{{R_NS}}}id")
            still_used = any(el.get(attr) == old_rid for el in slide._element.iter() for attr in r_attrs)
            if not still_used:
                slide.part.drop_rel(old_rid)

        if slide.has_notes_slide:
            tf = slide.notes_slide.notes_text_frame
            credit = f"CRÉDITO DE FOTO (no se muestra en la lámina): Ilustración generada con Google Gemini por el autor del repositorio (no es captura de SAP), CC-BY-4.0, {fig_rel}"
            if "CRÉDITO DE FOTO" in tf.text:
                tf.text = re.sub(r"CRÉDITO DE FOTO[^\n]*", credit, tf.text)
            else:
                tf.text = f"{tf.text.rstrip()}\n\n{credit}" if tf.text.strip() else credit

    for slide in prs.slides:
        if slide.slide_layout.name == "M12_Decision_Closure" and slide.has_notes_slide:
            tf = slide.notes_slide.notes_text_frame
            tf.text = tf.text.replace(
                "Fotografías con autor, licencia y fuente en las notas de cada lámina y en docs/credits.md",
                "Fotografías e ilustraciones locales en figures/ con autor, licencia y fuente en las notas de cada lámina y en docs/credits.md",
            )

    prs.save(str(pptx_path))
