# Current work

**2026-12-22 · First local workflow accepted**

The local tools, working agreement and starters are on `main`. Keep adoption status in the project using the workflow or in local notes.

- **Mac baseline** T3 Code Beta 0.1.17, Codex CLI 0.177.4, Obsidian 1.15.1, Xcode 27.3 and Python 3.9.6. These are observations, not version requirements.
- **Verified** GitHub SSH and the private repository, Codex sign-in, Obsidian note creation and index links, Xcode workspace discovery from T3, and a successful Obsidian Vault Read inside Xcode after importing the [local bridge](xcode-obsidian.md). The global developer directory points to Command Line Tools. The Xcode bridge uses its own developer directory.
- **Scope** The starter ran in preview against existing iOS and web projects. Automated tests use disposable Git repositories. No product build, release, unattended job or network change was part of this setup.
- **Next** Try one inbox pickup in an adopting project on a review branch. Confirm a fresh session can verify the change using the checked-in context. Note what was missing or unnecessary in the Workflow inbox.
- **Later** Try a spec handoff between sessions, verify the iPhone round trip, test access away from the LAN, then repeat setup on a clean Mac.

## Inbox automation

The [pilot runbook](inbox-automation.md) covers scheduled triage and change-triggered triage. The scheduled task, webhook delivery and Mac inbox read have been exercised. Keep each project's rollout and verification status in the private Workflow inbox.

## Maintaining this repository

Use the checks in [the agent guide](../AGENTS.md). Compare template changes against one real project in preview. Inspect the complete diff for personal data before pushing. Use `main` for routine interactive changes to Workflow. Before starting a large, risky or highly experimental change, ask the owner whether to use a feature branch. Independent inbox pickup keeps its branch and review steps. Adopters choose which updates to copy. If a change fails, revert the affected commit and check any projects that already adopted it. There is no packaged release or deployment yet.
