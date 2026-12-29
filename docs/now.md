# Current work

**2026-12-29 · Getting ready to share Workflow**

I’m rolling Workflow out across all my side projects before publishing. Use the [per-project checklist](adoption.md#repeat-for-each-project) and keep the results private. The history review is complete. Keep the existing commits intact. Before publishing, review the current files and choose a licence for reuse.

## Current setup

- **Mac baseline** T3 Code Beta 0.1.17, Codex CLI 0.177.4, Claude Code 2.1.358, Obsidian 1.15.1, Xcode 27.3 and Python 3.9.6. These are observations, not version requirements.
- **Verified** GitHub access over SSH, Codex sign-in, Obsidian note creation and index links, Xcode workspace discovery from T3, and a successful Obsidian Vault Read inside Xcode after importing the [local bridge](xcode-obsidian.md). The global developer directory points to Command Line Tools. The Xcode bridge uses its own developer directory.
- **Codex and Claude** Both use `AGENTS.md` and the same inbox skill. A read-only Claude Code session on the Mac loaded the guide and skill, read the inbox with `vault_read` and listed Xcode’s open workspaces. Still to check with Claude are a T3 scheduled pickup, a version-checked inbox edit, a pull request, the agent inside Xcode and a handoff between the two agents.
- **Scope** The starter ran in preview against existing iOS and web projects. Automated tests use disposable Git repositories.
- **TestFlight** [Internal distribution from a pull request](workflow.md#try-an-ios-change-in-testflight) works with a configured build workflow. An Obsidian `#ready` item triggered pickup in T3. The agent opened a pull request and Xcode Cloud delivered the build to an internal TestFlight group.
- **Later** Test access away from the LAN and repeat setup on a clean Mac.

## Inbox automation

The [runbook](inbox-automation.md) covers voice capture, pickup, exploration and PR feedback. The local trigger skips `#manual` items even alongside `#ready`. The starter and prompts describe moving accepted work to Completed. Existing projects and saved prompts need separate updates.

The starter, trigger script and default diagnostics run independently of the model provider. The end-to-end automation checks above were done with Codex. Before switching a saved task to Claude or another provider, verify its session’s tool access and a handoff from the existing setup.

Two end-to-end checks to confirm during rollout. Dictate a mixed capture and verify a personal reminder and a project task each land once. After a watched PR merges, verify the original task appears once under Completed with its box checked. Keep project-specific results in the private Workflow inbox.

## Maintaining this repository

Use the checks in [the agent guide](../AGENTS.md). Compare template changes against one real project in preview. Inspect the complete diff for personal data before pushing. Use `main` for routine interactive changes to Workflow. Before starting a large, risky or highly experimental change, ask the owner whether to use a feature branch. Independent inbox pickup keeps its branch and review steps. Adopters choose which updates to copy. If a change fails, revert the affected commit and check any projects that already adopted it. There is no packaged release or deployment yet.
