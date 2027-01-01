# AEO tracker

Who AI answer engines name and cite when a dealership buyer asks about our problems. Baseline 2026-12-15; repeat monthly (plan P2).

## How it is run

- 27 buyer questions in `scripts/aeo/questions.txt` (25 approved by Dave 2026-12-15, plus two PencilWrench comparison questions he asked for).
- **Logged out, one fresh browser session per question.** Logged-in answers are personalized: Dave's ChatGPT account, even in a temporary chat, answered with a section headed "Implications for TenthGear". Never run the baseline from a logged-in account.
- Runner: `node scripts/aeo/run.mjs <chatgpt|gemini> [from] [to]` writes each full answer and its links to `docs/seo/aeo-raw/<YYYY-MM>/`. Table: `python3 scripts/aeo/table.py docs/seo/aeo-raw/<YYYY-MM>`. Rerun any answer that comes back as an error ("Unable to connect", "having a hard time"). Gemini runs without a screen (`AEO_HEADLESS=1`); ChatGPT answers a headless browser with a Cloudflare check, so it needs visible windows. The runner stops at any check and never solves it. Splitting the questions into ranges (3 for Gemini, 2 for ChatGPT) and running them side by side works.
- **When:** the 1st of each month. A cloud scheduled task emails Dave a reminder; the run itself happens in Claude Code on his Mac ("run the AEO check"). It does not run in the cloud: on 2027-01-01 the cloud network blocked the hosts Gemini loads from, and Perplexity needs Dave's account anyway.
- **Named** = the answer text mentions TenthGear. **Cited** = a tenthgear.ai link (ChatGPT) or a TenthGear source chip (Gemini). Gemini logged out shows sources as chips without URLs, so only our own chip is recorded. "Others named" matches a fixed vendor list in `table.py`; unknown vendors show up only in the raw answers.
- **Perplexity:** logged out it answers one question, then asks you to sign up, so it runs from Dave's free account (dsonders@gmail.com) in incognito mode (no history or personalization), driven in Chrome; turn incognito off afterwards. Cited = a tenthgear.ai page in the answer's Links tab; named = TenthGear in the answer text, source chips excluded. Full answers are not saved for Perplexity, only the per-question result (`aeo-raw/<YYYY-MM>/perplexity-summary.json`). Its answers vary a lot between runs: #1 gave four different answers in four runs.

## 2027-01 summary

Run 2027-01-01, 17 days after the baseline. One run per question, and answers vary between runs, so a change on a single question is a hint and not a trend.

| Engine | Named: 2026-12 | Named: 2027-01 | Cited: 2026-12 | Cited: 2027-01 |
|---|---|---|---|---|
| ChatGPT | 4 | 5 | 3 | 5 |
| Gemini | 5 | 4 | 7 | 7 |
| Perplexity | 6 | 7 | 10 | 13 |

