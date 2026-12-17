"""Regression coverage for office-document and PDF substrate adapters."""
import tempfile
import unittest
from pathlib import Path

from docx import Document
from openpyxl import Workbook
from pptx import Presentation
from pptx.util import Inches
from pypdf import PdfWriter

import sys\nsys.path.insert(0, str(Path(__file__).resolve().parents[1] / "v2" / "tools"))\nfrom substrate_extractors import extract_blocks


class OfficeAndPdfExtractorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_docx_paragraph_and_table_cells_have_distinct_coordinates(self):
        path = self.root / "guide.docx"
        doc = Document()
        doc.add_heading("Teacher guide", level=1)
        doc.add_paragraph("Model the response.")
        table = doc.add_table(rows=1, cols=2)
        table.cell(0, 0).text = "Success criterion"
        table.cell(0, 1).text = "Use evidence"
        doc.save(path)

        blocks = extract_blocks(path)
        self.assertTrue(any(b["text"] == "Model the response." for b in blocks))
        cell = next(b for b in blocks if b["text"] == "Use evidence")
        self.assertEqual(cell["location"]["table_index"], 0)
        self.assertEqual(cell["location"]["row_index"], 0)
        self.assertEqual(cell["location"]["column_index"], 1)

    def test_xlsx_cells_preserve_sheet_and_zero_based_coordinates(self):
        path = self.root / "objectives.xlsx"
        book = Workbook()
        sheet = book.active
        sheet.title = "Year 10"
        sheet["B3"] = "Analyse evidence"
        book.save(path)

        blocks = extract_blocks(path)
        item = next(b for b in blocks if b["text"] == "Analyse evidence")
        self.assertEqual(item["location"]["section_path"], ["Year 10"])
        self.assertEqual(item["location"]["row_index"], 2)
        self.assertEqual(item["location"]["column_index"], 1)

    def test_pptx_text_preserves_slide_and_shape_coordinates(self):
        path = self.root / "lesson.pptx"
        deck = Presentation()
        slide = deck.slides.add_slide(deck.slide_layouts[6])
        shape = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(5), Inches(1))
        shape.text = "Compare two interpretations."
        deck.save(path)

        blocks = extract_blocks(path)
        item = next(b for b in blocks if b["text"] == "Compare two interpretations.")
        self.assertEqual(item["location"]["page"], 1)
        self.assertEqual(item["location"]["shape_index"], 0)

    def test_pdf_without_extractable_text_returns_no_false_content(self):
        path = self.root / "blank.pdf"
        writer = PdfWriter()
        writer.add_blank_page(width=612, height=792)
        with path.open("wb") as handle:
            writer.write(handle)

        self.assertEqual(extract_blocks(path), [])


if __name__ == "__main__":
    unittest.main()
