---
name: "Locus Feature Orchestrator"
description: "Notion-driven multi-agent orchestration for Locus Intelligence features: intake, PRD/context expansion, worktree/Neon sandboxing, Codex/implementation agent planning, visual concept generation, Notion feedback loops, and safe build handoff."
requiredSources:
  - notion
  - neon
---

# Locus Feature Orchestrator

Use this skill when a Locus Intelligence feature is driven from Notion and needs autonomous multi-agent product/design/engineering orchestration.

This skill is **not** a simple task-runner. It is the operating protocol for a Notion-native product engineering studio:

```text
Notion feature page + PRD + comments
  → Craft Agent orchestration
  → sandbox/worktrees/Neon branch
  → multi-agent research + brainstorming
  → UI concepts/images + architecture options + open questions
  → Notion write-back
  → Jivesh comments/answers in Notion
  → iteration
  → approved build handoff to Codex
```

## Required companion skills / disciplines

When this skill is active, also follow these skill patterns where applicable:

- `using-superpowers` — skill discipline comes first. If another skill is even 1% relevant, use/read it before acting.
- `brainstorming` — before implementation, clarify what problem is actually being solved and explore approaches.
- `dispatching-parallel-agents` — split independent research/brainstorming tracks into parallel subagents.
- `subagent-driven-development` / SADD — once implementation is approved, use fresh implementation subagents plus spec-compliance and code-quality review gates.
- `frontend-design` — visual/frontend concepts must be intentionally designed, not generic dashboard slop.
- `gemini-imagegen` — when concept images are needed and image generation is available, generate images and attach/write links back to Notion.
- `compound-docs` / compound engineering — when the workflow solves a reusable orchestration problem, capture it as durable, searchable process knowledge after verification.

## Core operating principle

The Notion page is usually **only the trigger and high-level problem statement**. It is not the complete spec.

The agent must expand the feature by combining:

1. Notion page content
2. PRD section/content
3. Notion comments and user answers
4. live platform app/service/package inspection
5. live platform worker/API/job inspection
6. live DB/Drizzle schema inspection
7. product reasoning
8. UX/design exploration
9. architecture/risk analysis

Do **not** assume the Notion page has enough detail. Fill blind spots through multi-agent exploration and write the questions back to Notion.

## Locus coordinates and config

Do **not** assume Jivesh's local folder layout on every machine. Resolve repo/worktree paths from the Locus CLI config first:

```text
~/.locus/config.json
```

Use:

```bash
locus doctor
locus feature show <feature-slug>
```

The config provides:

- `platformRepo` — main Locus Platform monorepo path
- `worktreeRoot` — root where feature worktrees are created
- `manifestRoot` — usually `~/.locus-feature-sandboxes`

Feature manifests live at:

```text
<manifestRoot>/<feature-slug>.json
```

The manifest is the source of truth for feature-specific paths:

- platform feature worktree
- apps/services/packages touched by the feature
- packages/db migration paths, when DB changes are involved
- Neon feature branch name/id

**Important:** Once a feature sandbox exists, agents must inspect and edit the feature worktrees from the manifest, not the main parent repos. Main repos are only fallbacks for initial discovery before sandbox creation.

Other fixed/shared values:

- Codex output root: `<manifestRoot>/codex-output/`
- Image concepts root: `<manifestRoot>/image-concepts/<feature-slug>/`
- Production Neon endpoint blocklist: `ep-ancient-mouse-a1jp3f2c`
- Locus dashboard visual reference: `<manifestRoot>/reference-images/locus-dashboard/sidebar-shell.png`
- Codex planning/build runs should use no sandbox/no approvals for this workflow: `codex exec --dangerously-bypass-approvals-and-sandbox ...` (Jivesh may call this “yolo”).

## Available local orchestration commands

