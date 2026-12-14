# Repository instructions

Run last30days from the repository root. Before invoking the engine, set LAST30DAYS_CONFIG_DIR to the absolute path of .config/last30days in this repository. On a fresh checkout, copy .config/last30days/.env.example to .config/last30days/.env if absent. Use the skill's normal save-directory resolver.

## Agent skills

### Issue tracker

Issues are tracked in GitHub Issues. See `docs/agents/issue-tracker.md`.

### Triage labels

The tracker uses the five default triage labels. See `docs/agents/triage-labels.md`.

### Domain docs

This is a single-context repository. See `docs/agents/domain.md`.
