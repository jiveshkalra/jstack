---
name: Locus Feature Planning Room
description: Chat-first Locus feature planning workflow. Uses Notion only as intake/archive, keeps the live product/design/architecture conversation inside Craft Agent, and delegates true image generation to Codex imagegen with full project context.
---

# Locus Feature Planning Room

Use this skill when Jivesh wants to explore or plan a Locus Intelligence feature from a Notion page, PRD, rough idea, or feature slug, but the idea is still ambiguous and needs live steering.

This skill intentionally replaces the old pattern of “agent thinks alone, writes a giant Notion artifact.” Notion is the intake and archive layer. Craft Agent chat is the planning room.

## Mandatory Skill Chain

This planning room is not a standalone lightweight prompt. It must orchestrate the existing thinking/process skills.

At the start of any run, explicitly load/apply these skills or their equivalent instructions:

1. **`using-superpowers`** — meta-rule: if a relevant skill might apply, use it before acting.
2. **`brainstorming`** — Craft-native interactive brainstorming discipline: clarify WHAT before HOW, ask one steering question at a time, explore approaches.
3. **Codex `ce:brainstorm` / `ce-brainstorm`** — Compound Engineering brainstorming loop for serious product/requirements thinking.
4. **`subagent-driven-development` / SADD** — do not execute implementation during planning, but keep SADD as the required later execution gate once a plan is approved.
5. **`frontend-design`** when UX/UI or visual product direction is part of the feature.
6. **Codex `$imagegen` / `.system/imagegen`** when generating images.

If this skill is invoked and these are not loaded or consciously applied, the run is incomplete.

The planning-room agent should announce:

```markdown
Using planning-room with:
- using-superpowers
- brainstorming
- CE brainstorm loop
- SADD gates for later implementation
- frontend-design/imagegen if visuals are needed
```

## Core Principles

1. **Craft Agent chat is the planning surface.** Do the live product/design/architecture discussion in the current Craft session or a spawned Craft session.
2. **Notion is intake and archive only.** Read the Notion feature page, comments, and attachments. Do not write a full Notion artifact until Jivesh explicitly approves the direction.
3. **No premature implementation plan.** Do not list exact files/components/endpoints unless Jivesh asks for build planning.
4. **Iterate with Jivesh before finalizing.** Start with concise alternatives, questions, and tradeoffs. Let Jivesh steer.
5. **True image generation must go through Codex.** Normal Craft Agents cannot generate raster UI images. For visuals, delegate to Codex with full repo/project context and force `$imagegen` / `.system/imagegen` + built-in `image_gen`.
6. **HTML screenshots do not count.** Codex must not satisfy visual generation with HTML/CSS, SVG, canvas, Playwright screenshots, browser screenshots, or deterministic prototypes.

## When Invoked

The user may provide any of:

- a Notion feature page URL or page ID
- a feature slug like `v3-f9-competition-audit`
- a short feature label like `F9`
- a rough feature idea

If the Notion page is ambiguous, ask one clarifying question or search Notion for likely feature pages.

## Required Context

Resolve Locus coordinates dynamically from the CLI config and feature manifest:

```text
~/.locus/config.json
```

Use:

```bash
locus doctor
locus feature show <feature-slug>
```

The config provides main repo paths and `worktreeRoot`; the manifest provides the actual feature worktrees. Once a feature sandbox exists, use the manifest/worktree paths as the source of truth:

- platform feature worktree for frontend/UX inspection
- platform feature worktree for backend/jobs inspection
- packages/db inside the platform worktree for DB/data inspection

Do **not** inspect only the main parent repos if feature worktrees exist. Main repos are only fallbacks before sandbox creation or when explicitly approved by Jivesh.

Common manifest-derived locations:

- Feature manifests: `<manifestRoot>/<slug>.json`
- Codex outputs: `<manifestRoot>/codex-output/`
- Image concepts: `<manifestRoot>/image-concepts/<slug>/`
- Published image markdown: `<manifestRoot>/published-image-markdown/<slug>.md`
- Locus visual reference: `<manifestRoot>/reference-images/locus-dashboard/sidebar-shell.png`

## Workflow

