"""Build PPT from slide data using python-pptx."""
from pathlib import Path
from typing import List, Dict, Any, Optional
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml


class PPTBuilder:
    """Build PowerPoint presentation from slide data."""

    LAYOUTS = {
        'cover': 6,      # blank
        'toc': 1,        # title and content
        'section': 6,    # blank
        'content': 1,    # title and content
    }

    def __init__(self, theme: dict, template_path: str = None):
        self.theme = theme
        self.template_path = template_path

    def build(self, slides: List[Dict[str, Any]], output_path: str):
        """Build PPT file from slides."""
        if self.template_path and Path(self.template_path).exists():
            prs = Presentation(self.template_path)
        else:
            prs = Presentation()

        for slide_data in slides:
            self._add_slide(prs, slide_data)

        # Ensure output directory exists
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        prs.save(str(output))
        return str(output)

    def _add_slide(self, prs: Presentation, slide_data: Dict[str, Any]):
        """Add a single slide to the presentation."""
        slide_type = slide_data.get('type', 'content')
        layout_idx = self.LAYOUTS.get(slide_type, 1)
        layout = prs.slide_layouts[layout_idx]
        slide = prs.slides.add_slide(layout)

        if slide_type == 'cover':
            self._build_cover(slide, slide_data)
        elif slide_type == 'toc':
            self._build_toc(slide, slide_data)
        elif slide_type == 'section':
            self._build_section(slide, slide_data)
        else:
            self._build_content(slide, slide_data)

        # Add notes if present
        if slide_data.get('notes'):
            notes_slide = slide.notes_slide
            notes_slide.notes_text_frame.text = slide_data['notes']

    def _build_cover(self, slide, data: Dict[str, Any]):
        """Build cover slide."""
        # Title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = data.get('title', '')
        p.font.size = Pt(44)
        p.font.bold = True
        p.font.color.rgb = self._parse_color(self.theme.get('title_color', '#1a365d'))
        p.alignment = PP_ALIGN.CENTER

        # Subtitle / speaker info
        if data.get('subtitle'):
            sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(0.8))
            tf = sub_box.text_frame
            p = tf.paragraphs[0]
            p.text = data['subtitle']
            p.font.size = Pt(24)
            p.alignment = PP_ALIGN.CENTER

    def _build_toc(self, slide, data: Dict[str, Any]):
        """Build table of contents slide."""
        if slide.shapes.title:
            slide.shapes.title.text = data.get('title', '目录')

        # Add content area
        left = Inches(0.5)
        top = Inches(2)
        width = Inches(9)
        height = Inches(4.5)

        content_box = slide.shapes.add_textbox(left, top, width, height)
        tf = content_box.text_frame
        tf.word_wrap = True

        for i, item in enumerate(data.get('content', [])):
            if item.get('type') == 'bullet':
                if i == 0:
                    p = tf.paragraphs[0]
                else:
                    p = tf.add_paragraph()
                p.text = item['text']
                p.font.size = Pt(24)
                p.level = item.get('level', 0)
                p.space_before = Pt(12)

    def _build_section(self, slide, data: Dict[str, Any]):
        """Build section divider slide."""
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1.5))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = data.get('title', '')
        p.font.size = Pt(44)
        p.font.bold = True
        p.font.color.rgb = self._parse_color(self.theme.get('primary', '#1a365d'))
        p.alignment = PP_ALIGN.CENTER

    def _build_content(self, slide, data: Dict[str, Any]):
        """Build standard content slide."""
        if slide.shapes.title:
            slide.shapes.title.text = data.get('title', '')

        # Process content elements
        left = Inches(0.5)
        top = Inches(2)
        width = Inches(9)
        height = Inches(5)

        content_box = slide.shapes.add_textbox(left, top, width, height)
        tf = content_box.text_frame
        tf.word_wrap = True

        first = True
        images_to_add = []

        for item in data.get('content', []):
            if item['type'] == 'image':
                images_to_add.append(item)
                continue

            if item['type'] == 'table':
                continue  # Handle tables separately

            if first:
                p = tf.paragraphs[0]
                first = False
            else:
                p = tf.add_paragraph()

            if item['type'] == 'bullet':
                p.text = item['text']
                p.font.size = Pt(18)
                p.level = item.get('level', 0)
                p.space_before = Pt(6)
            elif item['type'] == 'text':
                p.text = item['text']
                p.font.size = Pt(18)
                p.space_before = Pt(6)

        # Add images below text
        if images_to_add:
            img_top = Inches(5.5)
            for img in images_to_add:
                try:
                    slide.shapes.add_picture(img['path'], Inches(1), img_top, width=Inches(8))
                    img_top += Inches(4)
                except Exception:
                    pass  # Skip if image not found

        # Handle tables
        for item in data.get('content', []):
            if item['type'] == 'table':
                self._add_table(slide, item['data'])

    def _add_table(self, slide, table_data: Dict):
        """Add a table to the slide."""
        headers = table_data.get('headers', [])
        rows = table_data.get('rows', [])

        if not headers:
            return

        num_rows = len(rows) + 1
        num_cols = len(headers)

        left = Inches(0.5)
        top = Inches(5)
        width = Inches(9)
        height = Inches(2)

        table = slide.shapes.add_table(num_rows, num_cols, left, top, width, height).table

        # Header row
        for i, header in enumerate(headers):
            cell = table.cell(0, i)
            cell.text = header
            cell.fill.solid()
            cell.fill.fore_color.rgb = self._parse_color(self.theme.get('primary', '#1a365d'))

        # Data rows
        for row_idx, row in enumerate(rows):
            for col_idx, cell_text in enumerate(row):
                cell = table.cell(row_idx + 1, col_idx)
                cell.text = cell_text

    def _parse_color(self, color_str: str) -> RGBColor:
        """Parse color string to RGBColor."""
        if not color_str:
            return RGBColor(0, 0, 0)

        color_str = color_str.strip()
        if color_str.startswith('#'):
            color_str = color_str[1:]

        if len(color_str) == 6:
            r = int(color_str[0:2], 16)
            g = int(color_str[2:4], 16)
            b = int(color_str[4:6], 16)
            return RGBColor(r, g, b)

        return RGBColor(0, 0, 0)
