# Local additions (not shared)

Pick the reviewer lanes from `~/.claude/models.md`: for example a Codex `gpt-6-luna` lane and a Claude lane on the `reviewer` role. Launch each with T3 `delegate_task` (rules: `~/.claude/models.md` "Launch"): `target: {providerInstanceId: "codex", model: "gpt-6-luna"}` (or `"claudeAgent"` with the role's model from the Roles table), `mode: "async"`, a stable `clientRequestId`, and the first brief line `Role: read and follow ~/.claude/agents/reviewer.md`. Completion wakes this thread, so end the turn instead of polling. Never leave `model` unset.
