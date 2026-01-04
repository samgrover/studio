#!/usr/bin/env -S uv run
# /// script
# dependencies = [
#   "requests",
# ]
# ///

"""
Image Migration Script for Squarespace to Hugo
Downloads images from Squarespace CDN and updates markdown references to local paths.
"""

import re
import os
import sys
from pathlib import Path
from urllib.parse import urlparse, unquote
from typing import Dict, Set, Tuple
import hashlib

try:
    import requests
except ImportError:
    print("Error: requests library not available. Install with: pip install requests")
    sys.exit(1)


def extract_image_urls(content_dir: Path) -> Dict[str, Set[str]]:
    """
    Extract all Squarespace CDN URLs from markdown files.
    Returns a dict mapping file paths to sets of image URLs found in them.
    """
    url_pattern = re.compile(r'(https?://images\.squarespace-cdn\.com/[^\s\)]+)')
    file_urls: Dict[str, Set[str]] = {}

    for md_file in content_dir.rglob('*.md'):
        content = md_file.read_text(encoding='utf-8')
        urls = set(url_pattern.findall(content))
        if urls:
            file_urls[str(md_file)] = urls

    return file_urls


def get_image_filename(url: str, index: int) -> str:
    """
    Generate a meaningful filename from the Squarespace URL.
    Uses the last part of the path before query parameters.
    """
    parsed = urlparse(url)
    path_parts = parsed.path.strip('/').split('/')

    # Try to get a meaningful filename from the URL
    if len(path_parts) > 0:
        last_part = unquote(path_parts[-1])
        # Remove file extension if present and re-add as .jpg
        base_name = os.path.splitext(last_part)[0]
        if base_name and base_name not in ['content', 'v1']:
            return f"{base_name}.jpg"

    # Fallback: use hash of URL
    url_hash = hashlib.md5(url.encode()).hexdigest()[:12]
    return f"image_{url_hash}.jpg"


def download_image(url: str, output_path: Path) -> bool:
    """
    Download an image from URL to the specified path.
    Returns True if successful, False otherwise.
    """
    try:
        # Remove any query parameters for cleaner requests
        clean_url = url.split('?')[0] if '?format=original' not in url else url

        response = requests.get(url, timeout=30, headers={
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
        response.raise_for_status()

        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(response.content)
        print(f"✓ Downloaded: {output_path.name}")
        return True
    except Exception as e:
        print(f"✗ Failed to download {url}: {e}")
        return False


def update_markdown_references(file_path: str, url_mapping: Dict[str, str]) -> None:
    """
    Update all Squarespace CDN URLs in a markdown file to local paths.
    """
    path = Path(file_path)
    content = path.read_text(encoding='utf-8')

    for old_url, new_path in url_mapping.items():
        content = content.replace(old_url, new_path)

    path.write_text(content, encoding='utf-8')


def main() -> None:
    """Main migration workflow."""
    print("🚀 Starting image migration from Squarespace to local Hugo site...\n")

    # Setup paths
    project_root = Path(__file__).parent
    content_dir = project_root / 'content'
    images_dir = project_root / 'static' / 'images'
    images_dir.mkdir(parents=True, exist_ok=True)

    # Extract all image URLs
    print("📋 Scanning markdown files for Squarespace images...")
    file_urls = extract_image_urls(content_dir)

    if not file_urls:
        print("No Squarespace images found!")
        return

    # Collect all unique URLs
    all_urls: Set[str] = set()
    for urls in file_urls.values():
        all_urls.update(urls)

    print(f"Found {len(all_urls)} unique images across {len(file_urls)} files\n")

    # Download images and build URL mapping
    print("⬇️  Downloading images...")
    url_mapping: Dict[str, str] = {}

    for idx, url in enumerate(sorted(all_urls), start=1):
        filename = get_image_filename(url, idx)
        output_path = images_dir / filename

        # Skip if already downloaded
        if output_path.exists():
            print(f"⊘ Skipped (exists): {filename}")
            url_mapping[url] = f"/images/{filename}"
            continue

        if download_image(url, output_path):
            url_mapping[url] = f"/images/{filename}"

    print(f"\n✅ Downloaded {len(url_mapping)} images\n")

    # Update markdown files
    print("📝 Updating markdown files...")
    for file_path, urls in file_urls.items():
        relevant_mapping = {url: url_mapping[url] for url in urls if url in url_mapping}
        if relevant_mapping:
            update_markdown_references(file_path, relevant_mapping)
            print(f"✓ Updated: {Path(file_path).relative_to(project_root)}")

    print(f"\n🎉 Migration complete!")
    print(f"   Images saved to: {images_dir.relative_to(project_root)}")
    print(f"   Updated {len(file_urls)} markdown files")


if __name__ == '__main__':
    main()


# ============================================================================
# Script Documentation (Maintained by Claude)
# ============================================================================
#
# This script migrates images from Squarespace CDN to local Hugo static assets.
#
# What it does:
# 1. Scans all markdown files in the content/ directory for Squarespace CDN URLs
# 2. Downloads each unique image to static/images/ directory
# 3. Generates meaningful filenames from the URL paths where possible
# 4. Updates all markdown files to reference local image paths instead of CDN URLs
# 5. Skips already downloaded images to allow resumption
#
# How it works:
# - Uses regex to find all images.squarespace-cdn.com URLs in markdown
# - Extracts filename from URL path, falling back to hash-based names
# - Downloads images using requests library with proper headers
# - Performs string replacement to update all references in markdown files
#
# Why:
# - Squarespace-hosted images need to be migrated locally for the Hugo site
# - Local hosting ensures images remain available after Squarespace migration
# - Preserves all image references across blog posts and static pages
#
# User instructions followed:
# - Uses uv with inline dependencies (requests)
# - Includes type hints throughout
# - Uses modern Python features (pathlib, type annotations)
# - Follows standard Python script conventions
# - Includes comprehensive error handling and progress reporting
#
