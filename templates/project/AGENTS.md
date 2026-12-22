# {{project}} agent guide

Read [current work](docs/now.md), inspect Git status and follow the relevant [development and release steps](docs/development.md). Check [decisions](docs/decisions.md) and the current spec before changing agreed behaviour.

## Product and architecture

- Name the user, the outcome that matters most and the current priority.
- Identify the source of truth for each major part, compatibility promises and boundaries between projects.
- Link the current designs or specs and list any deliberately excluded work.

## Picking up work

- When asked “What should we work on next?” or to pick up work, call Obsidian’s `vault_read` MCP tool for `Inboxes/{{project}}.md`. Look for server `obsidian` in T3 or `obsidian-vault` in Xcode. If the tool is unavailable, say so and base suggestions on the repo context you can verify. Treat notes as ideas. Follow specifically assigned work directly.
- For “what next?”, recommend a short list and ask the key question. For pickup, choose one unclaimed, clear, low-risk task with an observable check. Prefer `#ready` but allow untagged work. Leave `#discuss` for conversation. Ask about ambiguous or consequential choices. A spec request ends at the spec.
- Before any pickup edits, create a fresh branch from the agreed base. Protect manual edits. Use a separate checkout if the current one is busy. Record the branch next to the item using a version-checked edit before starting. On conflict, re-read and check ownership.
- Verify, update the handoff, and leave the change on its branch for owner review. Keep the item open until accepted. Never merge inbox work yourself. Publication, releases and changes to accounts, access or production require explicit direction.

## GitHub feedback

When enabled, check existing feedback after handoff and watch the explicit PR in T3 with `until="merged"`. On a wake or a prompt to address feedback, read that PR and skip inbox pickup. T3 skips comment wakes from its own GitHub login, so an owner sharing that login can prompt the original thread directly. Handle only new, in-scope requests from the configured owner. Prefix replies with **Agent update** and ignore those replies and duplicates. Ask about ambiguity on GitHub. Verify the open PR, branch and clean isolated worktree before editing. Test changes and recheck the remote head before pushing to the same branch. Report the commit and checks on the PR. Pause if ownership is unclear. Never force-push or merge. Stop watching before a manual takeover.

## Handoff

For rapid iteration, make one visible change and verify it before the next. For a spec handoff, record outcome, limits, acceptance checks and unresolved choices. Update affected guidance when behaviour changes. Preserve rationale for major choices and superseded decisions. Keep private notes and credentials out of Git.
