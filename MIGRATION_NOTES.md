# Migration Notes

## Completed Tasks ✅

### Initial Migration (January 4, 2026)
- ✅ Migrated 39 blog posts from Squarespace export (December 1, 2026: two more restored that had been overwritten by a slug collision, for 41 published posts; the one draft, "Out And About 2", was not migrated)
- ✅ Migrated 4 static pages (Apps listing, Mimi page, About, Privacy, Terms)
- ✅ Downloaded and migrated 108 images (117 references) from Squarespace CDN to local hosting (`static/images/`)
- ✅ Set up PaperMod theme (local copy)
- ✅ Configured Hugo permalinks (`/blog/YYYY/MM/DD/slug/`)
- ✅ Created custom CSS for image sizing (max-height: 300px, horizontal layout)
- ✅ Fixed Hugo summary rendering errors
- ✅ Converted internal samgrover.studio links to relative URLs
- ✅ Created Apps listing page at `/apps` with link to individual app pages
- ✅ Initialized git repository and pushed to GitHub
- ✅ Created migration scripts (convert_squarespace.py, migrate_images.py)

**Repository Stats:**
- Total size: 177MB
- Images: 58MB (108 files)
- GitHub limit headroom: ~83% remaining (well under 1GB recommendation)

## Photography Pages (Not Migrating Here)

**Decided November 15, 2026:** these pages will not be migrated to this site. The Black and White and Color pages will move to Sam's personal site instead (`~/Projects/samgroverdotcom`, tracked in its CLAUDE.md under "Photography pages from samgrover.studio"). All 118 of their photos are already on Flickr, so nothing needs saving from Squarespace for them. Vania Vananina, Makers of Color and Photo Essays are not being migrated.

The structure information below is kept for reference. Note that the Vania Vananina page actually lives at `/makers/vania-vananina`.

### Pages Identified

1. **Black and White** (`/black-and-white`)
   - Type: Photography portfolio/gallery
   - Navigation: Listed under "Street Photography" menu

2. **Color** (`/color`)
   - Type: Photography portfolio/gallery
   - Navigation: Listed under "Street Photography" menu

3. **Photo Essays** (`/photo-essays`)
   - Type: Curated photo essay collection
   - Navigation: Standalone menu item

4. **Vania Vananina** (`/vania-vananina`)
   - Type: Photo essay or special collection
   - Navigation: Unknown

5. **Makers of Color** (`/makers-of-color`)
   - Type: Photo essay or special collection
   - Navigation: Unknown

### Other Pages Not Migrated

6. **Buy a print** (`/prints-for-sale`)
   - Type: E-commerce or information page
   - May be related to photography galleries

**December 1, 2026:** the text of Vania Vananina and Makers of Color is saved in `archive/` as Markdown. Sam has the Vania Vananina photos himself, so nothing else needs saving from Squarespace before cancelling.

## Navigation Structure

Based on the analysis of the original site, the navigation menu included:

```
- Apps
  └─ Mimi (submenu)
- Street Photography
  ├─ Color (submenu)
  └─ Black & White (submenu)
- Photo Essays
- Studio Blog
- About
```

## Future Migration Tasks

### When ready to migrate photography pages:

1. **Extract content from XML export**
   - Review the HTML content structure for gallery/portfolio layouts
   - Identify image references and metadata
   - Determine if custom Hugo templates are needed for galleries

2. **Image handling for galleries**
   - Download gallery images from Squarespace CDN URLs
   - Store in Hugo's `static/images/` directory
   - Update image references in Markdown files
   - Consider image optimization for static site hosting

3. **Navigation updates**
   - Add photography pages to `hugo.toml` menu configuration
   - Implement submenu structure for Street Photography section
   - Test responsive menu behavior

4. **Custom layouts**
   - Photography galleries may require custom Hugo templates
   - Consider using Hugo's image processing features
   - Explore photography-focused Hugo themes or components


## Content Statistics

**Migrated:**
- 41 blog posts (23 after the Dec 1 removal below), each at its exact Squarespace URL via `url:` front matter (Squarespace used unpadded month/day, e.g. `/blog/2017/12/6/...`)
- 5 static pages:
  - `/apps` - Apps listing page
  - `/apps/mimi` - Mimi Uploader product page
  - `/about` - About page
  - `/apps/mimi/mimi-privacy-policy` - Privacy Policy
  - `/apps/mimi/mimi-terms` - Terms of Service

**Not migrated (photography-related):**
- 5 photography pages (galleries/portfolios)
- 1 e-commerce page (prints)

**Total items in export:**
- 42 posts
- 11 pages
- 124 attachments (images)

## Products-only focus (2026-12-01)

On 2026-12-01 the 18 photography and personal posts, and the 98 images only they used, were removed (moved to samgrover.com; old URLs not redirected, Sam's choice). 23 posts and 10 images remain. Then 8 Mimi screenshots that older posts loaded from samgrover.com/uploads/ (Micro.blog paths, broken since samgrover.com left Micro.blog) were copied from samgrover.micro.blog/uploads/ into `static/images/` (18 images). Squarespace had saved 18 untitled photos under one name, `image-asset.jpeg`, and the conversion kept only one file for all of them; every post that used it was among those removed.
