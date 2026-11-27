---
name: customer-email
description: "The repeatable way to plan, write, render and wire any email a product sends to a customer: lifecycle and founder notes, welcome, activation, trial reminders and endings, usage or limit notices, upgrade nudges, re-engagement, feedback asks, milestone and recap emails, product announcements, and transactional emails that should still read like a person wrote them. Use when drafting, reviewing or rewriting an email's subject, preview text or copy, when deciding what triggers an email and how often it sends, or when someone says an email feels generic, salesy, confusing, too long or 'not customer focused'. Any product (Reach, Locus, Keywords, AdStudio, Desk or a new experiment)."
disable-model-invocation: true
---

# Customer email

An email is one person interrupting another. It earns the open only if it is about the reader:
what they did, what changed for them, what they can do next. Every rule below comes from emails
Jivesh rejected or approved. Use `ste` for sentence-level prose.

## The loop

Run these in order. Write each answer as one line before drafting; a missing answer is why most
drafts get rewritten.

1. **Moment.** What just happened for this person, in their words, not the system's? ("You got so
   much done you hit the free limit", not "monthly quota exhausted".) If nothing happened for
   them, there is no email.
2. **Job.** The single outcome this email exists for. Pick one: celebrate, warn, unblock, explain
   a change, invite a reply, offer an upgrade. Two jobs means two emails or one job plus a P.S.
3. **Reader.** Who opens it, what they already know, and what they do not. Every fact you state
   needs its context in the same email: "calls reset on November 1" means nothing unless the
   email already said which calls and why they ran out.
4. **Proof from their data.** The one or two real facts that make it theirs: counts of what they
   did, their business name, their date. Decide the query, what counts (real outcomes, not
   previews or reads), and the fallback when the number is zero or the name is a placeholder.
5. **Trigger and frequency.** Which event sends it, how many times ever (once per person, once
   per period, every time), the dedupe marker that enforces it, and when it abstains (paid plan,
   wrong tenant, emails disabled, already sent). Default to once per person for anything
   personal; a repeat of a "you're special" note reads as automation.
6. **Subject and preview.** Write these last, from the reader's side. Lead with them or their
   result ("{firstName}, you're one of Reach's power users"). Never a counter, status code or
   system event ("You used all 100 this month" was rejected as "not at all customer focused").
   The preview text carries the moment in one line.
7. **Draft, then cut.** Write the full email, then remove every line that does not serve the job.
   Expect to cut a third.
8. **Render and judge.** Render the real template with real or sandbox data, read it at desktop
   and 390px, then fix (see "Review").

## Shape

The default for a person-to-person email. Fit it to the job; do not pad it to fill the shape.

```text
Greeting with first name
Who is writing, one line
The moment: what they did or what changed, with their real numbers
Why it matters, or what it means for them now (the job)
The one action, as a link on words, not a raw URL
Thanks, one line
Signature: name, role
P.S. optional: useful context, a tip or a related link (a reply ask only when the job is a conversation)
```

Worked example (the AI assistant limit email, approved 2026-10-16):

> Hi Priya,
>
> Jivesh here. I'm building Reach.
>
> You've made 28 changes to Bright Smile Dental on Google this month: 14 profile edits, 9 posts and
> 4 photo updates. That's more than almost anyone on the free plan, and honestly, it made my day.
>
> You got so much done that you've used all 100 AI assistant calls in this month's free plan.
> They reset on November 1.
>
> If you'd rather not wait, [Starter has no monthly limit].
>
> Thanks for giving Reach a real shot.
>
> Jivesh
> Founder, Reach
>
> P.S. If anything has felt useful, annoying or missing, just reply. I'd love to hear it.

