---
name: "codex-imagegen"
description: "Jivesh's playbook for UI concept image generation with the built-in native image_gen tool: research real-product references on Mobbin, ground in the project design system, then generate grounded UI brainstorm concepts. Use when asked to brainstorm/generate how a page, screen, or feature could look. This is the house method layered on top of the .system/imagegen skill — it does not replace the native tool, it tells you how to feed it."
---

# Codex Image Gen — house UI brainstorming method

Jivesh's standing method for generating UI **concept** images with your built-in native `image_gen`
tool. This is for *getting started* on a feature's visuals — brainstorming how a page/screen could
look, then iterating on feedback — not producing one final asset. It layers on top of the
`.system/imagegen` skill: use that skill's native tool, but feed it the way this file says.

## The flow (do these in order)

```text
1. Ground in the project design system  (.agents/ui canon + exemplar + product README)
2. Research real-product references on Mobbin  (search → examine → pick 4–5 → download)
3. Get the current/adjacent page as a real screenshot  (the product shell)
4. Assemble ≤5 reference images, weighted to Mobbin references now
5. Generate 4–5 distinct directions with the native image_gen tool
6. Verify PNGs saved, archive, bring back for feedback, iterate
```

## Runtime

Use the native image-generation tool when available. In Claude Code, delegate to Codex Luna with
this same canonical skill and the references. Do not maintain a separate CLI recipe or use headless
Chrome. If that runtime cannot generate images, report the limitation without substituting a provider.

## Native tool ONLY

- Generate through the **built-in `image_gen` tool and nothing else**. No writing HTML/CSS/code and
  screenshotting it. No external model — not Gemini, Nano Banana, or Vertex. This costs Jivesh real
  money and is never the path here.
- Filesystem reads for grounding are allowed; the generated **visual output** must come only from the
  native tool.
- Work autonomously: no Q&A round-trip, no brainstorming/visual-companion detour. Research, ground,
  generate.

## Step 1 — Ground in the project design system (MANDATORY)

A screenshot alone is not enough. For `locus-platform`, from the repo root, read these live sources
before generating:

1. `.agents/ui/taste/CANON.md` — product-neutral rules plus the rules routed to this surface. Enforce
   `taste/first-principles-pov`, `taste/no-filler`, `taste/honest-empty-states`, and for any
   data-loading screen `taste/skeleton-mirrors-layout` + `taste/no-stale-no-blank`.
2. `.agents/ui/taste/exemplars/README.md` — the closest workflow exemplar; capture its **Repeat** and
   **Avoid** guidance.
3. `.agents/ui/taste/<product>/README.md` — `locus` for Locus, `reach` for Reach. Take the current
   visual language from here, not memory. Locus today: warm cream canvas, maroon emphasis, serif page
   titles, soft-bordered panels, generous whitespace, real data. Reach: warm orange `accent`, flame
   `primary`, semantic tokens only.
4. The adjacent route/layout and the primitives it uses — shell, typography, spacing, panels, nav,
   `@locus/*` components, DaisyUI semantic tokens.

Do not cross product galleries casually. When a workflow pattern transfers, keep the destination
product's brand language. If you cannot read these, say so — do not guess the design system.

## Step 2 — Research real-product references on Mobbin (MANDATORY)

Real-product references are the strongest thing you can feed yourself. Research how mature products
already solve this surface on **Mobbin** with the Mobbin MCP tools, then use the best screens as
reference images. This is the primary reference source — weight the reference set toward these Mobbin
references, not toward decorative local anchors.

**Search.** Describe the *job and elements*, not vibe words:

- `search_screens` — one screen. `platform: "web"` for dashboards/consoles, `"ios"` for mobile.
  Good queries: `"SEO keyword ranking dashboard with metric cards and trend charts"`, `"analytics
  overview with sparklines and comparison table"`. Name a category leader to filter: `"Semrush
  position tracking"`, `"Ahrefs site audit"`, `"Linear issue list"`, `"Stripe dashboard overview"`.
- `search_flows` — multi-step journeys (onboarding, connect-account, checkout).
- `search_sections` — marketing/website sections (pricing, hero, footer) for landing work.

Prefer products whose users do the same *job*. For data/analytics surfaces: the SEO/marketing tier —
**Semrush, Ahrefs, Moz, similarweb, Google Search Console** — plus craft benchmarks — **Linear,
Stripe, Vercel, Height, Retool**. Run several searches; one query rarely surfaces the best set.

**Pick.** Examine the returned images (not metadata). Choose the **4–5 strongest** by interaction and
information-hierarchy shape, not color. Cite each pick to Jivesh as a markdown link to its `mobbin_url`.

**Download to disk** so they can be passed as `referenced_image_paths`. Each result has a fetchable
`image_url` (`https://mobbin.com/api/mcp/short/...`):

