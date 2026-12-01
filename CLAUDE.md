# CLAUDE.md

<!-- catalog: Hugo static site for samgrover.studio, being migrated off Squarespace (blog done; styling, hosting, and DNS pending). -->

Hugo static site for samgrover.studio, migrated from Squarespace. See `README.md` for status and `MIGRATION_NOTES.md` for details on what remains.

## Deadline

Squarespace renews on **January 15, 2027**. The goal is to be live on the Hugo site well before then (target: a few weeks after November 15, 2026). Cancel Squarespace only after DNS has moved and the new site is verified.

## Current state (as of 2026-12-01)

- Done: 39 blog posts, 5 static pages, 108 images in `static/images/` (117 references; some images are used more than once).
- Hosting: done 2026-12-01 (GitHub Pages; served at samgrover.com/studio/ until DNS moves, where root-relative images and links break).
- Next: DNS cutover, then theme styling.
- Photography pages (Black & White, Color, Photo Essays, Vania Vananina, Makers of Color, Prints for Sale) are **not** being migrated here. Sam decided on 2026-11-15 to move them to samgrover.com; that work is tracked in `~/Projects/samgroverdotcom/CLAUDE.md`. All 118 B&W and Color photos are already on Flickr (matched 2026-11-15), so nothing needs saving from Squarespace for them. Vania Vananina, Makers of Color and Photo Essays images are not being migrated.
- `samgrover.studio` DNS still points to Squarespace.
- The January 4, 2026 export is still current; Sam confirmed no new content was added on Squarespace since.

## Layout

- `hugo.toml` - site config, menu, and permalinks (`/blog/:year/:month/:day/:slug/`).
- `content/` - Markdown content. `apps.md` is the apps listing; `apps/mimi.md` is the Mimi page.
- `static/images/` - images downloaded from Squarespace.
- `assets/css/extended/custom.css` - custom CSS layered on PaperMod.
- `layouts/` - empty; put template overrides here rather than editing the theme.
- `themes/PaperMod/` - local copy of the theme, committed to the repo.
- `Squarespace-Wordpress-Export-01-04-2026.xml` - source export.
- `convert_squarespace.py` - converts the export to Hugo Markdown (skips photography pages).
- `migrate_images.py` - downloads Squarespace CDN images and rewrites references.

## Working here

- Build: `hugo` (output in `public/`, which is gitignored). Preview: `hugo server`.
- Keep original Squarespace URLs working; existing links must not break. Exception: Sam decided on 2026-12-01 that the old photography page URLs (`/black-and-white`, `/color`, `/photo-essays`, `/makers-of-color`, `/makers/vania-vananina`, `/prints-for-sale`) may break; no redirects.
- Prefer overrides in `layouts/` and `assets/` over editing `themes/PaperMod/` directly.
- `themes/PaperMod/` must be plain files, with no `.git` folder inside. Until 2026-12-01 it was committed as a bare submodule pointer, so GitHub Actions built the site without a theme and published only the RSS feed. When updating the theme, copy the files in; don't clone into place.
- Deploys: pushing to `main` runs `.github/workflows/hugo.yml`, which builds with Hugo and publishes to GitHub Pages. Keep its `HUGO_VERSION` in step with the local `hugo version`.
- Keep `README.md`, `MIGRATION_NOTES.md`, and this file updated as migration phases complete.
- Repo: `github.com/samgrover/studio`. Images count toward repo size, so keep an eye on it when adding galleries (177 MB as of January 2026).
