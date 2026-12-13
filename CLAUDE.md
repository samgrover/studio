# CLAUDE.md

<!-- catalog: Hugo static site for samgrover.studio, live on GitHub Pages since its migration off Squarespace (done 2026-12-01); styling pending. -->

Hugo static site for samgrover.studio, migrated from Squarespace (migration finished 2026-12-01). See `README.md` for status and `MIGRATION_NOTES.md` for details on what remains.

## Purpose (decided 2026-12-01)

samgrover.studio is about Sam's products: apps (currently Mimi Uploader) and future products, and posts about them. Photography and personal posts don't belong here. They were moved to samgrover.com (tracked in `~/Projects/samgroverdotcom/CLAUDE.md` under "Photography posts from samgrover.studio"). Old studio URLs of moved posts are allowed to break; no redirects (Sam, 2026-12-01). The photography paragraph was removed from the About page on 2026-12-01.

## Current state (as of 2026-12-01)

- Done: 41 published blog posts (23 after the removal below), 5 static pages, 108 images in `static/images/` (117 references; some images are used more than once).
- On 2026-12-01 the 18 photography and personal posts, and the 98 images only they used, were removed (moved to samgrover.com; old URLs not redirected, Sam's choice). 23 posts and 10 images remain. Then 8 Mimi screenshots that older posts loaded from samgrover.com/uploads/ (Micro.blog paths, broken since samgrover.com left Micro.blog) were copied from samgrover.micro.blog/uploads/ into `static/images/` (18 images).
- Live: samgrover.studio is served from GitHub Pages with HTTPS (DNS at Hover moved 2026-12-01; Fastmail email records left unchanged).
- Squarespace: cancelled by Sam on 2026-12-01, after the live site was verified (all 41 old post URLs load). The account ends 2027-01-15; nothing on samgrover.studio or samgrover.com loads files from Squarespace.
- Known gap: the old feed URL `/blog?format=rss` can't be served on GitHub Pages (query strings are ignored); the feed is now `/blog/index.xml`.
- Styling: first pass done 2026-12-01 (see `studio.css` under Layout). Post dates are stored in Pacific time with an offset (e.g. `2017-12-06T19:53:25-08:00`) so they display as they did on Squarespace and match the dates in the old URLs.
- Favicon (added 2026-12-01): the Squarespace-era logo. Source is `static/logo.png` (332 px), which is also the sidebar logo; `static/favicon.ico`, `favicon-16x16.png`, `favicon-32x32.png` and `apple-touch-icon.png` are generated from it. Regenerate all four if the logo changes. PaperMod also links `safari-pinned-tab.svg`, which doesn't exist (it would need a single-colour vector version of the logo).
- Photography pages (Black & White, Color, Photo Essays, Vania Vananina, Makers of Color, Prints for Sale) are **not** being migrated here. Sam decided on 2026-11-15 to move them to samgrover.com; that work is tracked in `~/Projects/samgroverdotcom/CLAUDE.md`. All 118 B&W and Color photos are already on Flickr (matched 2026-11-15), so nothing needs saving from Squarespace for them. Vania Vananina, Makers of Color and Photo Essays images are not being migrated.
- The January 4, 2026 export is still current; Sam confirmed no new content was added on Squarespace since.

## To-do (as of 2026-12-13, in priority order)

1. **Styling** (next, high priority): the first pass from 2026-12-01 is a starting point, not the final design.
2. **Delete the Squarespace site** by **2027-01-01**, two weeks before the subscription ends (2027-01-15). The account is already cancelled; this removes the site itself. Nothing on either site loads from Squarespace, and the January 4, 2026 export is in this repo.
3. **`safari-pinned-tab.svg`** (low priority): PaperMod links to it, but it needs a single-colour vector version of the logo in `static/`.

Done: hosting and deployment (GitHub Pages, 2026-12-01).

## Layout

- `hugo.toml` - site config, menu, and permalinks (`/blog/:year/:month/:day/:slug/`, used only by new posts).
- Every migrated post has a `url:` field holding its exact Squarespace path, which uses unpadded month and day (`/blog/2023/4/20/new-version-of-mimi-uploader-is-out-/`). Don't remove these; they keep old links working. Link between posts using those paths.
- `content/` - Markdown content. `apps.md` is the apps listing; `apps/mimi.md` is the Mimi page.
- `static/images/` - images downloaded from Squarespace.
- `assets/css/extended/studio.css` - the site design (started 2026-12-01), modelled on the old Squarespace site: fixed left sidebar with logo, two link groups, copyright and social icons, beside a 640px text column; Squarespace's colours; light mode only. `custom.css` holds the older image-sizing rules.
- `layouts/partials/header.html` - the sidebar (replaces PaperMod's top bar). Its two link groups are `menu.main` and `menu.secondary` in `hugo.toml`; social links are `params.socialIcons`.
- `layouts/_default/list.html` - list pages (home, `/blog/`, tags) show each post in full, five per page (`pagination.pagerSize` in `hugo.toml`), with "Newer posts" / "Older posts" links. Replaces PaperMod's summary cards.
- `layouts/partials/post_meta.html` - shows the date only (PaperMod's version also showed the author, which is an email address in migrated posts).
- `static/logo.png` - the site logo, also the favicon source.
- `static/fonts/` - self-hosted Figtree (SIL OFL, licence in `OFL.txt`), standing in for the old site's Proxima Nova, which was licensed through Squarespace.
- `themes/PaperMod/` - local copy of the theme, committed to the repo.
- `Squarespace-Wordpress-Export-01-04-2026.xml` - source export.
- `archive/` - text of pages not published here, saved as Markdown: `vania-vananina.md` and `makers-of-color.md` (photo placeholders mark where each photo appeared, with its original filename). Sam has the Vania Vananina photos himself (2026-12-01).
- `convert_squarespace.py` - converts the export to Hugo Markdown (skips photography pages). Don't re-run it over `content/`: it names files by slug alone (posts sharing a slug overwrite each other), doesn't write `url:`, drops video embeds, and would undo the image rewrites.
- `migrate_images.py` - downloads Squarespace CDN images and rewrites references.

## Working here

- Build: `hugo` (output in `public/`, which is gitignored). Preview: `hugo server`.
- Keep original Squarespace URLs working; existing links must not break. Exception: Sam decided on 2026-12-01 that the old photography page URLs (`/black-and-white`, `/color`, `/photo-essays`, `/makers-of-color`, `/makers/vania-vananina`, `/prints-for-sale`) may break; no redirects.
- Prefer overrides in `layouts/` and `assets/` over editing `themes/PaperMod/` directly.
- `themes/PaperMod/` must be plain files, with no `.git` folder inside. Until 2026-12-01 it was committed as a bare submodule pointer, so GitHub Actions built the site without a theme and published only the RSS feed. When updating the theme, copy the files in; don't clone into place.
- Deploys: pushing to `main` runs `.github/workflows/hugo.yml`, which builds with Hugo and publishes to GitHub Pages. Keep its `HUGO_VERSION` in step with the local `hugo version`.
- Keep `README.md`, `MIGRATION_NOTES.md`, and this file updated as migration phases complete.
- Repo: `github.com/samgrover/studio`. Images count toward repo size, so keep an eye on it when adding galleries (177 MB as of January 2026).
