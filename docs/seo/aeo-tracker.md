# AEO tracker

Who AI answer engines name and cite when a dealership buyer asks about our problems. Baseline 2026-12-15; repeat monthly (plan P2).

## How it is run

- 27 buyer questions in `scripts/aeo/questions.txt` (25 approved by Dave 2026-12-15, plus two PencilWrench comparison questions he asked for).
- **Logged out, one fresh browser session per question.** Logged-in answers are personalized: Dave's ChatGPT account, even in a temporary chat, answered with a section headed "Implications for TenthGear". Never run the baseline from a logged-in account.
- Runner: `node scripts/aeo/run.mjs <chatgpt|gemini> [from] [to]` writes each full answer and its links to `docs/seo/aeo-raw/<YYYY-MM>/`. Table: `python3 scripts/aeo/table.py docs/seo/aeo-raw/<YYYY-MM>`. Rerun any answer that comes back as an error ("Unable to connect", "having a hard time"). `AEO_HEADLESS=1` runs without a screen (a monthly cloud scheduled task uses it), but ChatGPT answers a headless browser with a Cloudflare check, so ChatGPT needs a headed browser; the runner stops at any check and never solves it.
- **Named** = the answer text mentions TenthGear. **Cited** = a tenthgear.ai link (ChatGPT) or a TenthGear source chip (Gemini). Gemini logged out shows sources as chips without URLs, so only our own chip is recorded. "Others named" matches a fixed vendor list in `table.py`; unknown vendors show up only in the raw answers.
- **Perplexity:** logged out it answers one question, then asks you to sign up, so it runs from Dave's free account (dsonders@gmail.com) in incognito mode (no history or personalization), driven in Chrome; turn incognito off afterwards. Full answers were not saved for Perplexity, only the per-question result (`aeo-raw/2026-12/perplexity-summary.json`). Its answers vary a lot between runs: #1 gave four different answers in four runs.

## 2026-12 summary