```bash
mkdir -p /tmp/mobbin-refs
curl -sL "<image_url>" -o /tmp/mobbin-refs/semrush-01.webp
sips -s format png /tmp/mobbin-refs/semrush-01.webp --out /tmp/mobbin-refs/semrush-01.png >/dev/null
file /tmp/mobbin-refs/semrush-01.png   # expect: PNG image data, not an HTML error page
```

If the Mobbin MCP is unavailable, say so and fall back to a screenshot Jivesh provides or a public
product screenshot you can cite — never invent a reference. Do not skip research silently.

## Step 3 — Current/adjacent shell screenshot (MANDATORY)

Get the real product shell so concepts inherit the actual nav/brand:

- If the page exists: headless Chrome screenshot of it running locally.
- If it's a placeholder: screenshot the closest existing page with the same shell.

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --window-size=1440,900 --virtual-time-budget=2000 \
  --screenshot=/tmp/ref-current-ui.png http://localhost:PORT/path/to/page
```

## Step 4 — Compose the reference set (≤5 images, weighted to Mobbin)

The native `image_gen` tool accepts at most **5 `referenced_image_paths` per call**. Default
`locus-platform` composition:

1. **1 current/adjacent screenshot** — always. Preserves real nav, brand tokens, typography, component
   language.
2. **3–4 researched Mobbin references** — the dominant inspiration set. How mature products solve this.
3. **0–1 local `.agents/ui` accepted anchor** — only when brand/shell fidelity is at real risk.

Keep the `.agents/ui` grounding mandatory even when it rides mostly as read context rather than an
attached image. When Jivesh wants local product anchors attached *as images too* and they don't fit
under the 5-cap, run a **second grounding-weighted pass** (screenshot + 4 local anchors) instead of
exceeding 5. Never pass more than 5 reference images in one call.

## Step 5 — Generate: problem + direction, then let yourself think

Give yourself **just enough** context, then invent. Do NOT prescribe a layout, component breakdown, or
visual solution unless Jivesh asked for that exact thing — over-specifying produces homogeneous
me-too concepts.

Assemble internally:

1. Problem statement — what we're solving.
2. Current situation and the direction we're heading.
3. Grounding packet — the `.agents/ui` files + canon IDs read above, adjacent primitives/tokens.
4. Every reference image's role, in order: "Image 1 = current shell — preserve nav/brand/typography;
   Images 2–5 = real-product references from Mobbin (<app + mobbin_url each>) — inherit information
   density, table/metric-card hierarchy, and interaction clarity, but do not copy their brand, color,
   or content."

Then generate **4–5 distinct directions** (one image per direction) with the native tool, passing all
composed references. Bring outputs back for feedback and iterate.

## Ground it in functionality — first principles, NOT decoration

The #1 reason concepts get rejected: a *pretty dashboard* filled with **filler** — random info cards,
"what this means" blurbs, decorative stat panels, nerdy metrics nobody asked for. Push back every time:

- **Think from the real user's POV.** "What does *this specific user* need to see and DO here?" — not
  "what data could we display." A solo business owner managing one location: their appointments/leads,
  next best actions, presence, review sentiment/rating, upcoming posts, a few real KPIs.
- **Every element must be intentional and functional.** No filler panels, no decorative cards, no text
  that only fills a column. If a user wouldn't act on it, leave it out.
- **Earn each component.** Fewer, denser-with-real-value sections beat a grid of half-useful widgets.
- **Borrow structure from the references, not their content.** Mobbin references show how strong
  products organize density and hierarchy — inherit that, not their specific metrics or copy.

State the audience and their actual job concretely so you reason about needs instead of inventing
widgets. Functionality and user intent first; visual polish second.

## Verify, archive, iterate

- After generating, confirm new PNGs were actually saved by the native tool under
  `$CODEX_HOME/generated_images/<uuid>/`. If you reply "Done" with no new PNG, the native gen did not
  happen — do not claim success; re-run.
- Native gen can leave a faint white "sticker" outline on cut-outs — add "no white/light outline,
  stroke, glow or sticker border; clean cut-out only" when relevant.
- Archive verified outputs into `~/Downloads/reach-redesign-concepts/{feature}/` (short snake_case
  slug like `microsite_editor`), preserving filenames unless a readable prefix helps.

## Common mistakes

- **Skipping Mobbin research** — a screenshot and a prose brief is not enough. Research the real
  category leaders, pick 4–5 by workflow shape, use them as references.
- **Citing Mobbin without using the image** — a `mobbin_url` you never downloaded is not a reference
  the tool can see. Download each pick, convert to PNG, pass it in `referenced_image_paths`.
- **Skipping `.agents/ui` grounding** — "match Locus" is not enough; read the live canon/exemplar/README.
- **References without roles** — say what to inherit, rethink, and not copy (including "do not copy the
  Mobbin apps' brand/color/content").
- **Blowing the 5-image cap** — run a second grounding pass instead of exceeding 5.
- **Filler layouts** — demand first-principles, user-POV, functional-only UI.
- **Any non-native path** — no HTML+screenshot, no Gemini/Vertex/Nano Banana.