### 0. Mandatory skill loading and live project reconnaissance before planning

Before any repo scan or response, load/apply the mandatory skill chain above. In particular:

- Use `using-superpowers` as the meta-process.
- Use `brainstorming` for interactive Craft chat behavior.
- Use CE `brainstorm` loop for Compound Engineering pressure-testing.
- Keep SADD as a hard gate: no implementation until a requirements direction is approved and an implementation plan exists.

Then perform project reconnaissance.


Do not start ideating from Notion/PRD alone. Notion is usually a shell and PRD is broad. The agent must first inspect what Locus already has.

Before proposing directions, perform a grounded reconnaissance pass across:

1. **Existing feature sandbox/manifest first** — if one exists, all inspection should happen in its feature worktrees, not the main parent repos.
2. **Database / Drizzle schema first** — inspect the packages/db inside the platform worktree when available; this is usually the best source of truth for what data exists and what product concepts are already encoded.
3. **Frontend feature worktree** — routes, dashboard shell, existing feature surfaces, UX patterns, filters, reports, tables, maps, exports.
4. **Workers backend feature worktree** — APIs, jobs, queues, external integrations, Google/Places patterns, exports, notifications, auth/access boundaries.

The planning-room agent must behave like: “Before I brainstorm, let me load the right skills, then understand the product substrate.”

Minimum reconnaissance checklist:

```bash
# Resolve config and feature sandbox if known
locus doctor
locus feature show <slug> || true
cat ~/.locus/config.json 2>/dev/null || true

# DB first: schema and product vocabulary
find <platform_worktree>/packages/db -maxdepth 4 -type f \
  \( -name '*.ts' -o -name '*.sql' -o -name 'drizzle.config.*' -o -name 'package.json' \) \
  | sed -n '1,200p'

grep -RniE '<feature keywords>|competitor|audit|review|rank|keyword|place|location|report|export|google|business|visibility' <platform_worktree>/packages/db/src <platform_worktree>/packages/db/drizzle 2>/dev/null | head -120

# Frontend: existing product surfaces and patterns
find <platform_worktree> -maxdepth 5 -type f \
  \( -name 'page.tsx' -o -name '*.tsx' -o -name '*.ts' \) \
  | grep -E 'dashboard|report|audit|competitor|location|analytics|review|keyword|map|export' \
  | sed -n '1,160p'

grep -RniE '<feature keywords>|competitor|audit|review|rank|keyword|place|location|report|export|visibility' <platform_worktree>/apps <platform_worktree>/packages 2>/dev/null | head -160

# Backend/cloud workers: existing APIs/jobs/integrations
find <platform_worktree> -maxdepth 5 -type f \
  \( -name '*.ts' -o -name '*.tsx' -o -name '*.mjs' -o -name 'package.json' \) \
  | grep -E 'worker|router|api|job|queue|google|place|report|export|audit|competitor|location|keyword|rank' \
  | sed -n '1,160p'

grep -RniE '<feature keywords>|competitor|audit|review|rank|keyword|place|location|report|export|google|visibility|queue|job' <platform_worktree>/services <platform_worktree>/packages/db 2>/dev/null | head -160
```

Adapt `<feature keywords>` to the Notion/PRD feature. For F9, examples include: `competition`, `competitor`, `audit`, `keyword`, `ranking`, `visibility`, `places`, `report`.

Read the most relevant files found. Do not rely only on grep snippets. Inspect enough real code/schema to understand:

- what tables/entities already exist
- what relationships and IDs matter
- what data is already available vs missing
- whether similar features already exist
- how current frontend pages shape user workflow
- how backend jobs/API flows are structured
- which integrations already exist
- what can be reused conceptually

Only after this reconnaissance should the agent produce product directions.

The first planning output must include a compact section:

```markdown
## Grounding From Existing Product
### DB / Data Reality
...
### Frontend Reality
...
### Backend / Jobs Reality
...
### What This Means For The Feature
...
```

If repo paths or feature sandbox are missing, say exactly what was missing and ask Jivesh whether to provision/open the sandbox. Do not silently skip project reconnaissance. If worktrees exist, do not substitute parent repo inspection for worktree inspection.