```bash
# Provision sandbox: one platform monorepo worktree, env, manifest.
# No Neon branch by default (an idle branch bills for as long as it exists); add --neon
# up front only when the slice is already known to touch a schema.
locus feature init "<feature title>" --slug <feature-slug>

# Inspect existing sandbox manifest
locus feature show <feature-slug>

# Needed only if the slice turns out to touch a schema: provision a branch for the
# existing worktree, then generate/review/apply the migration.
locus feature db add <feature-slug> --product locus
locus db generate <feature-slug> --product locus --name <migration-name>
locus db migrate <feature-slug> --product locus
locus feature db drop <feature-slug> --product locus   # once the migration lands

# Retire the sandbox once the PR merges: worktree, branch, Neon branches, manifest.
locus feature cleanup <feature-slug>

# Provision/deploy a branch-specific Cloud Run test service using feature DB secrets
cd <platform-feature-worktree>
pnpm env:check
pnpm env:deploy --help

# Planning/Codex orchestration pass
locus codex-plan <feature-slug> --notion-page <page-id-or-url> --prd-file <prd-path> --feature-number <n>
```

`locus codex-plan` is expected to invoke Codex in no-sandbox mode. Do not use automated implementation agent wrappers; frontend implementation should be human-driven or handled by an implementation agent launched interactively from the platform worktree.

There is no `locus cloudrun` command. Use platform repo env/deploy tooling (`pnpm env:deploy`) until a product/service-aware deploy wrapper exists.

## Status model in Notion

The exact Notion database may have limited status options. Conceptually use this lifecycle even if it must be represented in page sections rather than properties:

1. `Today` / selected for intake
2. `Provisioning`
3. `Researching`
4. `Brainstorming`
5. `Design Review`
6. `Needs Clarification`
7. `Ready for Build`
8. `Building`
9. `Review`
10. `Done`

If Notion only supports `Not started`, `In progress`, `Done`, set the property to `In progress` and write the finer-grained phase into the page body.

## Full orchestration lifecycle

### Phase 1 — Intake from Notion

1. Search/fetch the Notion feature page.
2. Fetch comments/discussions if available.
3. Identify the matching PRD section, using:
   - feature number (`V3-F9`, `Feature 9`, etc.)
   - feature title
   - attached PRD path if provided
4. Extract:
   - problem statement
   - user stories
   - functional requirements
   - v1 scope
   - out of scope
   - resolved decisions
   - success metrics
   - unresolved gaps/blind spots
5. Derive a safe slug, e.g. `v3-f9-competition-audit`.

### Phase 2 — Sandbox provisioning

Run:

```bash
locus feature init "<feature title>" --slug <safe-feature-slug>
```

This provisions no Neon branch by default. If the PRD already makes clear the feature
touches a schema, add `--neon` to `feature init`; otherwise provision later, once
implementation confirms a schema change is actually needed:

```bash
locus feature db add <safe-feature-slug> --product locus
locus db generate <safe-feature-slug> --product locus --name <migration-name>
```

Then write sandbox details back to Notion:

- feature slug
- platform worktree path
- platform worktree path
- platform branch
- packages/db migration directory
- Neon branch name/id, or a note that no branch is provisioned yet
- safety result

If backend/cloud-worker remote testing is needed, provision a feature Cloud Run service:

```bash
cd <platform-feature-worktree>
pnpm env:check
pnpm env:deploy --help
```

The service must:

- be named from the feature branch/slug, e.g. `nbc-v3-f9-competition-audit`
- deploy from the platform feature worktree, not the base repo
- use the same secure secret-based env pattern as `nbc-workers`
- create feature-specific Secret Manager secrets for the feature DB URLs
- set `DATABASE_URL` and `DATABASE_URL_UNPOOLED` from those feature secrets
- set `LOCUS_FEATURE_SANDBOX=true`, `LOCUS_FEATURE_SLUG`, `NEON_BRANCH_ID`, and `NEON_BRANCH_NAME`
- refuse deployment if any DB URL contains `ep-ancient-mouse-a1jp3f2c`
- write the Cloud Run URL back to Notion after deployment

### Phase 3 — Multi-agent brainstorming layer

Use independent tracks. Dispatch in parallel when possible. Each track must inspect live code where relevant and return structured output to the synthesis layer.

Before dispatching tracks, resolve the feature worktrees from `locus feature show <feature-slug>` / the manifest. Every code-inspection track must use those feature worktrees if they exist:

