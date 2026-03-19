"""Convert parsed elements to PPT elements."""
from typing import List, Dict, Any
from pathlib import Path


class ElementConverter:
    """Convert parsed markdown elements to PPT-ready elements."""

    def __init__(self, assets_path: str = None):
        self.assets_path = Path(assets_path) if assets_path else None

    def convert(self, elements: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Convert elements for PPT rendering."""
        result = []
        for el in elements:
            converted = self._convert_single(el)
            if converted:
                result.append(converted)
        return result

    def _convert_single(self, el: Dict[str, Any]) -> Dict[str, Any]:
        """Convert a single element."""
        el_type = el.get('type')

        if el_type == 'text':
            return {'type': 'paragraph', 'text': el['text']}
        elif el_type == 'bullet':
            return {
                'type': 'paragraph',
                'text': el['text'],
                'level': el.get('level', 0),
                'bullet': True,
            }
        elif el_type == 'image':
            path = self._resolve_path(el['path'])
            return {'type': 'image', 'path': path, 'alt': el.get('alt', '')}
        elif el_type == 'table':
            return {'type': 'table', 'data': el['data']}
        else:
            return None

    def _resolve_path(self, path: str) -> str:
        """Resolve image path relative to assets directory."""
        if self.assets_path and not Path(path).is_absolute():
            resolved = self.assets_path / path
            if resolved.exists():
                return str(resolved)
        return path
