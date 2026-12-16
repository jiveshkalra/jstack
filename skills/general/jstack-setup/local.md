# Local additions (the Locus team)

Read with SETUP.md and `templates/connections.md`. These are the team's own roles and servers.

## Team roles

When setting up someone on the Locus team, ask which team they are on, then offer:

| Team | Connections |
| --- | --- |
| GBP and Ads | Locus Intelligence server; Claude's Gmail, Calendar, Drive connectors; Notion if they use it |
| SEO | Claude's Google connectors for now (decided 2026-12-02). Search Console and Google Analytics data will come through the Locus servers later, not a Google Cloud project. Visibility has no server yet: say so, don't invent one |
| Marketing | Locus Desk server; Claude's Google connectors; Mobbin if they make designs |
| Design | Mobbin; Notion if they use it |
| Developers | Everything they ask for; gog if they want Google in the terminal |

Google Analytics, Search Console and gog need a Google Cloud project and sign-in client. Members
do not create their own; offer these only to developers. The team gets that data from the Locus servers.

## Team servers

Both sign in with the person's Locus account (OAuth); there is no API key.

| Server | Claude Code | Codex |
| --- | --- | --- |
| Locus Intelligence (GBP and Ads) | `claude mcp add --transport http locus https://app.locus-intelligence.com/api/mcp`, then `/mcp` to sign in | `codex mcp add locus --url https://app.locus-intelligence.com/api/mcp`, then `codex mcp login locus` |
| Locus Desk | `claude mcp add --transport http locus-desk https://desk.locus-intelligence.com/api/mcp`, then `/mcp` | `codex mcp add locus-desk --url https://desk.locus-intelligence.com/api/mcp`, then `codex mcp login locus-desk` |

Both are hosted, so they update themselves; "jstack update" (UPDATE.md) only checks the address is still this
one. Sources: `apps/locus-web/mcp-public/SETUP.md` and the Desk docs page "AI connections".
