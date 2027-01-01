import unittest, tempfile
from pathlib import Path
from unittest.mock import patch
from io import BytesIO
from docx import Document
from pptx import Presentation
from openpyxl import Workbook
from pypdf import PdfWriter
from agent_handler import get_agent, search
from data_processor import extract
import workspace_manager as ws


class Checks(unittest.TestCase):
    def test_formats(self):
        word = Document()
        word.add_paragraph("sample")
        slides = Presentation()
        slides.slides.add_slide(slides.slide_layouts[0]).shapes.title.text = "sample"
        sheet = Workbook()
        sheet.active.append(["sample"])
        for ext, obj in [("pptx", slides), ("docx", word), ("xlsx", sheet)]:
            buf = BytesIO()
            obj.save(buf)
            self.assertIn("sample", extract("sample." + ext, buf.getvalue()))
        buf = BytesIO()
        pdf = PdfWriter()
        pdf.add_blank_page(width=72, height=72)
        pdf.write(buf)
        self.assertEqual("", extract("scan.pdf", buf.getvalue()))
        with self.assertRaises(ValueError):
            extract("file.wav", b"")

    def test_workspace(self):
        with (
            tempfile.TemporaryDirectory() as temp,
            patch.object(ws, "ROOT", Path(temp)),
        ):
            ws.save_workspace("ok", ["sample"])
            self.assertEqual(search(ws.load_workspace("ok"), "sample"), ["sample"])
            with self.assertRaises(ValueError):
                ws.location("../test")

    def test_tool(self):
        import langchain.agents as agents
        with patch.object(agents, 'create_agent') as mock:
            get_agent(["Paris is the capital"], object())
            tool = mock.call_args.kwargs["tools"][0]
            self.assertIn("Paris", tool.invoke({"query": "capital"}))
