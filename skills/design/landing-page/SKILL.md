---
name: landing-page
description: "A working method for pages that turn a stranger into a customer: hero, headline, section order, copy formulas, CTA, pricing, proof, plus SEO/programmatic pages, free-tool pages, OG images and footers. Use when designing, writing or reviewing a landing page, hero, headline, call to action, pricing page, feature page, SEO or programmatic page, free-tool page or OG/social share image for any product (Reach, Locus, Keywords, AdStudio, Desk or a new experiment), or when a page is not converting."
disable-model-invocation: true
---

# Landing page

A landing page is a sales conversation: make one bold promise, then answer each doubt it raises, in order, until the visitor says "okay, I'm in". Built from Marc Lou's own newsletter, ShipFast docs and live pages, and checked against Reach.

Tags: `[NL: x]` newsletter issue, `[Docs: x]` ShipFast docs, `[Page: x]` a live page. Full index in `references/sources.md`; page teardowns in `references/examples.md`. Numbers marked *(his)* are his heuristics from developer products. Use them as the first draft, then measure.
Public surfaces here also follow `docs/agents/growth-and-seo.md`.

## 1. Start from the visitor, before any copy
- Write three lines first: who lands here, which pain brought them, the one next step. The H1 answers "why should a stranger stay more than 10 seconds?" with pain relieved, problem solved or pleasure given. [Docs: Hero]
- Sell the outcome people want (money, time, health, status, less pain), not the feature. NextJS boilerplate became "ship faster, reach financial independence". [NL: 31 Principles #24] [NL: 7 lessons #5]
- Lead with a painkiller. Turn a vitamin into one by saying why it is a must-have: "Track your habits" becomes "Diet habit you won't quit". [NL: Should you build it?]
- Use the product yourself; your copy gets stronger because you know the frustration. [NL: Should you build it?]

## 2. The hero (build it in this order)
1. **H1: the promise.** Under 10 words, plain enough for a fifth grader, "your mum should get it". [Docs: Hero] [NL: 31 Principles #7]
2. **Make it sound too good to be true.** Test: "If TechCrunch wrote about this, what is the headline?" Then prove it below. [NL: Clickbait Landing Page]
3. **Numbers over adjectives, statements over estimates.** "Save 4 hours every week" beats "fast". [NL: 31 Principles #3, #26]
4. **Emotional and memorable.** Write 5 headlines, send them to 5 friends, delete the chat, ask 24 hours later which one they remember. Keep that one. [NL: Landing page doesn't convert]
5. **Specific beats broad.** Same product, new angle: DataFast went from 0.22% to 1.45% conversion by changing "analytics tool" to "revenue attribution tool" *(his)*. [NL: Launch 100 times]
6. **Supporting headline: how you deliver the promise.** One sentence. [Docs: Hero] [Docs: Features Listicle]
7. **CTA, then one line under it** that answers the top objection (section 5). [NL: Landing page doesn't convert]
8. **Proof inside the hero:** avatar row plus a live count ("8445 makers ship faster", "Loved by 27,763 users", "4,480 entrepreneurs love the course"). [Page: ShipFast hero] [Page: DataFast hero] [Page: CodeFast hero]
9. **Product visible beside or under the CTA block.** Image good, video better, live demo best. Zoom on the one feature that matters and strip the rest. [NL: Landing page doesn't convert]
10. **Brand small, top-left** (name 18px or less, logo 32px or less) *(his)*. Name it for the outcome: ShipFast, MakeLogo. [NL: Landing page doesn't convert]
- The hero must sell alone; he says 80% of visitors never scroll past it *(his, unsourced)*. Cover the rest of the page and check. [NL: 31 Principles #20]
- Hero image test: read as a thumbnail, the product is clear at a glance. [Docs: Hero]
- Headline recipes his pages use (copy the shape, not the words):
  - time contrast: "Ship your startup in days, not weeks" / "Learn to code in weeks, not months" [Page: ShipFast hero] [Page: CodeFast hero]
  - category flip: "Revenue-first analytics" [Page: DataFast hero]
  - fee or risk: "Stop paying 0.4% for Stripe invoices" / "Don't let a dispute get you banned from Stripe" [Page: ZenVoice hero] [Page: ByeDispute hero]
  - outcome with proof: "The database of verified startup revenues" [Page: TrustMRR hero]

## 3. Sections: the conversation after the promise
Each section answers one doubt. Order them as the visitor asks them. [NL: Clickbait Landing Page]
| Doubt | Section |
| --- | --- |
| Yeah, but how? | Steps 1, 2, 3 (DataFast: "Find revenue opportunities in 3 steps") [NL: Clickbait] [Page: DataFast steps] |
| Why this, why now? | Problem: what happens if they do nothing [NL: Clickbait] [Docs: Problem] |
| Can I trust this? | Testimonials, wall of love, verified numbers [NL: Clickbait] |
| Can I afford it? | Pricing [NL: Clickbait] |
| Do I need it now? | Real urgency only [NL: Clickbait] |
- **Problem section sits right after the hero.** Write the emotional cost of leaving the problem unsolved; its copy never mentions your product. [Docs: Problem]
- **Quantify the pain.** ShipFast adds up 22+ hours of setup (4h emails, 6h landing page, 4h Stripe webhooks...) and ends "There's an easier way". [Page: ShipFast pain section]
- **Show a before and after.** Competitive market: a With/Without table that names competitors and matches line for line. CodeFast uses "Coding as an employee" vs "as an entrepreneur". [Docs: WithWithout] [Page: CodeFast contrast]
- **Features: one idea per screen.** One headline, one paragraph, one image, one button per section; exactly one headline each. [NL: Headlines] [NL: 31 Principles #6]
- **Feature titles under 5 words**, each with a simple but powerful demo, or a video. [Docs: Features Grid] [Docs: Features Accordion]
- **Founder letter before pricing**, with the failure, the proof and why it exists (ShipFast "Hey, it's Marc"). People buy from people. [Page: ShipFast founder] [NL: 31 Principles #15]
- **Then pricing, FAQ, a proof wall, a closing CTA that repeats the hero button.** [Page: ShipFast] [Page: DataFast] [Page: CodeFast]
- **Cut anything that does not make the promise feel real.** Extra words cost conversions. [NL: Clickbait]
- **Write blocks, not novels:** bullets, or short paragraphs with the key words emphasised. [NL: Paragraphs]

## 4. Copy formulas
- **Ad skeleton, same on a page, tweet or cold email:** Hook, Problem, Solution, Proof, one CTA. Map hero, problem, steps, testimonials, closing button. [NL: Watch more ads]
- **Steal the customer's words.** They describe the product better than you do. [NL: 31 Principles #14]
- **Copy only you could write.** If a competitor could paste it on their site, rewrite it from your own experience. [NL: 31 Principles #9]
- **FAQ turns objections into positioning:** "Customers do NOT buy code. Customers buy a life transformation." Cover every objection; a course adds the refund question. [Page: ShipFast FAQ] [Docs: FAQ]
- **State the refund policy plainly in the FAQ.** CodeFast: full refund if under 10% watched within 7 days; ShipFast: none once you have repo access, with the reason. [Page: CodeFast FAQ] [Page: ShipFast FAQ]
- **Meaning inside 2 seconds**, in the first sentence, with space between lines. [NL: Catchy screenshots] [NL: Rewriting 3 tweets]
- **Name = two short words:** word 1 in the customer's language, word 2 the change in their life. [NL: Name a startup]
- **Describable in under 10 words.** If you cannot say it in one sentence, they will not either. [NL: 31 Principles #30]
- **Do one thing.** The more things you do, the less people remember. [NL: 31 Principles #11]

## 5. CTA and pricing
- **One CTA.** Same label, same colour, repeated down the page; login and secondary actions are plain neutral links. [NL: Landing page doesn't convert] [NL: Colors]
- **Label = verb + benefit:** "Learn Korean now", "Get your headshots", "Make my logo". Replace "Get Started" and "Sign Up". [NL: Landing page doesn't convert] [NL: 31 Principles #28]
- **Say what happens next:** "Analyze My Website" over "Get Started". Pages: "Add my website", "Claim my Indie Page", "Prevent Disputes Now". [NL: 31 Principles #28] [Page: DataFast hero] [Page: IndiePage hero]
- **Objection line under the button:** "I bet it's expensive" gets "Start for free"; "Another subscription..." gets "One-time payment". [NL: Landing page doesn't convert]
- **Line shapes that work on his pages:** "14-day free trial. No card required" [Page: DataFast hero]; "$100 off for the first 8460 customers (15 left)" [Page: ShipFast hero]; "Access forever (no subscription)" [Page: CodeFast pricing].
- **Pricing link in the header.** People read pricing to understand the product. [Docs: Header] [NL: 31 Principles #16]
- **Three tiers, Good / Better / Best.** Fewer choices, less drop-off; feature one plan. ShipFast shows list price struck through, price, and a bundle. [Docs: Pricing] [NL: 31 Principles #12] [Page: ShipFast pricing]
- **Price above rivals** *(his)*: nobody talks about the second cheapest option. [NL: 31 Principles #31]
- **One-time payment first** *(his data)*: IndiePage $45 lifetime made about $4,000/month, $15/year made $0; HabitsGarden: 100% chose the $47 lifetime. Subscriptions fit B2B or hard-to-meter credits. [NL: Ditch your subscription]
- **Without a free plan** *(his data: under 3% of free users convert)*, let people try through: free credits, a card-required trial of 7 days or less, or a free tool. [NL: Free plans] [NL: Ditch free plan]
- **Let people play before they pay:** put the best feature on the page (DataFast: "interactive analytics dashboard demo"). [NL: 31 Principles #25] [Page: DataFast demo]
- **Buy button on day one.** A waitlist does not validate; payment does. [NL: 24-hour MVP]
- **Urgency from real limits:** sponsor slots rose $299, $699, $999, $1,499 as demand grew. [NL: $20,378]

## 6. Proof
- **Collect testimonials before the traffic.** [NL: Landing page doesn't convert] [NL: 31 Principles #29]
- **Name the audience** ("students", "product managers", "solopreneurs"), not "users". [NL: Landing page doesn't convert]
- **Ask how life changed**, not "do you like it". Highlight the key line. 2 or 3 video testimonials work well. [Docs: Testimonial Grid]
- **Spread proof through the page:** hero count, testimonials between sections (CodeFast uses five), a wall of love after the FAQ. [Page: CodeFast] [Page: ShipFast wall of love]
- **Verified numbers beat claims:** "All revenue is verified through supported payment providers... We check for new data hourly." [Page: TrustMRR leaderboard]
- **A named authority quote** answers "why isn't this built in already?" [Page: ByeDispute]
- **Never fake anything.** Visitors spot suspicious elements and leave in seconds. [NL: Landing page doesn't convert]

## 7. Other public surfaces
- **Free-tool page:** one feature, free, name says exactly what it does, the tool starts on the homepage with no signup, the product promo lives inside the flow (his example: up to 10% CTR, 30% free-tool to tracker conversion). [NL: Free tools] [Page: LogoFast]
- **Programmatic SEO page:** one main keyword (KD under 20, 500+ searches/month in one country, 20+ long-tail variants *(his)*); a skeleton H1 like "The [total] best [thing] in [city]"; sort by stars, show price, add a booking button; long-tail keyword in title and H1 only where it helps the reader. [NL: pSEO]
- **Real data in every programmatic page:** pull from an API or a paid collector (he paid a VA $150 for 600 entries). Rankings take 3 to 6 months. [NL: pSEO]
- **OG image = YouTube thumbnail:** one idea, readable small; it is often seen more than the page. [NL: 31 Principles #5] [NL: $20,378]
- **Footer worth sharing,** since 97% of visitors will not buy but may share *(his)*. His footers carry sibling products, a verified-revenue badge and a maker credit. [NL: 31 Principles #4] [Page: ShipFast footer]
- **Launch listings:** one feature per gallery image, zoomed in; see section 9. [NL: PH launch]

## 8. Review a page (hand back answers with the page)
1. **Hero-only test:** cover everything below. Does a stranger know what it is, who it is for, the next step? [NL: 31 Principles #20]
2. **Five headlines** listed, winner named, 24-hour memory check done or planned. [NL: Landing page doesn't convert]
3. **Doubt map:** every doubt the promise raises maps to one section; flag orphan sections. [NL: Clickbait]
4. **CTA audit:** one label, verb + benefit, objection line present. [NL: Landing page doesn't convert]
5. **Proof audit:** each number and quote traced to a real source; audience named. [NL: Landing page doesn't convert]
6. **Generic test:** could a named competitor paste this copy? Rewrite where yes. [NL: 31 Principles #9]
7. **Fresh-eyes run:** open in a clean window, go hero to purchase as a first-timer; fix every stumble. [NL: Onboarding]
8. **Share surfaces:** OG image and footer checked at thumbnail size and on a phone. [NL: 31 Principles #4, #5]
9. **Ship, watch, tweak the headline first.** 1% to 2% conversion doubles revenue with the same traffic. [NL: Landing page doesn't convert] [NL: Clickbait]

## 9. Launching a page, product or free tool

Launching once and hearing nothing is normal; relaunch the same product with a new angle. Agents draft; posting is an outward-facing write, so Jivesh posts or approves each post.

- **Before:** collect real testimonials first, and fix the hero before the traffic (a launch pours visitors into this page). Title formula: "I made a [thing] to [benefit]". Write about ten variants, show a few people, pick the one they remember a day later. Plan to stay and reply for hours.
- **Relaunch:** reposition (new angle, copy rewritten for one segment), repurpose (new vertical, or one feature turned into a free tool), or rebrand (rarely right for an established product: vary hero, offer and vertical pages instead).
- **Free tool as acquisition:** one standalone feature, free, no signup, named for exactly what it does, connected seamlessly to the product so the user's work carries over. Set a hard cost cap and rate limit before launch (paid-model spend needs its own approval). Public pages follow `docs/agents/growth-and-seo.md`.
- **Channels (maker audiences):** Hacker News "Show HN:", personal, technical, no emojis, a first comment on who you are. Reddit: read each subreddit's rules, no spam, link in the first comment, standing builds over time. Product Hunt: short outcome tagline, one feature per gallery image, first comment with the story; the first launch is practice. Local-business buyers are not on HN or PH: use their channels (YouTube and Instagram in their language, WhatsApp, agency partners, search).
- **Never:** invent proof, game votes, hide paid plans from a no-promotion community, or disguise a paid product as free.
- **Hand back one draft sheet:** buyer and channel, angle, titles and pick, proof on the page, per-channel draft with rules checked, readback numbers at 24h and 7 days, posts awaiting Jivesh's go. Launch videos and gallery images: `launch-creatives`.

## House fit
- **Real data only.** "Too good to be true" needs a real number and proof on the page. [House: Surfaces stay honest]
- **Reach copy has no first person** (no founder voice in the page); show real customers and the product. Read Reach's standing copy rules in agent memory before writing Reach copy. Founder letters are fine in emails and launch posts. [House: Reach copy rules]
- **Reach speaks 19 languages:** prefer hooks built on a number or an outcome over puns; check Hindi. [House: i18n]
- **Local-business buyers distrust hype:** answer "Will this get me to #1?" honestly, as Reach's FAQ does. [Page: Reach FAQ]
- **Free tier:** Reach keeps a credit-limited Free plan by house decision; it is closest to his "free credits" option. [NL: Free plans]
- **Price display:** INR for India visitors only, USD otherwise, never both. Existing product pages keep their own shipped landing language. [House: pricing display]
- **Attribution:** in repo files, PRs and Notion, cite the principle, not the person. [House: attribution rule]
