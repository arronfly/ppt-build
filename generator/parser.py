"""Markdown parser for PPT generation."""
import re
import yaml
from typing import Dict, List, Any, Optional


class MarkdownParser:
    """Parse markdown content into structured slide data."""

    FRONTMATTER_RE = re.compile(r'^---\n(.*?)\n---\n', re.DOTALL)
    IMAGE_RE = re.compile(r'!\[(.*?)\]\((.*?)\)')
    TABLE_RE = re.compile(r'^\|(.+)\|')
    NOTES_RE = re.compile(r'<!--\s*备注[：:]\s*(.*?)\s*-->', re.DOTALL)

    def __init__(self, content: str):
        self.content = content
        self.frontmatter: Dict[str, Any] = {}
        self.notes: Dict[int, str] = {}  # slide_index -> note
        self._parse_frontmatter()
        self._extract_notes()

    def _parse_frontmatter(self):
        """Extract YAML frontmatter."""
        match = self.FRONTMATTER_RE.match(self.content)
        if match:
            try:
                self.frontmatter = yaml.safe_load(match.group(1)) or {}
            except yaml.YAMLError:
                self.frontmatter = {}
            self.content = self.content[match.end():]

    def _extract_notes(self):
        """Extract speaker notes from comments."""
        for i, line in enumerate(self.content.split('\n')):
            match = self.NOTES_RE.search(line)
            if match:
                self.notes[i] = match.group(1)

    def parse_slides(self) -> List[Dict[str, Any]]:
        """Parse content into slides."""
        slides = []
        current_slide = None
        content_lines = self.content.split('\n')

        i = 0
        while i < len(content_lines):
            line = content_lines[i]
            notes_match = self.NOTES_RE.search(line)

            # Skip note-only lines
            if notes_match and line.strip() == notes_match.group(0):
                i += 1
                continue

            if line.startswith('# ') or (current_slide is None and line.strip()):
                if current_slide:
                    slides.append(current_slide)

                title = line[2:].strip() if line.startswith('# ') else ''
                current_slide = {
                    'type': self._detect_slide_type(title),
                    'title': title,
                    'subtitle': '',
                    'content': [],
                    'notes': '',
                }

                # Check for notes at this level
                if i in self.notes:
                    current_slide['notes'] = self.notes[i]
            elif line.startswith('## ') and current_slide:
                current_slide['subtitle'] = line[3:].strip()
            elif line.startswith('- ') and current_slide:
                text = line[2:].strip()
                level = 0
                if text.startswith('  - ') or text.startswith('\t- '):
                    level = 1
                    text = text[2:].strip()
                current_slide['content'].append({'type': 'bullet', 'text': text, 'level': level})
            elif line.startswith('|') and self.TABLE_RE.match(line) and current_slide:
                # Parse table
                table_lines = []
                j = i
                while j < len(content_lines) and self.TABLE_RE.match(content_lines[j]):
                    table_lines.append(content_lines[j])
                    j += 1
                table_data = self._parse_table(table_lines)
                if table_data:
                    current_slide['content'].append({'type': 'table', 'data': table_data})
                i = j - 1
            elif self.IMAGE_RE.search(line) and current_slide:
                images = self.IMAGE_RE.findall(line)
                for alt_text, path in images:
                    current_slide['content'].append({'type': 'image', 'alt': alt_text, 'path': path})
            elif line.strip() and current_slide and not line.startswith('#'):
                current_slide['content'].append({'type': 'text', 'text': line.strip()})

            i += 1

        if current_slide:
            slides.append(current_slide)

        return slides

    def _detect_slide_type(self, title: str) -> str:
        """Detect slide type from title."""
        title_lower = title.lower()
        if not title:
            return 'content'
        if '封面' in title or title_lower in ['cover', 'title page', 'title']:
            return 'cover'
        if '目录' in title or title_lower in ['toc', 'agenda', 'contents', 'table of contents']:
            return 'toc'
        if '第一部分' in title or '第二部分' in title or '第三部分' in title or \
           '第四部分' in title or '章节' in title:
            return 'section'
        return 'content'

    def _parse_table(self, lines: List[str]) -> Optional[Dict]:
        """Parse markdown table."""
        if len(lines) < 2:
            return None

        # Skip separator line (|---|)
        data_lines = [l for l in lines if not re.match(r'^\|[\s\-:|]+\|$', l)]
        if len(data_lines) < 2:
            return None

        headers = [h.strip() for h in data_lines[0].strip('|').split('|')]
        rows = []
        for line in data_lines[1:]:
            cells = [c.strip() for c in line.strip('|').split('|')]
            rows.append(cells)

        return {'headers': headers, 'rows': rows}
