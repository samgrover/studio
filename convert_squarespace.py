#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "html2text",
# ]
# ///

"""
Squarespace to Hugo Converter

Parses a Squarespace WordPress export XML file and converts blog posts and pages
to Hugo-compatible Markdown files with proper front matter.
"""

import xml.etree.ElementTree as ET
import html2text
import os
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional


# Namespaces used in WordPress export format
NAMESPACES = {
    'excerpt': 'http://wordpress.org/export/1.2/excerpt/',
    'content': 'http://purl.org/rss/1.0/modules/content/',
    'wp': 'http://wordpress.org/export/1.2/',
    'dc': 'http://purl.org/dc/elements/1.1/'
}


def clean_html_to_markdown(html_content: str) -> str:
    """Convert HTML content to clean Markdown."""
    h = html2text.HTML2Text()
    h.body_width = 0  # Don't wrap lines
    h.ignore_links = False
    h.ignore_images = False
    h.ignore_emphasis = False

    # Convert HTML to Markdown
    markdown = h.handle(html_content)

    # Clean up extra whitespace
    markdown = re.sub(r'\n{3,}', '\n\n', markdown)

    return markdown.strip()


def extract_slug_from_link(link: str) -> str:
    """Extract the slug from a blog post link."""
    # Example: /blog/2015/12/29/revival -> revival
    parts = link.strip('/').split('/')
    if len(parts) > 0:
        return parts[-1]
    return ''


def create_front_matter(item: ET.Element, post_type: str) -> Dict[str, str]:
    """Create Hugo front matter dictionary from WordPress item."""
    title = item.find('title').text or ''
    link = item.find('link').text or ''

    # Get date
    post_date_elem = item.find('wp:post_date', NAMESPACES)
    post_date = post_date_elem.text if post_date_elem is not None else ''

    # Get creator (author)
    creator_elem = item.find('dc:creator', NAMESPACES)
    creator = creator_elem.text if creator_elem is not None else 'Sam Grover'

    # Get categories
    categories = []
    for cat in item.findall('category'):
        cat_text = cat.text
        if cat_text and cat_text != 'Uncategorized':
            categories.append(cat_text)

    # Create front matter
    front_matter = {
        'title': title,
        'date': post_date,
    }

    # Add author if available
    if creator:
        front_matter['author'] = creator

    # Add categories if available
    if categories:
        front_matter['categories'] = categories

    # For pages, set specific URLs to preserve structure
    if post_type == 'page':
        slug = extract_slug_from_link(link)
        if slug == 'apps' or slug == 'mimi':
            front_matter['url'] = '/apps'
        elif slug == 'about':
            front_matter['url'] = '/about'
        elif slug == 'mimi-privacy-policy':
            front_matter['url'] = '/apps/mimi/mimi-privacy-policy'
        elif slug == 'mimi-terms':
            front_matter['url'] = '/apps/mimi/mimi-terms'

    return front_matter


def format_front_matter(front_matter: Dict) -> str:
    """Format front matter as YAML."""
    lines = ['---']

    for key, value in front_matter.items():
        if isinstance(value, list):
            lines.append(f'{key}:')
            for item in value:
                lines.append(f'  - "{item}"')
        else:
            # Escape quotes in values
            if isinstance(value, str):
                value = value.replace('"', '\\"')
            lines.append(f'{key}: "{value}"')

    lines.append('---')
    return '\n'.join(lines)


def process_blog_post(item: ET.Element, output_dir: Path) -> None:
    """Process a blog post and save it as Markdown."""
    title = item.find('title').text or 'Untitled'
    link = item.find('link').text or ''

    # Get content
    content_elem = item.find('content:encoded', NAMESPACES)
    html_content = content_elem.text if content_elem is not None else ''

    if not html_content:
        print(f"  Skipping '{title}' - no content")
        return

    # Convert to Markdown
    markdown_content = clean_html_to_markdown(html_content)

    # Create front matter
    front_matter = create_front_matter(item, 'post')
    front_matter_str = format_front_matter(front_matter)

    # Extract slug from link
    slug = extract_slug_from_link(link)
    if not slug:
        slug = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')

    # Create filename
    filename = f"{slug}.md"
    filepath = output_dir / filename

    # Write file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(front_matter_str)
        f.write('\n\n')
        f.write(markdown_content)

    print(f"  Created: {filepath}")