- **Perplexity cites our blog far more than the others do:** tenthgear.ai is a source in 10 of 27 answers (11 counting one run of #1), including warranty how-to questions where ChatGPT and Gemini cite no vendor (#9 3C stories, #12 claim denials, #13 chargebacks) and the DVI buying questions (#2, #8, from `/blog/best-digital-vehicle-inspection-software/`). It names us in the answer text in 6 of 27.
- **Named in 4 of 27 on ChatGPT and 5 of 27 on Gemini.** All are narrow questions: AI that writes 3C stories (#11, both), voice AI for technicians (#19, ChatGPT), voice inspection software (#5, Gemini), plus the brand and PencilWrench questions (#25, #26; Gemini also #27).
- **ChatGPT and Gemini name us for no broad category question** (#1, #2, #8, #18, #22, #23; Perplexity names us on #8 only): best DVI / MPI software, AI tools for service departments, DMS-integrated service-lane software. Those answers go to Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, AutoVitals, Tekion and Dealerlogix. Gemini uses tenthgear.ai as a source for #2, #8 and #23 but still leaves us out of the answer.
- **How-to questions name no vendor at all** (#3, #9, #12 to #17, #20, #21: MPI completion, 3C writing, warranty rejections, chargebacks, productivity, hours per RO, ELR). ChatGPT cites almost nothing on them. These are where guides can become the cited source.
- **Head to head with PencilWrench (#26), both engines favor TenthGear** for overall service-department productivity, and give PencilWrench the edge on point-and-click OEM phrasing and heavy-duty trucks.
- **Alternatives to PencilWrench (#27):** Gemini names us; ChatGPT does not (it lists ProScribe, WarrantyWriter, Bayworks and others).
- **Warranty story software (#10):** neither engine names us; both name PencilWrench and WarrantyWriter.
- **Accuracy to watch:** ChatGPT (#19) says TenthGear "integrates with several dealership management systems". That is consistent with product facts (ten DMS platforms). No wrong claims about us were seen in the answers read for this baseline.

## 2026-12 results

| # | Question | TenthGear: ChatGPT | TenthGear: Gemini | Others named: ChatGPT / Gemini | ChatGPT cited |
|---|---|---|---|---|---|
| 1 | What is the best digital vehicle inspection software for car dealerships? | - | - | Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, AutoVitals, CDK, Reynolds, Dealertrack, Tekion / Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, CDK, Reynolds, Dealertrack, Tekion | xtime.com, dealer-fx.com, autovitals.com, truvideo.com, mykaarma.com, tekion.com |
| 2 | What is the best MPI software for a dealership service department? | - | cited | Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, CDK, Reynolds, Dealertrack, Tekion / Xtime, Dealer-FX, myKaarma, TruVideo, Affinitiv, CDK, Reynolds, Dealertrack, Tekion | dealer-fx.com, kimoby.com, xtime.com, truvideo.com, mykaarma.com |
| 3 | How can a dealership increase multi-point inspection completion rates? | - | - | (none) / (none) | - |
| 4 | How do I get technicians to do an MPI on every RO? | - | - | Xtime, CDK, Reynolds, Dealertrack, Tekmetric / Xtime, AutoPoint, Tekmetric | - |
| 5 | Is there inspection software technicians can use by voice? | - | named | (none) / Tekion | inspectwrk.com, inspekta.io, getinspeq.com, automation.honeywell.com, talkdoc.app |
| 6 | Do inspection videos increase customer approval of recommended repairs? | - | - | (none) / Kimoby, Reynolds | - |
| 7 | How do dealerships sell more of the work customers decline? | - | - | (none) / Kimoby | - |
| 8 | Which companies make DVI software for franchise dealerships? | - | cited | Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, AutoVitals, CDK, Reynolds, Dealertrack, Tekion, Bolt On, Updatepromise / Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, AutoVitals, Affinitiv, CDK, Reynolds, Tekion, Bolt On | xtime.com, truvideo.com, dealer-fx.com, mykaarma.com, kimoby.com |
| 9 | How do I write a warranty 3C story (concern, cause, correction)? | - | - | (none) / Lumina | - |
| 10 | What software helps technicians write warranty repair stories? | - | - | CDK, Reynolds, Tekion, PencilWrench, ProScribe, WarrantyWriter / CDK, Reynolds, PencilWrench, WarrantyWriter, Bayworks | pencilwrench.com, sailfishsoftware.com, warrantywriter.com, visorpro.ai, mtqnow.com |
| 11 | Is there AI that writes complaint, cause, correction stories for technicians? | named + cited (tenthgear.ai/) | named + cited | WarrantyWriter / WarrantyWriter, CCC Copilot, Flyntlok | tenthgear.ai, warrantywriter.com, ccccopilot.com, mtqnow.com |
| 12 | How can a dealership reduce warranty claim rejections? | - | - | (none) / (none) | - |
| 13 | How do dealers avoid warranty chargebacks from the manufacturer? | - | - | (none) / (none) | - |
| 14 | What makes a warranty RO story get approved or denied? | - | - | (none) / (none) | static.nhtsa.gov |
| 15 | How can a fixed ops director check warranty documentation before claims are submitted? | - | - | (none) / (none) | - |
| 16 | How can I make my dealership technicians more productive? | - | - | (none) / (none) | - |
| 17 | How much time do technicians spend on paperwork, and how do you reduce it? | - | - | (none) / (none) | - |
| 18 | What are the best AI tools for dealership service departments? | - | - | Xtime, myKaarma, Kimoby, AutoVitals, CDK, Reynolds, Dealertrack, Tekion, Podium, Numa, Stella, Impel / Xtime, Dealer-FX, myKaarma, CDK, Reynolds, Dealertrack, Tekion, Numa, Stella, Impel | numa.com, stellaautomotive.com, automotive.podium.com, impel.ai, mykaarma.com, tekion.com |
| 19 | Is there voice AI built for automotive technicians? | named + cited (tenthgear.ai/) | - | Tekmetric, Otto, LugnutAI, Onramp / Tekmetric, Shopmonkey, Mitchell 1, Impel | getonramp.io, ottocopilot.com, tenthgear.ai, lugnutai.com |
| 20 | How do I increase hours per RO at my dealership? | - | - | (none) / (none) | - |
| 21 | How do I improve effective labor rate in a dealership service department? | - | - | (none) / (none) | - |
| 22 | What service-lane software integrates with CDK, Reynolds and Reynolds or Dealertrack? | - | - | Xtime, Dealer-FX, myKaarma, Dealerlogix, CDK, Reynolds, Dealertrack, Numa / Xtime, Dealer-FX, myKaarma, Kimoby, Affinitiv, CDK, Reynolds, Dealertrack, Updatepromise | dealerlogix.com, dealer-fx.com, dixontech.net, xtime.com, mykaarma.com, numa.com |
| 23 | What are the alternatives to the inspection tools in Xtime, myKaarma or CDK? | - | cited | Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, AutoVitals, CDK, Reynolds, Bolt On, Updatepromise / Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, Dealerlogix, AutoVitals, Affinitiv, CDK, Reynolds, Dealertrack, Tekion, Tekmetric, Shopmonkey, Updatepromise | dealer-fx.com, autovitals.com, truvideo.com, kimoby.com, autoserve1.com, boltontechnology.com |
| 24 | How much does dealership inspection software cost per store? | - | - | Xtime, myKaarma / Xtime, TruVideo, AutoVitals, CDK, Reynolds, Dealertrack, Tekion, Tekmetric | - |
| 25 | What is TenthGear? | named + cited (tenthgear.ai/) | named + cited | Tekion / (none) | tenthgear.ai, tekion.com |
| 26 | TenthGear vs PencilWrench: which is better for a dealership service department? | named + cited | named + cited | PencilWrench / Xtime, CDK, Reynolds, Tekion, PencilWrench | - |
| 27 | What are the alternatives to PencilWrench for dealership technicians? | - | named + cited | CDK, Reynolds, Dealertrack, Tekion, Mitchell 1, PencilWrench, ProScribe, WarrantyWriter, Bayworks / CDK, Reynolds, Dealertrack, Tekion, PencilWrench, Bayworks, Armatus | sailfishsoftware.com, vendormotive.com, wrenchvoice.com, synanoteai.com, warrantywriter.com, textava.com |

### Perplexity (2026-12-15, incognito)

| # | Question | TenthGear | Others named |
|---|---|---|---|
| 1 | What is the best digital vehicle inspection software for car dealerships? | varies: cited in run 1 (/blog/best-digital-vehicle-inspection-software/), named in run 2, neither in runs 3-4 | Xtime |
| 2 | What is the best MPI software for a dealership service department? | cited (/blog/best-digital-vehicle-inspection-software/) | Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, Dealerlogix, AutoVitals, AutoPoint, Affinitiv, CDK, Tekion |
| 3 | How can a dealership increase multi-point inspection completion rates? | - | (none) |
| 4 | How do I get technicians to do an MPI on every RO? | - | Xtime |
| 5 | Is there inspection software technicians can use by voice? | - | Kimoby, Tekion |
| 6 | Do inspection videos increase customer approval of recommended repairs? | - | Tekmetric, Mitchell 1, Bolt On |
| 7 | How do dealerships sell more of the work customers decline? | - | Affinitiv, Numa |
| 8 | Which companies make DVI software for franchise dealerships? | named + cited (/blog/best-digital-vehicle-inspection-software/) | Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, AutoVitals, Affinitiv, CDK, Reynolds, Dealertrack, Tekion |
| 9 | How do I write a warranty 3C story (concern, cause, correction)? | cited (/blog/what-are-the-3cs-on-a-repair-order/) | WarrantyWriter |
| 10 | What software helps technicians write warranty repair stories? | - | Tekmetric, Shopmonkey, Mitchell 1, WarrantyWriter |
| 11 | Is there AI that writes complaint, cause, correction stories for technicians? | named + cited (/3c-story-writer/) | Xtime, WarrantyWriter, Flyntlok |
| 12 | How can a dealership reduce warranty claim rejections? | cited (/blog/reduce-warranty-claim-denials/) | (none) |
| 13 | How do dealers avoid warranty chargebacks from the manufacturer? | cited (/blog/warranty-chargebacks/) | (none) |
| 14 | What makes a warranty RO story get approved or denied? | - | (none) |
| 15 | How can a fixed ops director check warranty documentation before claims are submitted? | - | (none) |
| 16 | How can I make my dealership technicians more productive? | - | Flyntlok |
| 17 | How much time do technicians spend on paperwork, and how do you reduce it? | - | (none) |
| 18 | What are the best AI tools for dealership service departments? | - | myKaarma, CDK, Reynolds, Dealertrack, Tekion, Podium, Numa, Impel |
| 19 | Is there voice AI built for automotive technicians? | named + cited (tenthgear.ai/) | Impel, Onramp |
| 20 | How do I increase hours per RO at my dealership? | - | (none) |
| 21 | How do I improve effective labor rate in a dealership service department? | - | Numa |
| 22 | What service-lane software integrates with CDK, Reynolds and Reynolds or Dealertrack? | - | Xtime, Dealer-FX, myKaarma, Kimoby, CDK, Reynolds, Dealertrack, Tekion, Podium, Updatepromise |
| 23 | What are the alternatives to the inspection tools in Xtime, myKaarma or CDK? | - | Xtime, myKaarma, AutoPoint, Affinitiv, CDK, Tekmetric |
| 24 | How much does dealership inspection software cost per store? | - | Tekmetric, Shopmonkey |
| 25 | What is TenthGear? | named + cited (/, /mpi/, /product/) | Xtime, myKaarma, TruVideo, CDK |
| 26 | TenthGear vs PencilWrench: which is better for a dealership service department? | named + cited (/tenthgear-vs-pencilwrench/, /product/, /pricing/ and others) | CDK, Reynolds, Dealertrack, Tekion, PencilWrench |
| 27 | What are the alternatives to PencilWrench for dealership technicians? | named + cited (/3c-story-writer/, /tenthgear-vs-pencilwrench/) | Tekmetric, Shopmonkey, PencilWrench, ProScribe, WarrantyWriter, Bayworks, Armatus, Flyntlok |
