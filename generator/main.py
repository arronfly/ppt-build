"""Main entry point for PPT generation."""
import sys
import argparse
from pathlib import Path
from generator.parser import MarkdownParser
from generator.converter import ElementConverter
from generator.builder import PPTBuilder
from generator.templates import get_theme


def generate_ppt(
    markdown_path: str,
    output_path: str = None,
    template_path: str = None,
    assets_path: str = None,
    theme_name: str = None
) -> str:
    """Generate PPT from markdown file.

    Args:
        markdown_path: Path to markdown file
        output_path: Output PPTX path (default: same name as markdown)
        template_path: Custom template PPTX path
        assets_path: Assets base directory
        theme_name: Theme name (professional-blue, modern-gray, warm-orange)

    Returns:
        Path to generated PPTX file
    """
    path = Path(markdown_path)
    if not path.exists():
        raise FileNotFoundError(f"Markdown file not found: {path}")

    # Read content with encoding fallback
    try:
        content = path.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        try:
            content = path.read_text(encoding='gbk')
        except UnicodeDecodeError:
            content = path.read_text(encoding='latin-1')

    # Parse markdown
    parser = MarkdownParser(content)
    fm = parser.frontmatter

    # Resolve theme
    theme = get_theme(theme_name or fm.get('template', 'professional-blue'))

    # Override theme with custom config
    if 'theme' in fm:
        theme.update(fm['theme'])

    # Resolve assets path
    if assets_path is None:
        assets_path = fm.get('assets')
    assets_base = Path(assets_path) if assets_path else path.parent

    # Parse slides
    slides = parser.parse_slides()

    # Convert elements
    converter = ElementConverter(str(assets_base))
    for slide in slides:
        slide['content'] = converter.convert(slide.get('content', []))

    # Resolve output path
    if output_path is None:
        output_path = fm.get('output', str(path.parent / f"{path.stem}.pptx"))

    # Resolve template path
    if template_path is None:
        tmpl = fm.get('template')
        if tmpl and Path(tmpl).exists():
            template_path = tmpl

    # Build PPT
    builder = PPTBuilder(theme, template_path)
    result = builder.build(slides, output_path)

    return result


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description='Generate PPT from Markdown')
    parser.add_argument('markdown', help='Markdown file path')
    parser.add_argument('-o', '--output', help='Output PPTX path')
    parser.add_argument('-t', '--template', help='Template PPTX path')
    parser.add_argument('-a', '--assets', help='Assets directory')
    parser.add_argument('--theme', choices=['professional-blue', 'modern-gray', 'warm-orange'],
                        help='Theme name')

    args = parser.parse_args()

    try:
        result = generate_ppt(
            args.markdown,
            output_path=args.output,
            template_path=args.template,
            assets_path=args.assets,
            theme_name=args.theme
        )
        print(f"Generated: {result}")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