### 1. Intake from Notion, but do not overproduce

Read the Notion source guide before using Notion tools if it has not already been read this session.

Fetch:

- feature page title/content
- page comments/discussions if relevant
- attached PRD/context if available
- prior agent outputs, but treat them as suspect until Jivesh confirms

Then actively look for richer PRD/context files. Notion feature pages are often only a shell; the PRD usually contains the essence.

PRD discovery should check, in order:

1. Current session attachments, especially files named like `PRD`, `Product Requirements`, `V3`, `Locus`, or the feature code.
2. `~/Downloads` for recent PRD-like files.
3. Current session root and `attachments/` directory.
4. Locus project docs if relevant.
5. Existing feature sandbox or codex-output folders for prior briefs.

Useful commands/patterns:

```bash
find "$HOME/Downloads" \
  -maxdepth 2 -type f \
  \( -iname '*prd*' -o -iname '*product*requirements*' -o -iname '*locus*' -o -iname '*v3*' \) \
  -print

find "$HOME/.craft-agent/workspaces/my-workspace/sessions" \
  -path '*/attachments/*' -type f \
  \( -iname '*prd*' -o -iname '*product*requirements*' -o -iname '*locus*' -o -iname '*v3*' \) \
  -print
```

Prefer the most recent plausible PRD, but do not silently assume if multiple candidates are close. Show the top candidates and ask Jivesh which one to use.

When a PRD is found, read it before planning and explicitly map:

- what Notion says
- what the PRD says
- where Notion is too thin or misleading
- what the actual feature essence appears to be

Summarize the intake in chat in 5-10 bullets max, with a dedicated `Notion vs PRD` mini-section.

Do **not** write back to Notion yet unless Jivesh explicitly asks.

### 2. Create or continue a Craft planning room

If the user asks to create a separate focused room, use `spawn_session` with a name like:

`Planning Room — <Feature Title>`

The spawned session prompt should include:

- explicit instruction to load/apply `using-superpowers`, `brainstorming`, CE `brainstorm`, and SADD gates before responding
- Notion page ID/URL
- feature slug if known
- discovered PRD/context file paths, especially from Downloads/session attachments
- a compact Notion-vs-PRD interpretation
- repo/worktree paths
- mandatory instruction to inspect packages/db first, then relevant apps/services/packages before brainstorming
- mandatory instruction to use CE brainstorming loops: problem framing, product pressure-test, approaches, tradeoffs, right-sized requirements, and one-question-at-a-time steering
- instruction to include a `Grounding From Existing Product` section before any recommendations
- current known decisions
- instruction to remain chat-first and not write Notion until approval
- instruction to use Mermaid diagrams, datatables, and concise sub-agent perspectives in chat
- instruction to ask Jivesh targeted steering questions before finalizing

If staying in the current session, perform the same planning-room behavior here.

### 3. Start with a CE steering brief, not a finished artifact

Before the first steering brief, confirm which skills/processes are active. The response should explicitly say that `using-superpowers`, `brainstorming`, and CE brainstorm are being used, and that SADD is reserved as the later implementation gate.

Before the first steering brief, confirm which PRD/context file is being used. If no PRD was found, say that clearly and ask whether Jivesh wants to attach/provide one.

Also confirm which repos/worktrees were inspected. If DB/platform were not inspected, do not pretend to be grounded — inspect them first or explain the blocker.

The first response should be short and interactive:

```markdown
## Active Process
- using-superpowers: loaded/applied
- brainstorming: loaded/applied
- CE brainstorm loop: loaded/applied
- SADD: reserved as implementation gate after approval

## Context I Used
- Notion: ...
- PRD/context: ...
- DB inspected: ...
- Frontend inspected: ...
- Backend inspected: ...

## Grounding From Existing Product
### DB / Data Reality
...
### Frontend Reality
...
### Backend / Jobs Reality
...
### What This Means For The Feature
...

## Notion vs PRD
- Notion shell says: ...
- PRD essence says: ...
- My interpretation: ...

## What I Think This Feature Is
...

## 3-5 Plausible Directions
1. Conservative MVP — ...
2. Operator Workbench — ...
3. High-Leverage Workflow — ...
4. Non-obvious Challenger — ...

## My Current Recommendation
...

## Decisions I Need From You
1. ...
2. ...
3. ...
```

