# SEO and AEO Plan

**Owner:** Dave. **Written:** 2026-10-08. **Status:** active; work through the projects in order, one at a time.

**Goal:** when a fixed ops director or service manager searches Google, or asks ChatGPT, Perplexity or Gemini, for a better way to do MPIs or 3C stories, TenthGear is the answer they find. This is a marathon; this plan is the first six months.

---

## What we know (evidence, 2026-10-07)

1. **We have almost no organic presence yet.** Search Console, last 90 days: 87 clicks, 2,050 impressions. 71 of the clicks went to the homepage, nearly all on brand searches (tenthgear, ro bot, ro-bot). Nothing has been done strategically, so this is a baseline, not a verdict.
2. **The one non-brand topic with traction is warranty labor rate increases.** That post earned 912 impressions at positions 8 to 24, mostly before the 2026-10-07 rewrite. "labor rate submission" (position 9.6) and "warranty rate submission" (8.0) sit just off page one.
3. **Product-language terms have no Google volume.** Keyword Planner (US, 12 months): "speech to text MPI," "MPI with AI," "hands free technician software," "best service lane software," "AI warranty story writer" and every "warranty story" phrasing are below the reporting floor. 54 of 82 tested terms showed no volume.
4. **Buyers search with established words, mostly on the MPI side.** See the appendix. "multi point inspection" (1K to 10K), "mpi video," "multi point inspection checklist," "digital vehicle inspection" (100 to 1K each). On the story side, people search the 3C words ("concern cause correction," "complaint cause correction," "3cs automotive"), not "warranty story," and only at 10 to 100 a month.
5. **AI answer engines are a separate channel that Keyword Planner can't see.** Long conversational questions ("is there an app that turns tech voice notes into an MPI report?") have no keyword volume but are exactly where our differentiator wins.
6. **Competitors are thin on reviews and content.** myKaarma has 4 G2 reviews. Mid-tier content is mostly dormant; only Xtime (Cox research budget) and Tekion publish steadily (GTM competitive research, 2026-10).

## Strategy in one paragraph

Lead with the two wedge pillars, **self-building MPI reports** and **self-building 3C stories** (working names; see `../../../shared/product-facts.md`, Market position). Give each pillar a dedicated page titled with the words buyers already search, and surround it with guides, a free tool, and honest comparisons. The MPI pillar can win on Google and AI answers; the 3C pillar leans on AI answers, Reddit and direct outreach because its Google volume is small. The full-platform story stays secondary: "works alongside your scheduling, communication and payment tools," never a claim of breadth we don't have. Everything we publish carries something only TenthGear has: real (anonymized) stories and grades, real inspection videos, real product screenshots.

## Rules for every page

- Product facts come from `shared/product-facts.md`; brand and voice from `shared/brand.md`. External stats are verified against the primary source before shipping.
- **Dealership, said plainly.** Much DVI search volume is independent shops; every page names franchise dealership service departments so it attracts the right reader.
- **One page per topic, not per phrasing.** Variants ("voice MPI," "hands-free MPI," "AI MPI") go into headings, copy and FAQ of one page. Near-duplicate pages get treated as doorway pages.
- **A plain category sentence near the top**, e.g. "TenthGear is a voice-first MPI app for franchise dealership service departments." AI engines quote sentences like this.
- **Structured data:** SoftwareApplication on product pages, FAQPage where there is an FAQ, Article on guides.
- **Comparisons are factual, dated and sourced,** fair about where the other product is stronger, with no competitor logos. No "better than X" claims without proof.
- Visual changes get an artifact mockup with labeled options first; implement only Dave's pick.

---

## Projects

Each project ships as its own PR (or PRs) and gets checked off here.

### P1. Two pillar product pages  ← first

