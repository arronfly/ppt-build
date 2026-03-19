"""Built-in theme templates."""

THEMES = {
    "professional-blue": {
        "name": "专业蓝",
        "primary": "#1a365d",
        "secondary": "#2b6cb0",
        "accent": "#ed8936",
        "font_title": "Arial",
        "font_body": "Arial",
        "background": "#ffffff",
        "title_color": "#1a365d",
        "text_color": "#2d3748",
    },
    "modern-gray": {
        "name": "现代灰",
        "primary": "#2d3748",
        "secondary": "#4a5568",
        "accent": "#38b2ac",
        "font_title": "Arial",
        "font_body": "Arial",
        "background": "#f7fafc",
        "title_color": "#2d3748",
        "text_color": "#4a5568",
    },
    "warm-orange": {
        "name": "暖橙",
        "primary": "#c05621",
        "secondary": "#dd6b20",
        "accent": "#38a169",
        "font_title": "Arial",
        "font_body": "Arial",
        "background": "#ffffff",
        "title_color": "#c05621",
        "text_color": "#2d3748",
    },
}


def get_theme(name: str = None):
    """Get theme by name, default to professional-blue."""
    if name is None or name == "default":
        return THEMES["professional-blue"].copy()
    return THEMES.get(name, THEMES["professional-blue"]).copy()
