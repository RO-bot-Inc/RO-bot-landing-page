# /digital-vehicle-inspection-software/ page (promo video landing page)

**Shipped 2026-12-10 (#229).** The live source is `src/pages/digital-vehicle-inspection-software.astro` and `public/dvi/`; board v2 holds Dave's edits. The table and workflow below were folded in (the table became paper vs digital vs TenthGear).

Source: Gurinder's "Promo Video Copy" email (2026-12-01) and his copy doc "TenthGear Promo Video Landing Page: Copy Draft".
Board: https://claude.ai/artifact/2H3Di2suE2A6zEgKmZyzHA (board/project is the published source).

Video: ~/Desktop/TenthGear Promo VIdeo/This_Is_TenthGear.mp4. Web encode (not committed, 15 MB):
`ffmpeg -i This_Is_TenthGear.mp4 -vf scale=1280:-2 -c:v libx264 -crf 26 -preset slow -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 128k web.mp4`
Poster: "movie thumbnail.png" cropped to 16:9. Stills in frames/ are taken at 57s, 84.5s, 101s, 113s, 120.5s.

## Add when building the page: content from the held-back DVI article

Dave, Dec 10: Gurinder's "What Is a Digital Vehicle Inspection?" article was held back from blog batch 2 (website #227) because it competed with this page and the live "Best DVI Software" post. Fold its two new parts into this page:

1. The **paper MPI vs. digital inspection** comparison table (5 rows: how it's recorded, what the customer sees, proof, tracking completion, declined work).
2. The **6-step "how it works on the service drive"** workflow.

Text of both: Notion "Email catch-up (Nov 9 to Dec 7)" page, toggle "Held back: What Is a DVI? parts to reuse on the promo page". Full draft: https://docs.google.com/document/d/1N20hCgRa6KbnB85a4H65m9flYyRkII3W65qgh8mvZgY/edit (its TenthGear paragraph's video claim is outdated: findings now place themselves on the report).
