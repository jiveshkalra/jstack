# Worked examples

Teardowns read on 2026-11-01. Hero text and nav for ShipFast, DataFast, CodeFast and Reach, plus ShipFast and Reach pricing and FAQ, were cross-checked against the raw page HTML. Section order for the others came from a page-reading tool, so treat their exact headings as close, not final. Counts and prices change; check the live page. Rule names refer to sections in `SKILL.md`; sources in `sources.md`.

Read order, for each page: hero, the objection line, the section order, then "rules applied" and "where it departs".

---

## 1. ShipFast (https://shipfa.st): developer boilerplate, one-time payment

**Hero**
- H1: "Ship your startup in days, not weeks"
- Subhead: "The NextJS boilerplate with all you need to build your SaaS, AI tool, or any other web app and make your first $ online fast."
- CTA: "Get ShipFast"
- Under CTA: "$100 off for the first 8460 customers (15 left)"
- Proof in hero: maker avatar row, "8445 makers ship faster", a one-line testimonial from Jack Friks, product screenshot
- Header: Pricing, Demo, Wall of love

**Section order**
1. Hero (promise, CTA, scarcity line, avatars, testimonial)
2. Pain tally: "4 hrs to set up emails + 6 hrs designing a landing page + 4 hrs to handle Stripe webhooks + 2 hrs for SEO tags + 1 hr applying for Google Oauth + 3 hrs for DNS records + 2 hrs for protected API routes + ∞ hrs overthinking... = 22+ hours of headaches", then "There's an easier way"
3. "Supercharge your app instantly, launch faster, make $": tabs (Emails, Payments, Login, Database, SEO, Style, More), each with "Time saved" and "Headaches: 0"
4. "Launch your idea INSTANTLY": codebase plus AI editor
5. Founder letter, "Hey, it's Marc": the failed 2018 startup, 16 startups in two years, three reasons it exists (save time, avoid headaches, get profitable fast), audience and award proof
6. Single testimonial, "The code in 3 minutes"
7. Pricing, "Save hours of repetitive code, ship fast, get profitable!": Starter $199 (list $299), All-in $249 (list $349), Bundle with CodeFast $299 (list $648); each "Pay once. Build unlimited projects!"
8. One more testimonial
9. FAQ (what you get, leaderboards, AI tools, other boilerplates, costs, updates, refunds, PayPal)
10. Wall of love, "8445 makers built AI tools, SaaS, and more": a long grid of video and text testimonials
11. Closing CTA repeating "Get ShipFast"
12. Footer: nav, legal, sibling products, Discord, "Powered by DataFast", verified-revenue badge

**Rules applied**
- Time-contrast H1, subhead says how and for whom (section 2). [Docs: Hero]
- One CTA label repeated hero to close; objection/urgency line under it (section 5).
- Problem section by quantity: hours added up to a total (section 3).
- Three tiers with struck-through list prices; "Pay once" under every button (section 5). [Docs: Pricing]
- Founder letter right before pricing; proof wall after the FAQ (sections 3, 6).
- FAQ turns an objection into positioning: "Customers do NOT buy code. Customers buy a life transformation." (section 4)
- Pricing link in the header (section 5). [Docs: Header]

**Where it departs**
- "Get ShipFast" is not verb + benefit; the benefit sits in the H1 above it.
- The brand is small, but the page is long (12 blocks) and the hero holds five proof elements at once.
- Two testimonial strips sit between pricing and FAQ rather than one proof section.

---

## 2. DataFast (https://datafa.st): analytics SaaS, subscription with trial

**Hero**
- H1: "Revenue-first analytics"
- Subhead: "Discover which marketing channels bring customers so you can grow your business, fast."
- CTA: "Add my website"
- Under CTA: "14-day free trial. No card required" and "Loved by 27,763 users" with avatars
- Header: Pricing, FAQ, Reviews, MCP, Log in

**Section order**
1. Hero
2. Interactive demo: link to a live dashboard, "Try this ✨ (people are addicted)"
3. "Find revenue opportunities in 3 steps": Install DataFast, Connect revenue data, Grow your business; CTA repeated; three testimonials follow
4. "Analytics that bring customers, not confusion": four feature blocks (web analytics, revenue attribution, goals/funnels/journeys, live visitor intelligence) plus a changelog card
5. AI logo strip, then "DataFast for AI agents" (MCP and CLI, with an example agent chat)
6. "Works with your favorite tools": code and no-code integration grids
7. Founder letter from Marc: most analytics shows vanity metrics; three goals
8. Pricing, "Traffic-based plans to match your growth": Starter $9/month, Growth $19/month, monthly/yearly toggle ("2 months free"), both buttons "Start 14-day free trial", "$0.00 due today. No card required"
9. FAQ (plans, event limits, trial, GDPR, payment providers, SDKs, API, CLI, MCP, affiliate)
10. Reviews section with "See all reviews"
11. Closing CTA, "Find revenue hiding in your traffic", same button and trial line
12. Footer: docs, legal, sibling apps, newsletter, TrustMRR, app store badges

