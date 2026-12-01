# Adding a Featured Wedding post (NA Studios)

1. Pick a wedding (see the scheduled-task prompt for rules) and choose ~30–34 photos that tell the day in order.
2. Process images (python3 + PIL, WebP supported):
   - `ImageOps.exif_transpose`, convert RGB.
   - **Remove the AMERNABULSI.COM watermark**: crop the bottom 5% of landscape images and 3.5% of portrait images. Check one landscape + one portrait afterwards.
   - Save two sizes into `featured-weddings/<slug>/img/`: `NAME.webp` (1600px wide landscape / 1100px wide portrait, q78, method 6) and `NAME-800.webp` (800px wide).
   - NAME = `<venue-slug>-wedding-NN-<what-it-shows>` (NN = display order, 01 = hero).
   - Write `_build/<venue-slug>_meta.json`: list of `{"n": original_number, "file": NAME, "w": W, "h": H, "orient": "l"|"p"}` in display order (sizes of the large file).
3. Add a new dict to `POSTS` in `_build/build_blog.py` (copy the Paletta one as a template). Every string field must be specific to the new wedding: slug, meta, title (<= 70 chars), h1, desc (<= 160 chars), card, couple, venue, city, city_page, address, ceremony, date_iso/date_h (EXIF DateTimeOriginal), published (today), intro, captions (one per image, in order), chapters, guide (venue photo guide + planning section with ids matching guide_toc), guide_toc, faq (5–6 Q&A), hero, cta_img, keywords, venue_place (schema Place with address; geo only if verified).
4. Only state facts that are visible in the photos or verified on the web. Never invent names, relationships, quotes or cultural/religious details.
5. `python3 _build/build_blog.py .` then add the post URL to `sitemap.xml`, and link to the post from the matching city page if the venue is mentioned there (edit `_build/build_cities.py`, then `python3 _build/build_cities.py .`).
6. Render-check locally, commit, push to `main` (Netlify deploys automatically in ~1 minute), confirm the live URL loads.
