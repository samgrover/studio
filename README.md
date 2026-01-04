# Sam Grover Studio - Hugo Site

This is the Hugo-based static site for samgrover.studio, migrated from Squarespace.

## Migration Status

**Completed:** January 4, 2026

### What's Been Migrated

✓ **39 blog posts** - All blog content with preserved URL structure (`/blog/YYYY/MM/DD/slug/`)

✓ **4 static pages:**
- `/apps` - Mimi Uploader product page
- `/about` - About page
- `/apps/mimi/mimi-privacy-policy` - Privacy Policy
- `/apps/mimi/mimi-terms` - Terms of Service

### What's Not Migrated (Yet)

Photography-related pages are documented in `MIGRATION_NOTES.md` but not yet migrated:
- `/black-and-white` - B&W street photography
- `/color` - Color street photography
- `/photo-essays` - Photo essay collection
- `/vania-vananina` - Special collection
- `/makers-of-color` - Special collection
- `/prints-for-sale` - Print sales page

## Site Structure

```
content/
├── blog/              # Blog posts (39 markdown files)
├── apps.md            # Mimi Uploader page
├── about.md           # About page
└── apps/
    └── mimi/
        ├── mimi-privacy-policy.md
        └── mimi-terms.md
```

## Development

**Start local server:**
```bash
hugo server
```
Site will be available at http://localhost:1313/

**Build for production:**
```bash
hugo
```
Static files will be generated in `public/` directory.

## Configuration

- **Config file:** `hugo.toml`
- **Theme:** PaperMod (installed in `themes/PaperMod/`)
- **Permalink structure:** Blog posts use `/blog/:year/:month/:day/:slug/` pattern

## Migration Tools

**Conversion script:** `convert_squarespace.py`
- Parses Squarespace WordPress XML export
- Converts HTML to Markdown
- Generates Hugo front matter
- Creates proper directory structure

**Source data:** `Squarespace-Wordpress-Export-01-04-2026.xml`

**Migration notes:** `MIGRATION_NOTES.md` - Details on unmigrated pages and future tasks

## Next Steps

- [ ] Customize theme styling to match brand
- [ ] Migrate photography pages when ready
- [ ] Set up deployment (Netlify/Cloudflare Pages/GitHub Pages)
- [ ] Configure domain DNS
- [ ] Download and optimize images from Squarespace CDN

## Notes

- Theme and CSS are using defaults - customization planned for later
- All original URLs are preserved to avoid breaking existing links
- Images currently reference Squarespace CDN URLs