**Rules applied**
- Specific positioning over a broad category: the "revenue attribution" angle lifted conversion 0.22% to 1.45% *(his)*. [NL: Launch 100 times]
- Verb + benefit CTA with the objection answered under it (section 5).
- "Let people play before they pay": a live demo before pricing (section 5). [NL: 31 Principles #25]
- How-it-works in three numbered steps right after the demo (section 3). [NL: Clickbait]
- Two tiers, trial on both, "$0.00 due today" removes the cost objection at the button.
- Closing CTA repeats the hero button and line.

**Where it departs from his own newsletter**
- His rules say no free plan; here a 14-day trial with no card, not the 7-day, card-required trial he recommends. [NL: Free plans]
- Subscription pricing, though he argues for one-time payments for solo products; fits the B2B case he names. [NL: Ditch subscription]
- Two tiers rather than three.
- Seen in the served HTML on 2026-11-01: a "Save $NaN" string and a review heading ending "How is it better than |". Copy the method, not the polish.

---

## 3. CodeFast (https://codefa.st): a course, one-time payment

**Hero**
- H1: "Learn to code in weeks, not months"
- Subhead: "Everything you need to build your SaaS or any online business, even as a complete beginner." (the page has a dash where this has a comma)
- CTA: "Get instant access" (to pricing)
- Under CTA: "4,480 entrepreneurs love the course" beside avatars
- Header: logo with "By Marc Lou" only; nav links are in the footer

**Section order**
1. Hero
2. A day-by-day timeline: Day 1 fundamentals, Day 4 login and database, Day 9 subscription payments, Day 14 "Launch your idea!"
3. "Coding courses are designed for software engineers, not entrepreneurs": two lists, "Coding as an employee" (invert binary trees, 47 sorting algorithms...) vs "Coding as an entrepreneur" (learn only the fundamentals, use AI)
4. "Start a learning flywheel": learn, build, launch, get feedback; "No experience needed"
5. Testimonial, then "From 0 to SaaS in 12 hours of video" (three modules with durations)
6. Testimonial, then "Wait... is it possible to learn that fast?"
7. Testimonial ("The startup I launched 3 weeks ago is now at $400 in MRR!"), then "Hey it's Marc, your teacher"
8. Testimonial, then a time-limited discount banner with a countdown
9. Pricing, "Code your idea fast, build your freedom": Course $169 (list $299), Course + ShipFast bundle $299 (list $648); "Access forever (no subscription)"
10. Testimonial, then FAQ (refund: full refund if under 10% watched within 7 days)
11. "4,480 students learned to code, fast": video testimonial grid
12. Closing pitch, "Spend years learning JavaScript complex topics, or...", CTA "Take the red pill 💊"
13. Footer

**Rules applied**
- Time-contrast H1; the timeline shows the promise as a schedule (section 2).
- "Wait... is it possible to learn that fast?" is the "prove it's not clickbait" step (section 3). [NL: Clickbait]
- Before/after contrast list (employee vs entrepreneur) (section 3). [Docs: WithWithout]
- Five testimonials interleaved between sections (section 6).
- Founder as teacher before pricing; "no subscription" printed on the pricing card.
- Refund policy stated in the FAQ (section 4).

**Where it departs / observed**
- The CTA "Get instant access" has no named benefit; the closing CTA is an in-joke ("Take the red pill").
- Seen in the served HTML: the video testimonial grid shows "Upload in progress..." placeholders. Proof that is not ready should not ship as a placeholder.

---

## 4. Shorter teardowns

| Page | H1 | CTA | Under CTA | Notable section move |
| --- | --- | --- | --- | --- |
| TrustMRR (trustmrr.com) | "The database of verified startup revenues" | "Explore the marketplace", "Add startup" | none | Content-first: listings, deals and a leaderboard, with a verified-data note under the table; closing block repeats the H1. |
| IndiePage (indiepa.ge) | "Showcase and grow your startups" | "Claim my Indie Page" | none; a testimonial sits below | Six benefit sections ("Show your unique entrepreneurial story", "Gamify hard work"...), then "Build your Indie Page for free" with a $25 1-year or $45 lifetime offer, one-time. |
| ByeDispute (byedispute.com) | "Don't let a dispute get you banned from Stripe" | "Prevent Disputes Now" | "2092 solopreneurs ship safe" | Problem first ("Your 1st payment can get you out of the game"), then "There's a better way...", steps, an authority quote, a founder video, pricing by transaction volume. |
| ZenVoice (zenvoice.io) | "Stop paying 0.4% for Stripe invoices" | "Get Zenvoice" | "1761 founders sleep better" | Hero bullets, then "Why pay Stripe for a PDF?" comparison, how it works in four steps, two one-time tiers with a launch discount. |
| LogoFast (logofa.st) | "LogoFast" (tool is the page) | "Get CodeFast" | none | A free tool with the editor first; a CodeFast promo block and student testimonials sit below the tool. [NL: Free tools] |

Pattern across the full sales pages (ShipFast, DataFast, CodeFast, ByeDispute, ZenVoice, IndiePage): a named outcome or cost in the H1; a verb on the button; a live count, avatar row or testimonial near it; a final section that repeats the hero button. ShipFast, DataFast and CodeFast also put a founder letter before pricing.

---

## 5. Reach (https://reach.locus-intelligence.com/): the house example

Section order below comes from the HTML heading order; it was not checked in a rendered screenshot.

**Hero**
- H1: "Get more customers from Google"
- Subhead: "Reach fixes your Google profile and answers your reviews. You just tap approve."
- CTA: "Find your business" (search) then "Get my free Google report"; second CTA "Connect your AI"
- Under CTA: "Free forever for 1 location", "No card needed"
- Header: Features, Tools, MCP server, Pricing, Blogs, language selector, Log in, Sign up
- Proof in hero: a sample report ("Sunrise Dental Care", visibility score 85/100, "Example data"), no customer quotes

**Section order (headings)**
1. H1 hero with business search and a sample report
2. "Get found on Maps and in AI answers."
3. "Ask ChatGPT to fix your Google profile." with "Connect your AI"
4. "Stop losing customers to the shop next door." with the search form again
5. "Watch your assistant work." six tabs: maps rank, reviews, profile, booking page, competitors, ask your AI
6. "See what's costing you customers."
7. "Your profile gets better every week." five benefits
8. "Run your Google profile from ChatGPT."
9. "Free for one shop. Grow when you're ready.": Free ₹0 (50 credits), Starter ₹800/month "Most popular", Business ₹1,500/month with a 7-day free trial
10. "Questions owners ask us." seven questions, including "Will this get me to #1 on Google?" (answer: "Nobody can promise a rank.")
11. Footer: product, free tools (27), industries, comparisons, questions, 42 guides, company

**Meta:** description names the product, the review replies and Maps rank, and "Free for 1 location"; a dedicated 1200x630 OG image with alt text; 15 alternate locales (19 languages in the product).

**Where it follows the method**
- Outcome H1 in plain words; subhead says how, in one sentence. (section 2)
- Verb + benefit CTA ("Get my free Google report"); objection line under it. (section 5)
- Product shown in the hero as a believable report. (section 2)
- Problem band right after the first demo: "Stop losing customers to the shop next door." (section 3)
- Pricing link in the header; three tiers with one marked "Most popular". (section 5)
- FAQ answers the honest objection ("Nobody can promise a rank"), password worry and "not good with technology". (sections 4, House fit)
- No first person, per house rule; an OG image exists.

**Where it departs, and what to weigh**
- **No customer proof on the page.** Hero proof is a sample report marked "Example data". The method puts a real count, avatars or a testimonial in or beside the hero, and a proof section after pricing. Reach cannot invent these; the gap is real customers and real counts. (section 6)
- **H1 has no number or "too good to be true" edge.** It is clear and safe. Test a numbered or sharper variant against it; keep the honest FAQ either way. (section 2)
- **Three different CTA actions** (find your business, free report, connect your AI) in the first two screens. The method asks for one next step; the AI path is a second audience. Worth testing it lower on the page. (section 5)
- **Footer is a link directory** (27 tools, 42 guides, comparisons) rather than a closing line worth sharing. It serves SEO; consider a short closing statement above it. (section 7)
- **Closing block unverified.** In the HTML text, "Stop losing customers to the shop next door." appears once, near the top (section 4). The page-reading tool called it the closing CTA. Check the rendered page for a final CTA band after the FAQ before judging this.
- **Free plan** is a deliberate house choice against his no-free-plan rule; it is credit-limited, which matches the "free credits" alternative. [NL: Free plans]