- Frontend UX/design track inspects the platform feature worktree.
- Backend/jobs track inspects the platform feature worktree.
- DB/data track inspects the packages/db inside the platform worktree.

Do not let Codex or subagents inspect only the main parent repos once feature worktrees exist. If a worktree is missing, explicitly report that and either provision it or ask Jivesh before falling back to parent repos.

#### Track A — Product Strategy / Problem Framing

Goal: determine the real end outcome, not just the literal requested feature.

Must answer:

- What painful business problem is this solving?
- Who will use it and in what moment?
- What would make it a high-leverage workflow rather than a CRUD feature?
- What does an excellent outcome look like?
- What are 4-5 fundamentally different solution concepts?

Output:

- problem reinterpretation
- user journey
- success definition
- 4-5 product concepts with tradeoffs
- recommendation

#### Track B — Frontend UX / Dashboard Design

Use `frontend-design` discipline.

Before producing visual directions, this track must build a **Locus design-language brief** from two sources:

1. The saved dashboard reference screenshot:

```text
<manifestRoot>/reference-images/locus-dashboard/sidebar-shell.png
```

2. Live frontend codebase inspection.

Must inspect:

- app routes/nav
- dashboard shell/sidebar/topbar implementation
- current sidebar sections and navigation labels
- organization/location scope selector patterns
- user/account dropdown patterns
- dashboard surfaces
- existing forms/tables/charts/cards
- design system/components
- export/PDF patterns
- loading/empty/error states

The inferred Locus visual language should include:

- off-white/cream page canvas
- white sidebar with subtle divider
- maroon/burgundy Locus mark
- muted warm neutrals
- soft beige selected nav item
- thin rounded cards/buttons
- lucide-style outline icons
- compact enterprise dashboard density
- topbar filters/buttons consistent with screenshot
- restrained shadows and borders

Must produce 4-6 visual directions, for example:

1. Conservative native dashboard MVP
2. High-leverage decision-support workflow
3. Analyst-grade workspace
4. Domain-specific visualization-first experience
5. Shareable executive/operator artifact, only if relevant
6. Guided wizard + result narrative

For each:

- what screen looks like
- main components
- interaction flow
- pros/cons
- image-generation prompt

#### Track C — Visual Concept / Image Generation

Use actual raster image generation: Codex built-in `image_gen` / `.system/imagegen` skill, GPT-image, Gemini image generation, or another true image model. This track must not stop at prompts when image generation is available.

**Important:** HTML/CSS mockups rendered to screenshots do **not** count as image generation for this workflow. Browser screenshots, Playwright screenshots, SVG mockups, canvas renders, and hand-coded HTML prototypes are useful for deterministic UI prototyping, but they are not acceptable as the “visual concept images” Jivesh wants. The desired output should have the qualitative feel of GPT-image/Gemini UI concept generation, using the Locus screenshot as reference.

For UI-heavy features:

1. Before any visual generation work, explicitly load/use the Codex image generation skill: `.system/imagegen` / `$imagegen`. The run output should state that imagegen is loaded.
2. Follow imagegen's default path: built-in `image_gen` tool first. Do not use CLI fallback unless explicitly requested/confirmed by the user.
3. Generate 4-6 actual visual concept images from Track B using a true image model.
4. In Codex, explicitly invoke the `.system/imagegen` skill and built-in `image_gen` tool. Do not substitute HTML/CSS screenshots.
5. If imagegen cannot be loaded or built-in image_gen is unavailable in current Codex mode, stop the visual artifact portion and report a blocker instead of creating HTML screenshots.
6. Prefer 16:9 or 4:3 dashboard mockups.
7. Match Locus’ current frontend design language from repo inspection.
8. Save generated artifacts under:

```text
~/.locus-feature-sandboxes/image-concepts/<feature-slug>/
```

9. Publish generated images to stable public artifact URLs and embed them inline in Notion. Preferred command:

```bash
ntn login
```

This uploads images from `~/.locus-feature-sandboxes/image-concepts/<feature-slug>/` to the public GCS artifacts bucket and emits Notion-ready Markdown image embeds.

10. Add the emitted Markdown gallery to Notion using image syntax:

```markdown
![Concept Title](https://storage.googleapis.com/locus-agent-artifacts-geoclarity/locus-feature-concepts/<feature-slug>/<image-file>.png)
```

11. If direct Notion file upload is unavailable, this public-artifact URL path is the fallback and should still render inline in Notion.
12. If true image generation itself is unavailable, mark the visual track as **Blocked**, state the missing key/tool/capability, and still provide the full prompts. Do not silently fall back to HTML screenshots. Do not claim completion with prompts or HTML renders alone.

Prompt quality requirements:

- Do not send 1-2 paragraph shallow prompts.
- Each image-generation prompt must include:
  - PRD/problem context
  - user role and job-to-be-done
  - current Locus design language inferred from frontend code
  - explicit reference to `<manifestRoot>/reference-images/locus-dashboard/sidebar-shell.png` as the visual baseline
  - the screenshot-derived shell details: Locus logo/sidebar/topbar, off-white canvas, cream selected nav, muted maroon accents, thin borders, compact dashboard controls
  - exact screen being visualized
  - information architecture
  - primary components/cards/tables/charts/maps
  - realistic sample data
  - state being shown: empty/loading/preview/running/completed/partial failure/export
  - visual style, density, typography, color, and interaction feel
  - constraints and anti-patterns to avoid
- Let the image model “cook” with enough context to produce detailed product UI concepts, not generic SaaS mockups.

Do not let visual concepts become generic SaaS dashboards. Each concept needs a distinct product thesis and a generated image artifact or explicit blocker.

#### Track D — Backend / Workers / Jobs

Codex is preferred here.

Must inspect enough of the backend to understand existing capabilities and constraints, but the Notion output should stay architectural.

Must produce:

- background workflow concept
- async/job lifecycle
- integration boundaries such as Google Places, notifications, exports, and queueing
- validation and confirmation flow
- failure/retry strategy
- observability/logging needs

Avoid listing exact files or implementation tasks in the Notion brainstorm artifact.

#### Track E — DB / Drizzle / Data Model

Must inspect:

- `packages/db/src/schema/**`
- relations/query helpers
- auth helpers
- existing audit/report/history patterns

Must produce:

- conceptual entities and relationships
- audit lifecycle/status model
- snapshot/history strategy
- data retention assumptions
- safe schema-change posture using Drizzle TypeScript only

Avoid detailed table DDL, exact schema file names, or migration choreographies in the Notion brainstorm artifact. Those belong in a later implementation plan after approval.

Hard rule: **no hand-written SQL migration files**. Agents may only propose/edit Drizzle TypeScript schema in build phase.

#### Track F — Risk / Edge Cases / Compliance

Must analyze:

- API quotas and costs
- incomplete Google Places data
- duplicate/inactive/suspicious locations
- fair comparison when client/competitor footprints differ
- internal-only access control
- privacy/client visibility boundaries
- long-running jobs and partial failures
- export correctness

Output must include open questions for Jivesh and suggested defaults.

### Phase 4 — Synthesis layer

A synthesis agent reads all track outputs and writes one coherent recommendation.

It must not merely summarize. It must decide.

**Important output style:** The Notion write-back is a **Compound Engineering style brainstorming/requirements artifact**, not an implementation plan. Do not fill Notion with file paths, exact component names, endpoint filenames, or step-by-step code tasks. Repo inspection is for grounding and feasibility only; abstract the output back up to product, experience, and architecture layers.

Required synthesis output:

```markdown
# Agent Brainstorming Brief

## Core Feature
What are we building in one clear paragraph?

## Why This Exists
Problem statement, user pain, business value, and why now.

## PRD Interpretation
What the PRD says, what it implies, and where it is intentionally broad or under-specified.

## End Outcome We Actually Want
The ideal product/business outcome, even if it differs from the literal PRD wording.

## Solution Concepts Explored
3-5 concepts, each with:
- thesis
- user experience
- business upside
- tradeoffs
- risks
- when to choose it

## Recommended Direction
The chosen product/architecture direction and why.

## High-Level Product Architecture
Layered architecture only:
- UX flow
- workflow/state model
- data concepts
- async/background processing concept
- reporting/export concept
- access boundary
- observability/operational confidence

No file lists here.

## Visual Concepts
Generated images or explicit blocker, with full rich prompts and design rationale.

## Requirements We Should Treat As Real
Behavioral/product requirements derived from PRD + brainstorming.

## Open Questions for Jivesh
Prioritized questions with suggested defaults.

## What Is Out of Scope For V1
Clear non-goals.

## Next Decision
Needs Clarification / Design Review / Ready for Build.
```