- [x] **`/mpi/` page** (shipped 2026-11-16, #200, `/mpi/`). Title and H1 built from searched terms ("MPI," "MPI video," "digital vehicle inspection"); "self-building" is the differentiator in the copy: the report builds itself from what the tech says in the video or voice notes; the tech reviews it. Sections: the problem (MPIs that don't get done, or get done badly), how it works (voice MPI, guided video, customer report), the time-savings and adoption benefit, dealership proof, DMS line, FAQ, Book a Demo.
- [x] **`/3c-story-writer/` page** (shipped 2026-12-15, #244, `/3c-story-writer/`). Built from board v7 with Dave's three stat picks from the Notion Stats DB (rows marked "3C page": NADA $1.9M per store, APQC 10% median rejection, attorney Criado on chargebacks); unsourced 12%, 1 hr and $200K tiles dropped. "Next: AI Story Writer" link restored on /mpi/. The Dec 18 build trigger is no longer needed. Title and H1 use the 3C words ("concern, cause, correction"); covers AI Story Writer plus the real-time grader (6 criteria for diagnostic warranty stories; see product facts for other pay types), the 7 minutes per RO claim (Story Writer scope only), fewer chargebacks, FAQ, Book a Demo.
- [x] **`/product/` becomes the hub** (2026-12-15). Rulings from the design decisions page (Dave 2026-12-15, "1 A, 2 A and C, 3 A"): /product/ is two cards (Voice MPI, 3C Story Writer) then a five-step "One RO, start to finish" strip; video sits under Voice MPI; the old three-section copy and its unsourced stats are gone. Homepage: each product section keeps its demo link with a "How ... works" link beside it, plus a two-card band after the sections. Navbar: both pages stay in the Product menu (renamed "3C Stories" to "3C Story Writer"). Old `/product/#mpi` and `#video` links in blog posts and the footer now go to `/mpi/#how`.
- [x] SoftwareApplication + FAQPage schema on both pages; add to sitemap; request indexing in Search Console. Done: /mpi/ (#200), /3c-story-writer/ (#244, 13 FAQ answers); both in the sitemap; indexing requested 2026-12-15. Checked live 2026-12-15.
- **Process:** mockup with naming and layout options → Dave picks → build → ship.
- **Status 2026-11-16:** `/mpi/` mockup approved on the design board except the step 4 device screen; see `mpi-page-design-brief.md` for locked decisions, assets and open items. 3C page mockup not started.
- **Dave inputs:** naming pick; product screenshots or short clips; any customer quote or result we can use on each page.
- **Done when:** both pages live, indexed, linked from nav, home and /product/.

### P2. AI answer and indexing groundwork

- [x] Bing Webmaster Tools: verify the site, submit the sitemap (ChatGPT search runs on Bing's index). Done 2026-12-15: tenthgear.ai imported from Search Console (dave@tenthgear.ai, Bing has view-only GSC access), `sitemap-index.xml` submitted, 10 key pages sent through URL Submission.
- [x] IndexNow on deploy, so Bing and others hear about new pages immediately. Done 2026-12-15: local build plugin `plugins/indexnow/` diffs each production build against the live `/indexnow-manifest.json` and pings api.indexnow.org with new, changed and removed URLs after the deploy goes live (previews never ping). Key file `/622cbb069e4d8be799f6c03d820fcb3e.txt`. The first production deploy sends all pages once. Results show in the Netlify deploy log (`indexnow:` lines) and in Bing Webmaster Tools > IndexNow.
- [x] `llms.txt` with the category sentences and links to the best guides (2026-11-11, `public/llms.txt`). Add the two pillar pages when P1 ships; add each new guide when it publishes. Its product facts come from `shared/product-facts.md`, so update it when those change.
- [x] Organization schema check (done 2026-10-07: alternateName, legalName) plus SoftwareApplication on the pillar pages from P1. Both pillar pages carry Organization + SoftwareApplication (checked live 2026-12-15).
- [x] **AEO baseline:** about 25 buyer questions run through ChatGPT, Perplexity and Gemini; log who gets named and cited in `docs/seo/aeo-tracker.md`. Repeat monthly. Baseline done 2026-12-15: 27 questions; ChatGPT and Gemini logged out, Perplexity in incognito. TenthGear named in 4 (ChatGPT), 5 (Gemini) and 6 (Perplexity) answers, never on the broad "best software" questions; Perplexity cites tenthgear.ai in 10.
- [x] GA4: confirm referrals from chatgpt.com, perplexity.ai and gemini.google.com are visible, and that organic demo requests are attributable. Checked 2026-12-15: all three appear by name under Traffic acquisition > Session source (90 days: chatgpt.com 15 sessions, perplexity.ai 6, gemini.google.com 1; ChatGPT citations carry `utm_source=chatgpt.com`). The only key event was `form_submit`, which mixes every form, so a `demo_request` key event now fires on each `/thank-you` page view (that page is reached only from the demo form; GA4 admin rule, no site code; counts from 2026-12-15 on, no default value). Each demo lead also carries its first referrer, landing page and blog posts read in its Netlify submission (`DemoAttribution.astro`).
- **Dave inputs:** Bing Webmaster login (Dave logs in, Claude drives).

### P3. MPI content cluster (Google + AI answers)

All link to `/mpi/`. Roughly one a week, alternating with P4.
- [x] **Multi point inspection checklist for dealerships** (shipped 2026-10-23, #153, `/blog/multi-point-inspection-checklist/`), with a printable version. Targets "multi point inspection checklist" (100 to 1K) and "mpi checklist."
- [x] **MPI video guide** (shipped 2026-10-15, #148, `/blog/mpi-video-guide/`): what to say and show, shot list, customer approval angle. Targets "mpi video" (100 to 1K), "vehicle inspection video." Builds on the existing inspection-video post.
- [x] **Digital vehicle inspection for dealerships:** (shipped 2026-12-10 as `/digital-vehicle-inspection-software/`, #229) what a DVI should do, how dealership needs differ from independent shops. Targets "digital vehicle inspection," "DVI software."
- [x] **What is a multi point inspection** (shipped 2026-12-05, #216, `/blog/what-is-a-multi-point-inspection/`; definition page for the 1K to 10K head term and for AI answers).
- [x] Refresh `mpi-completion-rate-revenue` to link into the cluster (2026-12-15: now links to `/mpi/`, the checklist, the definition page, the MPI video guide and the DVI page).

### P4. 3C stories and warranty content cluster

All link to `/3c-story-writer/` (warranty rate pieces link to the labor rate post).
- [x] **Concern, cause, correction: how to write a 3C story,** (shipped 2026-11-20, #210, as `/blog/what-are-the-3cs-on-a-repair-order/` plus `/blog/how-to-write-a-warranty-story-examples/`) with examples by repair type. Targets "concern cause correction," "complaint cause correction," "3cs automotive."
- [ ] **3C example library:** anonymized real stories, before and after, with grades. Our strongest proof asset; needs Dave's OK on which customer data can be used.
- [x] **Warranty chargebacks: why they happen and how documentation prevents them.** Refresh `reduce-warranty-claim-denials` (position 26) into this cluster. (Post shipped 2026-11-20, #210, `/blog/warranty-chargebacks/`; denials post linked to chargebacks, 3Cs, story examples and the audit playbook 2026-12-15.)
- [x] **Labor rate cluster follow-ups** (existing traction; submission section and checklist in `/blog/warranty-labor-rate-reimbursement/`, parts markup page shipped 2026-11-09 as `/blog/warranty-parts-markup-increase/`): a "labor rate submission" section or page (position 8 to 10 today); a warranty parts markup increase page (position 48 today).
- [ ] **Automaker-specific story guides** (Ford, GM, Stellantis, Toyota, Honda, Hyundai/Kia), one at a time, each verified against primary sources like the state lookup.

### P5. Free tools (link magnets)

- [x] **Warranty Story Checker:** paste a story, get a basic grade. Live at `/warranty-story-checker/` since 2026-11-12 (#172); cost and abuse limits settled in that build. Promotion parked by Dave 2026-11-19.
- [ ] **Effective labor rate calculator** on or beside the ELR post ("calculate effective labor rate" ranks 18 to 28 today).
- [x] Printable MPI checklist (shipped with the checklist post, #153).

### P6. Comparisons and "works alongside" pages

- [x] TenthGear vs Pencilwrench, /tenthgear-vs-pencilwrench/ (shipped 2026-12-07; Pencilwrench is the main 3C competitor. Re-check its sources before each NADA; if the 18/22 vs 9/22 score changes, regenerate the share image from mockups/vs-pencilwrench/og/)
- [ ] **Next after the 3C story writer page ships:** "Best warranty story software" roundup (Dave, 2026-12-11; Gurinder's idea). The warranty-side twin of the Best DVI Software post; links to /tenthgear-vs-pencilwrench/ and the 3C page. Same rules as the DVI roundup: dated, sourced, fair. **Trigger:** a cloud scheduled task drafts it as a PR Jan 4 (held if the 3C page has not shipped) and emails Dave; target live Jan 8.
- [ ] TenthGear vs ChatGPT for 3C stories
- [ ] TenthGear vs WarrantyWriter
- [ ] TenthGear vs TruVideo (inspection video)
- [ ] Xtime Inspect vs TenthGear; myKaarma MPI vs TenthGear (scoped to the MPI and video overlap only)
- [ ] Works alongside Xtime / myKaarma / Dealer-FX (scheduling, communications and payments stay with them)
- **Dave inputs:** appetite for naming myKaarma and Xtime directly; any first-hand competitive facts.

### P7. DMS integration pages and partner listings

- [ ] One page per DMS (10, per product facts), only with real per-DMS details: what syncs, where the story lands, setup. No templated pages.
- [ ] Listings in DMS partner marketplaces (CDK Fortellis, Reynolds RCI, Tekion, others as available).
- **Dave inputs:** per-DMS integration facts; partner program status for each.

### P8. Off-site authority (ongoing, mostly Dave-led)

- [ ] G2 and Capterra listings; ask customers for reviews (target 10 each).
- [ ] Consistent entity facts on Crunchbase, LinkedIn and Wikidata: "TenthGear (formerly RO-bot), voice-first AI for dealership service departments."
- [ ] Promote the state labor rate lookup to state dealer associations, 20 Groups and fixed-ops newsletters.
- [ ] Trade press guest articles (CBT News, Fixed Ops Journal) and podcast guest spots.
- [ ] YouTube: a real MPI walkthrough and a "how to write a 3C story" video.
- [ ] Reddit: continue the GTM program; link to guides where genuinely useful.

### P9. Original research

- [ ] A report from anonymized grading data (for example, the most common reasons stories fall short, by repair type). Trade press and AI engines cite proprietary numbers for years. Needs customer data-use clearance.

---

## Measurement

| What | Where | When |
|---|---|---|
| Impressions, clicks and position for pillar and cluster terms | Search Console | Monthly |
| Rank for each page's primary keyword | `docs/seo/keyword-tracker.md` | Quarterly |
| Who AI engines name and cite for the 25 baseline questions | `docs/seo/aeo-tracker.md` | Monthly |
| Referrals from AI engines; organic demo requests | GA4 | Monthly |
| Keyword volumes for new topics | Keyword Planner (plan saved in the RO-bot Ads account, 2026-10-07) | Before each new cluster |

## Open decisions for Dave

1. Public names for the two pillars (P1 mockup will show options).
2. Pillar page URLs.
3. Which customer stories, videos and results can be used, anonymized or named (P1, P4, P9).
4. Whether the Story Checker can call the real grader from the public site (P5).
5. How directly to name myKaarma and Xtime (P6).

---

## Appendix: Keyword Planner results (US, last 12 months, pulled 2026-10-07)

Ranges only (no active campaign). Terms not listed showed no measurable volume.

| Term | Monthly searches | Competition |
|---|---|---|
| multi point inspection | 1K to 10K | Low |
| vehicle inspection report | 1K to 10K | High (likely mostly consumers) |
| multi point inspection checklist | 100 to 1K | High |
| mpi video | 100 to 1K | Low |
| digital vehicle inspection | 100 to 1K | Low |
| digital vehicle inspection software | 100 to 1K | Medium |
| vehicle inspection app | 100 to 1K | Low |
| mpi app, mpi software, mpi report, mpi checklist, video mpi | 10 to 100 each | Low |
| digital multi point inspection, dvi app | 10 to 100 each | Low |
| dvi software | 10 to 100 | Medium |
| vehicle inspection video | 10 to 100 | Low |
| ai vehicle inspection | 10 to 100 | Medium |
| complaint cause correction, concern cause correction, 3cs automotive | 10 to 100 each | Low |
| warranty chargeback | 10 to 100 | Low |
| service lane software | 10 to 100 | High |
| dealership service software | 10 to 100 | High |
| service department software, service lane technology | 10 to 100 each | Medium |
| xtime inspect, cdk service edge | 10 to 100 each | Low |

No measurable volume (selection): speech to text MPI, MPI with AI, MPI video with AI, inspection video with AI, hands free technician software, voice first technician apps, AI first service lane tools, best service lane software, warranty story writer, AI warranty story writer, how to write a warranty story, warranty story examples, 3C story generator, technician notes software, dictation software for mechanics, xtime alternative, mykaarma alternative, truvideo alternative.
