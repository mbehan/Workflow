# {{project}} agent guide

Read [current work](docs/now.md), inspect Git status and follow the relevant [development and release steps](docs/development.md). Check {{decisions}} before changing agreed behaviour.

For hands-on development, follow the current prompt and this project’s own guidance. Use the inbox steps for requested or scheduled inbox work. During hands-on work, use those steps or leave a handoff when asked.

## Product and architecture

Keep this guide current as the project develops. When work changes agreed priorities, architectural principles or project boundaries, update the affected guidance as part of the same change.

- Name the user, the outcome that matters most and the current priority.
- Identify the source of truth for each major part, compatibility promises and boundaries between projects.
- Link the current designs or specs and list any deliberately excluded work.

When a topic needs more detail, create or extend a dedicated document and link it here. For example, a larger project can keep component boundaries and dependency rules in `docs/architecture.md`. Keep a short summary here and maintain the details in the linked document.

## Picking up work

If the optional `$inbox-workflow` skill is installed, use it for the requested inbox mode.

- When asked “What should we work on next?” or to pick up work, call Obsidian’s `vault_read` MCP tool for `Inboxes/{{project}}.md`. Use the Obsidian MCP server configured for this session. Common names are `obsidian` and `obsidian-vault`. If the tool is unavailable, say so and base suggestions on the repo context you can verify. Treat notes as ideas. Follow specifically assigned work directly.
- For “what next?”, recommend a short list and ask the key question. Skip `#manual` items in suggestions, pickup and exploration, even with `#ready` or `#discuss`. Recheck before claiming. For interactive pickup, choose one unclaimed, clear, low-risk task with an observable check. Prefer `#ready` but allow untagged work. Leave `#discuss` for conversation. Ask about ambiguous or consequential choices. A spec request ends at the spec.
- For a fresh inbox edit or a ready-only schedule, consider only eligible unchecked `#ready` items. For overnight exploration, also consider untagged ideas. Try a clear, reversible change on a branch or investigate a question. For `#discuss`, even with `#ready`, leave a question or recommendation without claiming or implementing. Summarise overnight results under `## For review` in the same inbox. Link the original item and any branch or PR. Never pick up the summary itself.
- Before any pickup edits, create a fresh branch from the agreed base. Protect manual edits. Use a separate checkout if the current one is busy. Claim the original item with `· In progress on <branch>` before starting. Stop if the claim fails. Replace that status with `· Blocked on <branch>` and the reason if stuck.
- Verify, update the handoff, and leave the change on its branch for owner review. Replace the status with `· In review on <branch>` and include the PR link if available. Keep the box unchecked through review. Never merge inbox work yourself. Check the release guide before pushing or opening a PR. Stop before triggering unapproved distribution. Publication, releases and changes to accounts, access or production require explicit direction.
- On explicit owner acceptance or a verified merge of the matching PR, move the original item and its indented notes to `## Completed` in the same inbox, creating the section if missing. In the same edit, tick the box (`- [x]`), remove the active status and retain the branch or PR link. A PR closed without merging leaves the item open.
- Use the latest note version (`ifMatch`) for every update. On conflict, re-read and confirm the same claim before retrying. Verify one completed entry and no active copy. Report any pending update if the note is unavailable or the match is ambiguous.

## GitHub feedback

When enabled, check existing feedback after handoff and watch the explicit PR in T3 with `until="merged"`. On a wake or a prompt to address feedback, read that PR and skip inbox pickup. T3 skips comment wakes from its own GitHub login, so an owner sharing that login can prompt the original thread directly. Handle only new, in-scope requests from the configured owner. Prefix replies with **Agent update** and ignore those replies and duplicates. Ask about ambiguity on GitHub. Verify the open PR, branch and clean isolated worktree before editing. Test changes and recheck the remote head before pushing to the same branch. Report the commit and checks on the PR. Pause if ownership is unclear. Never force-push or merge. Stop watching before a manual takeover.

## Handoff

For a spec handoff, record outcome, limits, acceptance checks and unresolved choices. Give the next agent enough checked-in context to continue in a different client or with a different provider. Update affected guidance when behaviour changes. Preserve rationale for major choices and superseded decisions. Keep private notes and credentials out of Git.
