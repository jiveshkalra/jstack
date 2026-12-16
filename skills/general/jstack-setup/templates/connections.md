# Connections: the data each role's agent needs

Setup offers the connections for the person's role; "jstack update" (UPDATE.md) keeps them current. Offer, never
install unasked. A team can add its own servers in `local.md` next to the skill's `SKILL.md`.

**Easiest first.** Prefer a hosted server the person signs in to with their normal account. Anything
marked **needs a Cloud project** asks them to create a Google Cloud project and a sign-in client:
offer it only to developers, or when one person sets it up once for the whole team.

| Connection | For | How | Needs |
| --- | --- | --- | --- |
| Gmail, Google Calendar, Google Drive, Docs, Sheets (Claude's own connectors) | Everyone using Claude | Connect at claude.ai → Settings → Connectors; they then appear in Claude Code by themselves (`/mcp` lists them as `claude.ai …`). On a Team or Enterprise plan an Owner turns them on first. | A Google sign-in. Add the `drafts-only` hook (below) |
| Notion | Anyone whose work lives in Notion | `claude mcp add --transport http notion https://mcp.notion.com/mcp`, then `/mcp` to sign in. Codex: `codex mcp add notion --url https://mcp.notion.com/mcp`, then `codex mcp login notion` | A Notion sign-in |
| Mobbin | Design | Claude Code: `claude plugin marketplace add mobbin/skills` and `claude plugin install mobbin@mobbin`, then `/mcp` → mobbin → Authenticate. Codex: `codex plugin marketplace add mobbin/skills`, `codex plugin add mobbin@mobbin`, `codex mcp login mobbin` | A Mobbin account |
| Google's own Gmail, Drive, Calendar servers | Codex users, or teams that want Google's servers | `https://gmailmcp.googleapis.com/mcp/v1` (and `drivemcp`, `calendarmcp`, `docsmcp`, `sheetsmcp` the same way). Use `gmailmcp.googleapis.com/mcp/v1self` for Gmail: it has no send tools at all | **Needs a Cloud project** and an OAuth client marked for an AI agent |
| Google Analytics 4 (Google's) | SEO, growth | `claude mcp add analytics-mcp --scope user -e GOOGLE_APPLICATION_CREDENTIALS=<file> -e GOOGLE_CLOUD_PROJECT=<id> -- uvx analytics-mcp@latest`; read-only unless `--allow-write` | **Needs a Cloud project** with the Analytics APIs on, and `gcloud auth application-default login` |
| Google Search Console | SEO | No official server. `mcp-search-console` (community, MIT): `uvx mcp-search-console@latest` | **Needs a Cloud project** (OAuth client) or a service account added to the property |
| gog (Google in the terminal) | Developers | `brew install openclaw/tap/gogcli`, then `gog auth credentials set <client_secret.json>` and `gog auth add <email>`. Set `GOG_GMAIL_NO_SEND=1` in the agent's environment | **Needs a Cloud project** |

## Staying current

People on old versions are the usual reason "it isn't working". So:
- Hosted servers (a URL) update themselves. Only the address can go stale: check it matches this
  table.
- Local servers run through `uvx <package>@latest` or `npx -y <package>@latest`, never a pinned or
  globally installed copy, so every start runs the newest release.
- Plugins update with `claude plugin marketplace update` then `claude plugin update <plugin>` (Codex:
  its plugin update command).
- "jstack update" (UPDATE.md) lists each agent's servers (`claude mcp list`, `codex mcp list`), fixes any whose
  address or command differs from this table, and says which ones need a fresh sign-in.

## Sending stays with the person

An agent may read mail, search files and write drafts. Sending email, sharing files and inviting
people stay with the person. The `drafts-only.py` hook enforces it for connectors and for gog:
it blocks send, reply, forward, share and invite tools and commands, and allows drafts. Install it
with any mail, calendar or file connection.