Use diagrams where helpful. Prefer compact visuals over long prose.

### 4. Run CE brainstorming loops and sub-agent-style tracks inside chat

The planning room must use CE brainstorming behavior, not a single-pass summary:

1. **Problem framing loop** — what is the actual user/business problem?
2. **PRD pressure-test loop** — what is underspecified, too literal, or potentially wrong?
3. **Existing-product grounding loop** — what does DB/platform imply we can actually build well?
4. **Solution-space loop** — compare 3-5 product directions.
5. **Recommendation loop** — make a provisional recommendation with tradeoffs.
6. **Steering loop** — ask Jivesh one high-leverage question at a time before finalizing.
7. **Requirements capture loop** — only after alignment, capture right-sized requirements.

Every track must be grounded in the reconnaissance pass. If a track makes a claim like “we can use X data” or “backend can do Y,” it should trace back to something found in DB/platform inspection or clearly label it as an assumption.

Maintain compact perspectives:

- Product Strategy
- UX / Product Design
- Visual Direction
- Backend / Jobs
- DB / Drizzle Conceptual Architecture
- Risk / Edge Cases

Each perspective should be brief and decision-oriented. Avoid file-level implementation details.

### 5. Use charts/tables in Craft chat

For comparisons, use:

- Mermaid flowcharts for product flows and architectures
- datatables for option matrices
- short bullet tradeoffs

Do not force these into Notion prematurely.

## Codex CE + Image Generation Bridge

When Codex is used for visual concepts or deeper product thinking, its prompt must also explicitly invoke CE brainstorming before imagegen. Codex should not only generate images; it should understand the feature through CE-style context, repo grounding, and product pressure-testing first.


Use this section when visual concepts are needed.

### Why Codex is required

Normal Craft Agent cannot directly generate GPT/Gemini-quality raster UI images. Codex can use its image generation skill and built-in `image_gen`, so visual concept generation must be delegated to Codex.

### Pre-flight requirements

Before running Codex:

1. Resolve the feature manifest with `locus feature show <slug>`.
2. Complete the mandatory reconnaissance pass using the feature worktrees: packages/db first, then relevant apps/services/packages in the platform worktree.
3. Inspect current frontend shell/sidebar/topbar in the platform feature worktree enough to describe Locus design language.
4. Include the actual visual reference image from the manifest root:
   `<manifestRoot>/reference-images/locus-dashboard/sidebar-shell.png`
5. Provide concrete platform monorepo/worktree/manifest context, not just a short prompt.
6. Include a compact `Existing Product Grounding` section in the Codex prompt summarizing DB/data reality, frontend reality, and backend/jobs reality.
7. Make the output count small first, usually 3 images, so Jivesh can judge quality before scaling to 6+.
8. Explicitly require Codex to load `$imagegen` / `.system/imagegen` and use built-in `image_gen`.
9. Explicitly forbid HTML/CSS screenshot substitutes.

### Codex command pattern

Codex CLI uses `-p` for a config profile, not for the prompt. If a real profile exists, pass it with `-p <profile>`. Do **not** invent a profile. If no profile exists, omit `-p` and pass the detailed prompt through stdin.

Preferred non-interactive pattern:

