# Current work

**2026-12-22 · First local workflow accepted**

The local tools, working agreement and starters are on `main`. Future Proof has a separate pilot branch for adopting the project guide and handoff.

- **Mac baseline** T3 Code Beta 0.1.17, Codex CLI 0.177.4, Obsidian 1.15.1, Xcode 27.3 and Python 3.9.6. These are observations, not version requirements.
- **Verified** GitHub SSH and the private repository, Codex sign-in, Obsidian note creation and index links, Xcode workspace discovery from T3, and a successful Obsidian Vault Read inside Xcode after importing the [local bridge](xcode-obsidian.md). The global developer directory points to Command Line Tools. The Xcode bridge uses its own developer directory.
- **Scope** The starter ran in preview against existing iOS and web projects. Automated tests use disposable Git repositories. No product build, release, unattended job or network change was part of this setup.
- **Next** Try one Future Proof inbox pickup on a review branch. Confirm a fresh session can verify the change using the checked-in context. Note what was missing or unnecessary in the Workflow inbox.
- **Later** Try a spec handoff between sessions, verify the iPhone round trip, test access away from the LAN, then repeat setup on a clean Mac.

## Future Proof automation trial

A read-only T3 task runs at 09:00 on weekdays. A second task accepts a signal from a Mac background job when the iCloud-backed Obsidian inbox gains a settled `#ready` item. A manual run of the scheduled task and a synthetic webhook delivery both completed in T3. The installed job also initialized its baseline from the live inbox. The remaining check is a new `#ready` item saved from the iPhone. See [the pilot runbook](inbox-automation.md).

## Maintaining this repository

Use the checks in [the agent guide](../AGENTS.md). Compare template changes against one real project in preview. Inspect the complete diff for personal data before pushing a review branch. The owner reviews and integrates it. Adopters choose which updates to copy. If a change fails, revert the affected commit through review and check any projects that already adopted it. There is no packaged release or deployment yet.
