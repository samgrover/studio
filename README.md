# Sam Grover Studio - Hugo Site

This is the Hugo-based static site for samgrover.studio, migrated from Squarespace.

## Migration Status

**Migration finished December 1, 2026.** The site is live on GitHub Pages and Squarespace is cancelled (the account ends January 15, 2027).

| Phase | Status |
|---|---|
| Blog posts and static pages | ✓ Done (January 4, 2026) |
| Images moved off Squarespace CDN | ✓ Done (January 4, 2026) |
| Photography pages | Not migrating here; moving to samgrover.com |
| Theme styling | First pass done (December 1, 2026); full styling is the next priority |
| Hosting / deployment | ✓ Done (December 1, 2026): GitHub Pages via Actions; every push to `main` deploys |
| DNS cutover | ✓ Done (December 1, 2026): DNS at Hover points to GitHub Pages; HTTPS enforced |
| Cancel Squarespace | ✓ Done (December 1, 2026); account ends January 15, 2027 |

The January 4, 2026 export is still current: no content has been added on Squarespace since then.

### What's Been Migrated

✓ **41 blog posts** (23 remain after the December 1, 2026 removal below) - Every published post, each at its exact original Squarespace URL (set with `url:` in front matter, e.g. `/blog/2023/4/20/new-version-of-mimi-uploader-is-out-/`)

✓ **5 static pages:**
- `/apps` - Apps listing page
- `/apps/mimi` - Mimi Uploader product page
- `/about` - About page
- `/apps/mimi/mimi-privacy-policy` - Privacy Policy
- `/apps/mimi/mimi-terms` - Terms of Service

✓ **108 images** - Downloaded from the Squarespace CDN into `static/images/`. No content references the CDN anymore.

On 2026-12-01 the 18 photography and personal posts, and the 98 images only they used, were removed (moved to samgrover.com; old URLs not redirected, Sam's choice). 23 posts and 10 images remain. Then 8 Mimi screenshots that older posts loaded from samgrover.com/uploads/ (Micro.blog paths, broken since samgrover.com left Micro.blog) were copied from samgrover.micro.blog/uploads/ into `static/images/` (18 images).

### Not Migrating to This Site

The photography pages will move to Sam's personal site (samgrover.com) instead of this one (decided November 15, 2026). Details are in `MIGRATION_NOTES.md`:
- `/black-and-white` - B&W street photography
- `/color` - Color street photography
- `/photo-essays` - Photo essay collection
- `/makers/vania-vananina` - Photo essay
- `/makers-of-color` - Photo project index
- `/prints-for-sale` - Print sales page

## Site Structure

```
content/
├── blog/              # Blog posts (39 markdown files)
├── apps.md            # Apps listing page
├── about.md           # About page
└── apps/
    ├── mimi.md        # Mimi Uploader product page
    └── mimi/
        ├── mimi-privacy-policy.md
        └── mimi-terms.md
static/images/         # Images downloaded from Squarespace
assets/css/extended/   # Custom CSS on top of PaperMod
themes/PaperMod/       # Local copy of the theme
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
- **Theme:** PaperMod (local copy in `themes/PaperMod/`)
- **Permalink structure:** Blog posts use `/blog/:year/:month/:day/:slug/` pattern

## Migration Tools

**Conversion script:** `convert_squarespace.py`
- Parses Squarespace WordPress XML export
- Converts HTML to Markdown
- Generates Hugo front matter
- Creates proper directory structure

**Image script:** `migrate_images.py`
- Downloads Squarespace CDN images referenced in content into `static/images/`
- Rewrites the references to local paths

**Source data:** `Squarespace-Wordpress-Export-01-04-2026.xml`

**Migration notes:** `MIGRATION_NOTES.md` - Details on unmigrated pages and future tasks

## Next Steps

In priority order:

- [ ] Finish the site styling. A first pass (December 1, 2026) copied the old Squarespace look; the full design is the next high-priority item
- [ ] Delete the Squarespace site by **January 1, 2027**, two weeks before the subscription ends on January 15, 2027 (the account is already cancelled)
- [ ] Add `static/safari-pinned-tab.svg`, a single-colour vector version of the logo. PaperMod links to it but it doesn't exist yet (low priority)

## Notes

- All original URLs are preserved to avoid breaking existing links
- Styling has a first pass (`assets/css/extended/studio.css`); the full design is still to do