### Phase 5 — Notion write-back

Notion is the primary I/O layer.

Write back:

- sandbox status
- sub-agent outputs or summarized track outputs
- final synthesis
- open questions
- visual concepts with actual generated image artifacts when available
- image paths/attachments and full generation prompts
- recommended status

If Codex cannot write to Notion due MCP approval in non-interactive mode:

1. Codex writes final output to `~/.locus-feature-sandboxes/codex-output/<slug>-*.md`.
2. Craft Agent reads that file.
3. Craft Agent writes the content to Notion using Notion MCP.

### Phase 6 — User feedback loop

On subsequent runs:

1. Fetch Notion page again.
2. Fetch page comments/discussions.
3. Detect Jivesh’s answers/selected direction.
4. Update the plan, ask follow-up questions, or move to implementation readiness.

The agent should treat Notion comments as authoritative user feedback.

### Phase 7 — Build handoff only after approval

Do not implement during brainstorming/planning.

Only start build when Notion indicates approval, e.g.:

- explicit comment from Jivesh
- `Ready for Build`
- `Build Approved = true`
- clear approval instruction in page body

Recommended implementation split:

- Codex/platform implementation agent for platform monorepo + Drizzle
- SADD-style review gates after each implementation task:
  1. implementer subagent
  2. spec compliance reviewer
  3. code quality reviewer
  4. final integrated review

### Frontend UI/UX handoff

When a feature has generated visual concepts, the implementation agent must not implement frontend UI from prose alone. Before frontend implementation, pass:

- feature slug
- Notion page ID/URL
- approved product direction
- PRD interpretation
- user decisions/comments
- local generated image folder: `<manifestRoot>/image-concepts/<feature-slug>/`
- Locus reference screenshot: `<manifestRoot>/reference-images/locus-dashboard/sidebar-shell.png`
- platform feature worktree path

The implementation agent must launch from the platform feature worktree, inspect the current shell/sidebar/topbar/design system, inspect the generated images directly, and implement against the approved visual direction rather than inventing a generic SaaS alternative.

Backend/DB work should remain Codex/SADD-gated unless the approved frontend task explicitly requires coordinated backend changes.

Once the integration PR merges, inspect `locus feature row status <feature-slug>` and retire
the sandbox with `locus feature cleanup <feature-slug>`. A row PR merged into its parent is
stack progress, not release proof. Cleanup refuses dirty or active collector and row worktrees,
open row PRs, and an integration branch that has not reached its release base.

## DB safety rules

These are non-negotiable:

- Never run direct Drizzle push commands.
- Never write direct SQL migration files.
- Never hand-edit files under `packages/db/drizzle/` unless explicitly approved for a generated artifact workflow.
- Schema changes must be Drizzle TypeScript changes under `packages/db/src/schema/**`.
- DB sync must use:

```bash
locus db generate <feature-slug> --product locus --name <migration-name>
# review generated migration.sql
locus db migrate <feature-slug> --product locus
```

- Refuse if any DB URL contains:

```text
ep-ancient-mouse-a1jp3f2c
```

## Automation prompt requirements

Scheduled Notion intake prompts should say:

- identify selected/today feature pages
- read PRD context if available
- provision sandbox if missing
- run multi-agent brainstorming tracks
- generate visual concepts/prompts/images
- synthesize recommendation
- write everything back to Notion
- do not implement until approval
- do not run real DB migrations
- do not write manual SQL migrations

## Compound engineering / memory capture

After a workflow pattern is verified working, capture durable process knowledge:

- what broke
- what fixed it
- exact command or config
- safety constraints
- reusable prompt pattern
- Notion/Codex/Craft handoff caveats

Use compound-docs-style documentation only for verified, reusable learnings. Do not create stale architecture snapshots.
