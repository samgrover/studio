# Migration Notes

## Photography Pages (Not Yet Migrated)

The following photography-related pages were identified in the Squarespace export but have not been migrated to the Hugo site yet. This document preserves their structure information for future migration.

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

6. **Apps** (`/apps-main`)
   - Note: This appears to be a parent page for the apps section
   - The Mimi Uploader page (`/apps/mimi`) was migrated as `/apps`

7. **Buy a print** (`/prints-for-sale`)
   - Type: E-commerce or information page
   - May be related to photography galleries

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

### Priority: Asset Migration (IMMEDIATE)

**⚠️ Critical: All images are currently hosted on Squarespace CDN and must be migrated locally**

1. **Download all images from Squarespace**
   - Scan all markdown files for `images.squarespace-cdn.com` URLs
   - Download images preserving meaningful names where possible
   - Store in Hugo's `static/images/` directory (organized by content type)
   - Create mapping of old URLs to new local paths

2. **Update image references**
   - Replace all Squarespace CDN URLs with local Hugo paths
   - Update references in all blog posts
   - Update references in all static pages (especially `/apps/mimi`)
   - Verify all images load correctly

3. **Image optimization**
   - Consider image optimization for static site hosting
   - Leverage Hugo's image processing features if needed
   - Ensure responsive images for different screen sizes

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
- 39 blog posts (preserved at `/blog/YYYY/MM/DD/slug/` structure)
- 4 static pages:
  - `/apps` - Mimi Uploader product page
  - `/about` - About page
  - `/apps/mimi/mimi-privacy-policy` - Privacy Policy
  - `/apps/mimi/mimi-terms` - Terms of Service

**Not migrated (photography-related):**
- 5 photography pages (galleries/portfolios)
- 1 supporting page (apps parent)
- 1 e-commerce page (prints)

**Total items in export:**
- 42 posts
- 11 pages
- 124 attachments (images)
