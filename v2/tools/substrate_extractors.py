"""Format-aware extraction adapters with source-location metadata."""
from __future__ import annotations

import re
import unicodedata
from html.parser import HTMLParser
from pathlib import Path


def _norm(value: str) -> str:
    return unicodedata.normalize("NFC", value.replace("\r\n", "\n").replace("\r", "\n"))


def _block(text: str, sequence: int, *, page=None, section=None, paragraph=None,
           table=None, row=None, column=None, shape=None, method="text") -> dict:
    return {
        "sequence": sequence, "text": _norm(text).strip(),
        "location": {k: v for k, v in {
            "page": page, "section_path": section, "paragraph_index": paragraph,
            "table_index": table, "row_index": row, "column_index": column,
            "shape_index": shape
        }.items() if v is not None},
        "extraction_method": method
    }


class _HTMLText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self.current, self.heading = [], [], []
        self.skip = 0
        self.in_heading = False

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript"}:
            self.skip += 1
        if tag in {"p", "div", "li", "tr", "section", "article", "br"} and self.current:
            self._flush()
        if re.fullmatch(r"h[1-6]", tag):
            self._flush()
            self.heading.append("")
            self.in_heading = True

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"} and self.skip:
            self.skip -= 1
        if re.fullmatch(r"h[1-6]", tag):
            self.in_heading = False
            if self.heading:
                heading = self.heading.pop().strip()
                if heading:
                    self.heading.append(heading)
        if tag in {"p", "div", "li", "tr", "section", "article", "br"}:
            self._flush()

    def handle_data(self, data):
        if self.skip:
            return
        if self.in_heading and self.heading:
            self.heading[-1] += data
        else:
            self.current.append(data)

    def _flush(self):
        text = " ".join(" ".join(self.current).split())
        if text:
            self.blocks.append((text, list(self.heading)))
        self.current = []

    def close(self):
        super().close()
        self._flush()


def _extract_text_file(path: Path, suffix: str) -> list[dict]:
    text = _norm(path.read_text(encoding="utf-8"))
    blocks = []
    if suffix == ".md":
        headings, current, paragraph_index = [], [], 0

        def flush_markdown():
            nonlocal paragraph_index, current
            paragraph = "\n".join(current).strip()
            if paragraph:
                paragraph_index += 1
                blocks.append(_block(paragraph, len(blocks) + 1,
                                     section=list(headings), paragraph=paragraph_index,
                                     method="markdown-block"))
            current = []

        for line in text.splitlines():
            match = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
            if match:
                flush_markdown()
                level, heading = len(match.group(1)), match.group(2).strip()
                headings[:] = headings[:level - 1]
                headings.append(heading)
            elif not line.strip():
                flush_markdown()
            else:
                current.append(line)
        flush_markdown()
    else:
        for i, paragraph in enumerate(re.split(r"\n\s*\n", text), 1):
            if paragraph.strip():
                blocks.append(_block(paragraph, len(blocks) + 1,
                                     paragraph=i, method="utf8-paragraph"))
    return blocks


def extract_blocks(path: Path) -> list[dict]:
    suffix = path.suffix.lower()
    blocks = []

    if suffix in {".txt", ".md", ".rst"}:
        return _extract_text_file(path, suffix)

    if suffix in {".html", ".htm"}:
        parser = _HTMLText()
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
        for text, headings in parser.blocks:
            blocks.append(_block(text, len(blocks) + 1,
                                 section=headings, method="html-dom-block"))
        return blocks

    if suffix == ".pdf":
        from pypdf import PdfReader
        reader = PdfReader(str(path))
        for page_no, page in enumerate(reader.pages, 1):
            text = _norm(page.extract_text() or "")
            for paragraph_no, paragraph in enumerate(re.split(r"\n\s*\n", text), 1):
                if paragraph.strip():
                    blocks.append(_block(paragraph, len(blocks) + 1, page=page_no,
                                         paragraph=paragraph_no, method="pypdf-page-text"))
        return blocks

    if suffix == ".docx":
        from docx import Document
        doc = Document(str(path))
        for i, para in enumerate(doc.paragraphs, 1):
            if para.text.strip():
                style = para.style.name if para.style else ""
                blocks.append(_block(para.text, len(blocks) + 1, paragraph=i,
                                     section=[style] if style else [],
                                     method="python-docx-paragraph"))
        for ti, table in enumerate(doc.tables):
            for ri, row in enumerate(table.rows):
                for ci, cell in enumerate(row.cells):
                    if cell.text.strip():
                        blocks.append(_block(cell.text, len(blocks) + 1, table=ti,
                                             row=ri, column=ci,
                                             method="python-docx-table-cell"))
        return blocks

    if suffix in {".xlsx", ".xlsm"}:
        from openpyxl import load_workbook
        workbook = load_workbook(path, read_only=True, data_only=False)
        for sheet in workbook.worksheets:
            for row in sheet.iter_rows():
                for cell in row:
                    if cell.value is not None and str(cell.value).strip():
                        blocks.append(_block(str(cell.value), len(blocks) + 1,
                                             section=[sheet.title], row=cell.row - 1,
                                             column=cell.column - 1, method="openpyxl-cell"))
        workbook.close()
        return blocks

    if suffix == ".pptx":
        from pptx import Presentation
        presentation = Presentation(str(path))
        for slide_no, slide in enumerate(presentation.slides, 1):
            for shape_no, shape in enumerate(slide.shapes):
                if getattr(shape, "has_text_frame", False):
                    text = "\n".join(p.text for p in shape.text_frame.paragraphs)
                    if text.strip():
                        blocks.append(_block(text, len(blocks) + 1, page=slide_no,
                                             shape=shape_no, method="python-pptx-shape"))
                if getattr(shape, "has_table", False):
                    for ri, row in enumerate(shape.table.rows):
                        for ci, cell in enumerate(row.cells):
                            if cell.text.strip():
                                blocks.append(_block(cell.text, len(blocks) + 1,
                                                     page=slide_no, shape=shape_no,
                                                     row=ri, column=ci,
                                                     method="python-pptx-table-cell"))
        return blocks

    if suffix in {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"}:
        try:
            import pytesseract
            from PIL import Image
        except ImportError as exc:
            raise RuntimeError("OCR adapter requires pytesseract and Pillow; system Tesseract is also required") from exc
        text = pytesseract.image_to_string(Image.open(path))
        for i, paragraph in enumerate(re.split(r"\n\s*\n", _norm(text)), 1):
            if paragraph.strip():
                blocks.append(_block(paragraph, len(blocks) + 1, paragraph=i,
                                     method="tesseract-ocr"))
        return blocks

    raise ValueError(f"No extractor registered for format: {suffix or '[no extension]'}")