It started as a feedback email with the limit bolted on at the end. It reads well now because it
has one job (the limit, explained by the reader's own work) and the feedback ask moved to the P.S.

## Copy rules

- **One focus.** One job and one action. A secondary ask goes in a P.S. after the signature.
- **Short and airy.** Paragraphs of one to three sentences, space between them. If it looks dense
  at a glance, it is too long.
- **Plain names for things.** Say what the reader sees: "AI assistant calls", "profile edits",
  "posts". Never internal terms (MCP, tool calls, quota, bucket, sync job).
- **Real numbers over adjectives.** "28 changes" beats "a lot of work". Never invent or round up a
  fact; if the data is missing, use the honest fallback sentence.
- **Humble through tone, not claims.** No "small team", "small startup" or "we're tiny". No
  trust language ("thanks for trusting us"). No fear hooks.
- **No reply ask by default.** Ask for a reply only when the email's job is a conversation and the
  reader gains something obvious from answering. Never invent a question to fill a P.S.; both
  "Which business do you lose the most customers to? Just reply" and "Is there a question your
  customers ask that I missed? Reply and I'll add it" were rejected (2026-10-16: "why would we
  send this ever"). A P.S. may carry useful context instead, or be left out.
- **One way to respond.** Do not list options ("two ways to tell me"). A question invites a reply
  by itself; skip "I read every one" lines.
- **No emoji** anywhere: subject, preview, body.
- **Links on words.** "Starter has no monthly limit" as link text, never a printed URL.
- **Personalisation that survives bad data.** First name falls back to "there". Placeholder or
  generated names ("Nicolas's business") fall back to the real entity name or "your business";
  never produce "X's business's". Plurals through ICU, lists through `Intl.ListFormat`.
- **Product-specific copy rules still apply.** For Reach: no "street", public copy never speaks as
  Reach in the first person (a founder note is the founder speaking), brand names transliterate in
  non-Latin locales.

## Design

- **A founder note is a letter.** No logo, no header bar, no hero image, no buttons. It opens on
  "Hi {name},". A 140px logo lockup was rejected as "way too big".
- **Branded or system emails** (receipts, booking confirmations) may carry a small brand row from
  the shared email shell; keep it compact.
- **Body type 14px, line height about 1.7**, about 22px between paragraphs, 32px card padding.
  Bigger reads as shouting in an inbox.
- **At most one visual**, and only if it is crafted to the standard of the product's landing page.
  Never paste landing sections, step cards or dashboard crops into an email.
- Keep the compliance footer (why they got it, company address) small and muted.

## Wiring it (in the Locus monorepo)

- **The worker sends, not the web app.** The web app hands off to the worker after its own
  transaction commits; a failed handoff is logged and never breaks the user's action.
- **Dedupe in the database.** Claim the marker atomically (`UPDATE ... SET sent_at = now() WHERE
  sent_at IS NULL RETURNING`) in the same transaction as the triggering event. A per-period marker
  only when the email is meant to repeat.
- **Build the facts at send time** in the worker, from the source tables, scoped to the tenant.
- **Respect the kill switches** (`REACH_EMAILS_ENABLED`, delivery pause) like every other owner
  email, and the owner's locale (`resolveReachAccountLocale`).
- **Every string goes through the product's i18n catalog.** Run the paid translation sync only
  after the copy is approved and Jivesh says yes.
- **Sender:** a real person's name and address with Reply-To to that inbox when the email invites
  a reply. Check that the sending domain is verified with the provider.
- **Reach email PRs are held.** Open as a draft; merge only after Jivesh approves the rendered
  HTML.

## Review

1. Render the real template to `~/Downloads/locus-html-plans/<email>.html`, with three cases: a
   typical reader, the zero or fallback case, and the worst case (very long name, missing first
   name, huge numbers, a non-Latin locale).
2. Screenshot at desktop and 390px in Ego Browser; check that nothing overflows.
3. Read it as the recipient, cold, in five seconds. Can you say what happened and what to do? Is
   there any fact without context, any internal word, any line that serves a second job?
4. Read the subject in an inbox list next to five real emails. Would you open it?
5. Hand Jivesh the file URLs (`file://...`), the subject and preview line, and the trigger and
   frequency in one line each.
