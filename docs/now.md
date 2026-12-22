# Current work

**2026-12-22 · Local setup ready for review**

The initial charter is on `main`. Review `workflow/local-setup` before integrating the local tools, working agreement and starters. Existing product repositories are untouched.

- **Mac baseline** T3 Code Beta 0.1.17, Codex CLI 0.177.4, Obsidian 1.15.1, Xcode 27.3 and Python 3.9.6. These are observations, not version requirements.
- **Verified** GitHub SSH and the private repository, Codex sign-in, Obsidian note creation and index links, Xcode workspace discovery from T3, and a successful Obsidian Vault Read inside Xcode after importing the [local bridge](xcode-obsidian.md). The global developer directory points to Command Line Tools. The Xcode bridge uses its own developer directory.
- **Scope** The starter ran in preview against existing iOS and web projects. Automated tests use disposable Git repositories. No product build, release, unattended job or network change was part of this setup.
- **Next** After review, try one real pickup in a project of your choice. Confirm a fresh session can find the note and verify one change without reading the original conversation. Note what was missing or unnecessary in the Workflow inbox.
- **Later** Try a spec handoff between sessions, verify the iPhone round trip, test access away from the LAN, then repeat setup on a clean Mac.

## Maintaining this repository

Use the checks in [the agent guide](../AGENTS.md). Compare template changes against one real project in preview. Inspect the complete diff for personal data before pushing a review branch. The owner reviews and integrates it. Adopters choose which updates to copy. If a change fails, revert the affected commit through review and check any projects that already adopted it. There is no packaged release or deployment yet.
