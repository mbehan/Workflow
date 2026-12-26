# Current work

**2026-12-26 · Inbox pickup and voice capture**

The local tools, working agreement and starters are on `main`. Keep adoption status in the project using the workflow or in local notes.

- **Mac baseline** T3 Code Beta 0.1.17, Codex CLI 0.177.4, Obsidian 1.15.1, Xcode 27.3 and Python 3.9.6. These are observations, not version requirements.
- **Verified** GitHub SSH and the private repository, Codex sign-in, Obsidian note creation and index links, Xcode workspace discovery from T3, and a successful Obsidian Vault Read inside Xcode after importing the [local bridge](xcode-obsidian.md). The global developer directory points to Command Line Tools. The Xcode bridge uses its own developer directory.
- **Scope** The starter ran in preview against existing iOS and web projects. Automated tests use disposable Git repositories. No product build, release, unattended job or network change was part of this setup.
- **Next** Decide whether the starter should omit the decision log when a living spec records decisions. Then scope internal TestFlight builds for pull requests, starting with the trigger and review process.
- **Later** Test access away from the LAN and repeat setup on a clean Mac.

## Inbox automation

The [runbook](inbox-automation.md) covers voice capture, pickup, exploration and PR feedback. The local trigger skips `#manual` items even alongside `#ready`. The starter and prompts describe moving accepted work to Completed. Existing projects and saved prompts need separate updates.

Two end-to-end checks remain. Dictate a mixed capture and verify a personal reminder and a project task each land once. After a watched PR merges, verify the original task appears once under Completed with its box checked. Keep project-specific results in the private Workflow inbox.

## Maintaining this repository

Use the checks in [the agent guide](../AGENTS.md). Compare template changes against one real project in preview. Inspect the complete diff for personal data before pushing. Use `main` for routine interactive changes to Workflow. Before starting a large, risky or highly experimental change, ask the owner whether to use a feature branch. Independent inbox pickup keeps its branch and review steps. Adopters choose which updates to copy. If a change fails, revert the affected commit and check any projects that already adopted it. There is no packaged release or deployment yet.