def process_page(item: ET.Element, output_dir: Path) -> Optional[str]:
    """Process a page and save it as Markdown. Returns the page slug if it's apps/about."""
    title = item.find('title').text or 'Untitled'
    link = item.find('link').text or ''

    # Get content
    content_elem = item.find('content:encoded', NAMESPACES)
    html_content = content_elem.text if content_elem is not None else ''

    if not html_content:
        print(f"  Skipping page '{title}' - no content")
        return None

    # Extract slug from link
    slug = extract_slug_from_link(link)

    # Map Mimi page to apps
    if slug == 'mimi' or title.lower() == 'mimi':
        slug = 'apps'

    # Map privacy and terms pages
    elif slug == 'mimi-privacy-policy':
        slug = 'apps/mimi/mimi-privacy-policy'
    elif slug == 'mimi-terms':
        slug = 'apps/mimi/mimi-terms'

    # Only process apps, about, and legal pages
    if slug not in ['apps', 'about', 'apps/mimi/mimi-privacy-policy', 'apps/mimi/mimi-terms']:
        print(f"  Skipping page '{title}' (slug: {slug}) - not in migration list")
        return slug

    # Convert to Markdown
    markdown_content = clean_html_to_markdown(html_content)

    # Create front matter
    front_matter = create_front_matter(item, 'page')
    front_matter_str = format_front_matter(front_matter)

    # Handle nested paths
    if '/' in slug:
        # For nested paths like 'apps/mimi/mimi-privacy-policy'
        # Create directory structure and file
        parts = slug.split('/')
        nested_dir = output_dir / '/'.join(parts[:-1])
        nested_dir.mkdir(parents=True, exist_ok=True)
        filename = f"{parts[-1]}.md"
        filepath = nested_dir / filename
    else:
        # Simple filename
        filename = f"{slug}.md"
        filepath = output_dir / filename

    # Write file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(front_matter_str)
        f.write('\n\n')
        f.write(markdown_content)

    print(f"  Created: {filepath}")
    return slug


def main():
    """Main conversion function."""
    xml_file = Path('Squarespace-Wordpress-Export-01-04-2026.xml')

    if not xml_file.exists():
        print(f"Error: {xml_file} not found")
        return

    print(f"Parsing {xml_file}...")
    tree = ET.parse(xml_file)
    root = tree.getroot()

    # Create output directories
    blog_dir = Path('content/blog')
    blog_dir.mkdir(parents=True, exist_ok=True)

    content_dir = Path('content')
    content_dir.mkdir(parents=True, exist_ok=True)

    # Process all items
    posts_count = 0
    pages_count = 0
    skipped_pages = []

    print("\nProcessing blog posts...")
    for item in root.findall('.//item'):
        post_type_elem = item.find('wp:post_type', NAMESPACES)
        if post_type_elem is None:
            continue

        post_type = post_type_elem.text
        status_elem = item.find('wp:status', NAMESPACES)
        status = status_elem.text if status_elem is not None else ''

        # Only process published posts and pages
        if status != 'publish':
            continue

        if post_type == 'post':
            process_blog_post(item, blog_dir)
            posts_count += 1
        elif post_type == 'page':
            result = process_page(item, content_dir)
            if result:
                if result in ['apps', 'about', 'apps/mimi/mimi-privacy-policy', 'apps/mimi/mimi-terms']:
                    pages_count += 1
                else:
                    skipped_pages.append(result)

    print(f"\n✓ Conversion complete!")
    print(f"  Blog posts: {posts_count}")
    print(f"  Pages: {pages_count} (apps, about, privacy policy, terms)")

    if skipped_pages:
        print(f"\n  Skipped photography pages: {', '.join(skipped_pages)}")
        print("  (These are documented in MIGRATION_NOTES.md)")


if __name__ == '__main__':
    main()


# Script Documentation (maintained by Claude)
# ============================================
#
# This script converts a Squarespace WordPress export XML file to Hugo-compatible
# Markdown files. It handles both blog posts and static pages.
#
# Features:
# - Parses WordPress XML export format from Squarespace
# - Converts HTML content to Markdown using html2text
# - Generates proper Hugo front matter with title, date, author, categories
# - Preserves URL structure for blog posts via Hugo's permalink configuration
# - Creates dedicated pages for apps and about with custom URLs
# - Skips photography pages (documented separately)
#
# Input: Squarespace-Wordpress-Export-01-04-2026.xml
# Output:
#   - content/blog/*.md (blog posts)
#   - content/apps.md (Mimi Uploader page)
#   - content/about.md (About page)
#
# Dependencies:
#   - html2text: Converts HTML to Markdown
#   - Uses uv for inline dependency management
#
# Usage: ./convert_squarespace.py
#   or: uv run convert_squarespace.py