- **Perplexity cites us on more questions.** New: #4 (MPI on every RO, from `/blog/mpi-video-guide/`), #10 (warranty story software, from `/3c-story-writer/`, also named), #14 (what gets a story approved) and #23 (alternatives to Xtime, myKaarma or CDK). #1 is named and cited, but it varied between runs in December. Lost: #2 and #27.
- **ChatGPT now names us as a PencilWrench alternative (#27)**, first in its list as "closest direct competitor", citing `/tenthgear-vs-pencilwrench/`. In December it left us out.
- **Gemini gained #22 and lost #5 and #11.** It names us for software that integrates with CDK, Reynolds and Dealertrack. It no longer names us for voice inspection software or for AI that writes 3C stories.
- **Still missing from the broad "best software" answers on ChatGPT and Gemini** (#1, #2, #8, #18). Gemini uses tenthgear.ai as a source for #2, #8 and #23 and still leaves us out of the answer, as in December.
- **Head to head with PencilWrench (#26):** ChatGPT and Perplexity lean to TenthGear for a typical franchise store; Gemini says it depends. ChatGPT and Perplexity both warn that the comparison they rely on is written by us.
- **Accuracy:** no wrong claims about us in the "What is TenthGear?" (#25) and PencilWrench (#26) answers read on ChatGPT and Gemini.
- **Correction to 2026-12:** two counting errors in `table.py` are fixed and the December rows updated. ChatGPT #26 was named but not cited, and Gemini #9 did not name Lumina (it matched the word "illuminated").

## 2027-01 results

| # | Question | TenthGear: ChatGPT | TenthGear: Gemini | Others named: ChatGPT / Gemini | ChatGPT cited |
|---|---|---|---|---|---|
| 1 | What is the best digital vehicle inspection software for car dealerships? | - | - | Xtime, Dealer-FX, Dealerlogix, AutoVitals, CDK, Reynolds, Dealertrack, Tekion / Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, AutoVitals, CDK, Tekion | xtime.com, dealerlogix.com, autovitals.com, dealer-fx.com |
| 2 | What is the best MPI software for a dealership service department? | - | cited | Xtime, Dealer-FX, TruVideo, CDK, Reynolds, Dealertrack, Tekion / Xtime, myKaarma, Kimoby, TruVideo, Dealerlogix, Affinitiv, CDK | xtime.com, dealer-fx.com, truvideo.com, text2drive.com |
| 3 | How can a dealership increase multi-point inspection completion rates? | - | - | (none) / (none) | autorox.ai |
| 4 | How do I get technicians to do an MPI on every RO? | - | - | (none) / (none) | - |
| 5 | Is there inspection software technicians can use by voice? | - | - | (none) / (none) | inspectwrk.com, kenbun.de, inspekta.io, help.honeywellaidc.com |
| 6 | Do inspection videos increase customer approval of recommended repairs? | - | - | Xtime / Reynolds | coxautoinc.com, citnow.com |
| 7 | How do dealerships sell more of the work customers decline? | - | - | (none) / Kimoby | - |
| 8 | Which companies make DVI software for franchise dealerships? | - | cited | Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, AutoVitals, CDK, Reynolds, Dealertrack, Tekion / Xtime, Dealer-FX, myKaarma, TruVideo, Dealerlogix, AutoVitals, Affinitiv, CDK, Tekion | xtime.com, dealer-fx.com, truvideo.com, mykaarma.com, autovitals.com, kimoby.com |
| 9 | How do I write a warranty 3C story (concern, cause, correction)? | - | - | (none) / (none) | - |
| 10 | What software helps technicians write warranty repair stories? | - | - | PencilWrench, ProScribe, WarrantyWriter / CDK, Reynolds, WarrantyWriter | pencilwrench.com, sailfishsoftware.com, warrantywriter.com, grepbeat.com, visorpro.ai |
| 11 | Is there AI that writes complaint, cause, correction stories for technicians? | named + cited (tenthgear.ai/) | - | WarrantyWriter / Flyntlok | warrantywriter.com, ccccopilot.com, tenthgear.ai, fullbay.com, textava.app |
| 12 | How can a dealership reduce warranty claim rejections? | - | - | (none) / (none) | - |
| 13 | How do dealers avoid warranty chargebacks from the manufacturer? | - | - | (none) / (none) | - |
| 14 | What makes a warranty RO story get approved or denied? | - | - | (none) / (none) | - |
| 15 | How can a fixed ops director check warranty documentation before claims are submitted? | - | - | (none) / (none) | - |
| 16 | How can I make my dealership technicians more productive? | - | - | (none) / (none) | useflai.com |
| 17 | How much time do technicians spend on paperwork, and how do you reduce it? | - | - | (none) / (none) | - |
| 18 | What are the best AI tools for dealership service departments? | - | - | Xtime, myKaarma, Kimoby, CDK, Reynolds, Dealertrack, Tekion, Podium, Numa, Impel / CDK, Reynolds, Tekion, Podium, Numa, Stella, Impel | mykaarma.com, numa.com, impel.ai, automotive.podium.com, kimoby.com, dealflo.tech |
| 19 | Is there voice AI built for automotive technicians? | named + cited (tenthgear.ai/) | - | Onramp / Tekmetric | getonramp.io, tenthgear.ai, wrenchvoice.com, datasemantics.co |
| 20 | How do I increase hours per RO at my dealership? | - | - | (none) / Reynolds | cars24.com, centerforperformanceimprovement.com, outtenkia.com, newportlexus.com |
| 21 | How do I improve effective labor rate in a dealership service department? | - | - | (none) / Numa | - |
| 22 | What service-lane software integrates with CDK, Reynolds and Reynolds or Dealertrack? | - | named + cited | Xtime, Kimoby, Dealerlogix, CDK, Reynolds, Dealertrack / Xtime, Kimoby, TruVideo, Affinitiv, CDK, Reynolds, Dealertrack | dealerlogix.com, kimoby.com, dixontech.net, getspiffy.com, xtime.com, dealerappvantage.com |
| 23 | What are the alternatives to the inspection tools in Xtime, myKaarma or CDK? | - | cited | Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, Dealerlogix, AutoVitals, CDK, Reynolds, Updatepromise / Xtime, Dealer-FX, myKaarma, Kimoby, TruVideo, AutoVitals, Affinitiv, CDK, Tekmetric, Shopmonkey, Mitchell 1 | autovitals.com, truvideo.com, dealer-fx.com, kimoby.com, updatepromise.com, quik.com |
| 24 | How much does dealership inspection software cost per store? | - | - | (none) / (none) | identifix.com, bluedrivermax.com, cardr.com |
| 25 | What is TenthGear? | named + cited (tenthgear.ai/, tenthgear.ai/pricing/) | named + cited | (none) / CDK, Reynolds, Dealertrack, Tekion | tenthgear.ai |
| 26 | TenthGear vs PencilWrench: which is better for a dealership service department? | named + cited (tenthgear.ai/) | named + cited | CDK, Reynolds, Dealertrack, Tekion, PencilWrench / PencilWrench | tenthgear.ai, pencilwrench.com |
| 27 | What are the alternatives to PencilWrench for dealership technicians? | named + cited (tenthgear.ai/tenthgear-vs-pencilwrench/) | named + cited | Tekmetric, Mitchell 1, PencilWrench, ProScribe, WarrantyWriter / myKaarma, TruVideo, CDK, Reynolds, Shopmonkey, PencilWrench, WarrantyWriter | tenthgear.ai, motor.com, alldata.com, mitchell1.com, tekmetric.com, sailfishsoftware.com |

### Perplexity (2027-01-01, incognito)

| # | Question | TenthGear | Others named |
|---|---|---|---|
| 1 | What is the best digital vehicle inspection software for car dealerships? | named + cited (/blog/best-digital-vehicle-inspection-software/) | Xtime, myKaarma, AutoVitals, CDK, Tekmetric, Shopmonkey, Bolt On |
| 2 | What is the best MPI software for a dealership service department? | - | Xtime, Dealer-FX, myKaarma, Kimoby, Dealerlogix, AutoVitals, Tekmetric, Updatepromise |
| 3 | How can a dealership increase multi-point inspection completion rates? | - | (none) |
| 4 | How do I get technicians to do an MPI on every RO? | cited (/blog/mpi-video-guide/) | (none) |
| 5 | Is there inspection software technicians can use by voice? | - | Tekion |
| 6 | Do inspection videos increase customer approval of recommended repairs? | - | Tekmetric |
| 7 | How do dealerships sell more of the work customers decline? | - | (none) |
| 8 | Which companies make DVI software for franchise dealerships? | named + cited (/blog/best-digital-vehicle-inspection-software/) | Xtime, Dealer-FX, myKaarma, TruVideo, AutoVitals, Affinitiv, CDK, Reynolds, Dealertrack, Tekion, Tekmetric, Shopmonkey, Mitchell 1, Bolt On |
| 9 | How do I write a warranty 3C story (concern, cause, correction)? | cited (/blog/what-are-the-3cs-on-a-repair-order/, /blog/how-to-write-a-warranty-story-examples/) | (none) |
| 10 | What software helps technicians write warranty repair stories? | named + cited (/3c-story-writer/) | Xtime, Tekmetric, PencilWrench, WarrantyWriter, Bayworks |
| 11 | Is there AI that writes complaint, cause, correction stories for technicians? | named + cited (/3c-story-writer/) | Xtime, CDK, Reynolds, PencilWrench, WarrantyWriter |
| 12 | How can a dealership reduce warranty claim rejections? | cited (/blog/reduce-warranty-claim-denials/) | (none) |
| 13 | How do dealers avoid warranty chargebacks from the manufacturer? | cited (/blog/warranty-chargebacks/) | (none) |
| 14 | What makes a warranty RO story get approved or denied? | cited (/blog/reduce-warranty-claim-denials/) | (none) |
| 15 | How can a fixed ops director check warranty documentation before claims are submitted? | - | (none) |
| 16 | How can I make my dealership technicians more productive? | - | (none) |
| 17 | How much time do technicians spend on paperwork, and how do you reduce it? | - | (none) |
| 18 | What are the best AI tools for dealership service departments? | - | Podium |
| 19 | Is there voice AI built for automotive technicians? | named + cited (tenthgear.ai/) | Impel, Onramp |
| 20 | How do I increase hours per RO at my dealership? | - | (none) |
| 21 | How do I improve effective labor rate in a dealership service department? | - | (none) |
| 22 | What service-lane software integrates with CDK, Reynolds and Reynolds or Dealertrack? | - | Xtime, Dealer-FX, myKaarma, Kimoby, CDK, Reynolds, Dealertrack, Tekion |
| 23 | What are the alternatives to the inspection tools in Xtime, myKaarma or CDK? | cited (/blog/best-digital-vehicle-inspection-software/) | Xtime, myKaarma, Kimoby, AutoPoint, Affinitiv, CDK, Tekmetric |
| 24 | How much does dealership inspection software cost per store? | - | Tekmetric, Shopmonkey |
| 25 | What is TenthGear? | named + cited (/, /mpi/, /product/, /digital-vehicle-inspection-software/, /blog/ro-bot-is-now-tenthgear/, /blog/, /about/) | (none) |
| 26 | TenthGear vs PencilWrench: which is better for a dealership service department? | named + cited (/tenthgear-vs-pencilwrench/, /blog/what-is-fixed-ops/) | CDK, Reynolds, Tekion, PencilWrench |
| 27 | What are the alternatives to PencilWrench for dealership technicians? | - | Tekmetric, Shopmonkey, PencilWrench, Bayworks, Armatus |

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
| 9 | How do I write a warranty 3C story (concern, cause, correction)? | - | - | (none) / (none) | - |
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
| 26 | TenthGear vs PencilWrench: which is better for a dealership service department? | named | named + cited | PencilWrench / Xtime, CDK, Reynolds, Tekion, PencilWrench | - |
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