```bash
cat > /tmp/locus-<slug>-visual-prompt.md <<'PROMPT'
Use $imagegen.
Use ce:brainstorm / ce-brainstorm.

You are running a Compound Engineering grounded TRUE IMAGE GENERATION visual concept pass for Locus Intelligence.

Before generating images:
- Load/apply CE brainstorming behavior.
- Pressure-test the feature idea against PRD, Notion, DB, frontend, and backend reality.
- Do not produce a giant requirements doc; produce just enough product synthesis to guide image generation.

Hard requirements:
- First load/use Codex CE brainstorm skill: ce:brainstorm / ce-brainstorm.
- Then load/use Codex image generation skill: $imagegen / .system/imagegen.
- Announce that imagegen is loaded.
- Use built-in image_gen as the default path.
- Use the provided Locus dashboard screenshot as style/composition reference if supported.
- Do NOT create HTML, CSS, SVG, canvas, Playwright screenshots, browser screenshots, or deterministic mockup screenshots.
- If built-in image_gen is unavailable in this Codex mode, STOP and report the blocker. Do not fake images.

Feature slug: <slug>
Notion page: <notion_page_id_or_url>
Platform worktree: <platform_feature_worktree>
DB package: <platform_feature_worktree>/packages/db
Relevant apps/services: apps/* and services/* as needed
Reference screenshot: $HOME/.locus-feature-sandboxes/reference-images/locus-dashboard/sidebar-shell.png
Output dir: $HOME/.locus-feature-sandboxes/image-concepts/<slug>

Project context:
- What the feature is
- Current user decisions
- Current unknowns
- Notion page summary
- PRD/context file path and relevant PRD interpretation
- Differences between the Notion shell and PRD essence
- Existing Product Grounding:
  - DB / data reality: relevant tables/entities/relationships/data already available
  - Frontend reality: relevant routes/pages/patterns/surfaces already available
  - Backend/jobs reality: relevant APIs/jobs/integrations/workflows already available
  - Reuse opportunities and constraints
- Locus visual baseline: white sidebar, cream canvas, burgundy accent, muted warm neutrals, beige selected nav item, compact enterprise density, thin rounded cards/buttons, lucide-style icons, restrained shadows/borders, topbar scope/account controls
- What to avoid: generic SaaS dashboards, random design systems, PDF-first reports unless explicitly requested, HTML screenshot outputs

Generate exactly 3 true imagegen outputs first:
1. <filename-01>.png — <screen purpose>
2. <filename-02>.png — <screen purpose>
3. <filename-03>.png — <screen purpose>

For each image:
- Use a rich creative brief.
- Save/move final image into the output dir with the exact filename.
- Report generation method used.

After images are generated:
- Use `ntn files create` and `ntn api` to attach each generated asset as a native Notion block.
- Return local paths and the Notion page URL; do not create public GCS URLs.
- Do not update Notion unless Craft/Jivesh requested it.
- Include a short CE synthesis: core problem, product thesis, directions considered, and why these images are the right visual probes.
PROMPT

codex exec \
  --cd <backend_or_frontend_worktree> \
  --add-dir <other_worktree> \
  --add-dir "$HOME/.locus-feature-sandboxes" \
  --image "$HOME/.locus-feature-sandboxes/reference-images/locus-dashboard/sidebar-shell.png" \
  --dangerously-bypass-approvals-and-sandbox \
  --output-last-message "$HOME/.locus-feature-sandboxes/codex-output/<slug>-visual-last-message.md" \
  - < /tmp/locus-<slug>-visual-prompt.md
```

If using a configured profile:

```bash
codex exec -p <profile> ... - < /tmp/locus-<slug>-visual-prompt.md
```

Again: only use `-p` when that profile actually exists in `~/.codex/config.toml`.

### Verify Codex did true imagegen

After Codex runs, verify:

- New files appeared in `~/.codex/generated_images/...`
- Final images were copied to `$HOME/.locus-feature-sandboxes/image-concepts/<slug>/`
- No `.html` storyboard was created as the source of truth
- The Codex final response says built-in `image_gen` was used
- The generated assets appear as native blocks on the requested Notion page

If verification fails, tell Jivesh clearly and do not present the images as true imagegen outputs.

## Final Notion Writeback

Only after Jivesh says the direction is good, write a compact Notion artifact with:

- Core Feature
- Why This Exists
- Chosen Direction
- Rejected Alternatives
- High-Level Product Architecture
- Visual Concepts / Public URLs
- Requirements We Should Treat As Real
- Open Questions
- Out of Scope
- Next Decision

Keep it archival and concise. The detailed debate belongs in Craft chat.

## Anti-patterns

Avoid:

- Writing a giant Notion brief before Jivesh reacts
- Treating the PRD as final spec
- Exact file-change lists in Notion-facing planning
- Using HTML screenshots as “generated images”
- Letting Codex generate visuals without repo/design context
- Publishing visuals without public URLs
- Starting implementation before explicit approval
