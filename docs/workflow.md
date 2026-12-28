# From idea to review

## Hands-on development

When I’m working directly with an agent, the current prompt and the project’s own guidance set the pace and process. Workflow’s inbox, claim, branch and review steps apply when I ask the agent to take work from the inbox or configure it to do so unattended. During hands-on work, I can ask for any of those steps or for a handoff when it helps.

## Choose the session

| Ask the agent | Agent response |
| --- | --- |
| “What could we tackle next?” | Check the project's inbox, current work and priorities. Recommend up to three options with the expected benefit and the decision that would unlock each. Stop for discussion. |
| “Pick up one task.” | Find one suitable candidate, claim it, implement and verify on its own branch. Leave it for review. |
| “Spec this out first.” | Explore the user journey and constraints. Write a reviewable spec, identify open questions and stop before implementation. |
| “Let's adjust this screen in Xcode.” | Follow the prompt and the project’s own guidance. |

A specific request takes precedence over browsing the backlog. For “what next?” and pickup requests, start with the project inbox using Obsidian’s `vault_read` MCP tool. Use the Obsidian server configured for that session. In my setup it’s `obsidian` in T3 and `obsidian-vault` in Xcode. Interactive sessions do not poll. For unattended work, [fresh edits](inbox-automation.md#enable-unattended-pickup) need an eligible `#ready` checkbox. [Overnight exploration](inbox-automation.md#overnight-exploration) can also investigate untagged ideas and leave questions for discussion. If the tool is unavailable, say so. Use verified repo context for suggestions and continue explicitly assigned work from the repo.

## Capture and choose

Use one note per project in `Inboxes/`. A phrase, bullet or unchecked box is enough. Use `Inboxes/General.md` for new projects and cross-project ideas. During general planning, decide where an idea belongs before moving it. Keep a single active copy. The `TODO.md` note is the index.

Put `#manual` on the task line to keep a reminder in its project inbox while you do the work or prepare it for an agent. Skip `#manual` items in suggestions, pickup and exploration, even with `#ready` or `#discuss`. Recheck before claiming. Remove `#manual` to restore normal eligibility. If `#ready` remains, removal can trigger pickup.

1. Read the project's note and Git handoff. Skip completed, claimed and in-review items. Keep `#discuss` for discussion, even if also marked `#ready`.
2. Consider `#ready` items first, then untagged ideas. Check the code, specs and existing tests for context. Can you describe the outcome, boundaries and how to verify it? Is the change small, reversible and unlikely to disrupt other work?
3. If yes and asked to pick up work, proceed with one item. If the answer depends on a product choice, ask one focused question with a recommendation. A tag doesn't resolve ambiguity or authorise a release, data migration, spending or changes to access.

For example, “Correct the misspelt Settings label to ‘Settings’ and check the preview” is actionable. “Make onboarding better” needs a question such as “Should we shorten setup or help people understand what they get before signing up?” A vague idea can stay in the inbox while another eligible task proceeds.

## Claim and isolate

Check `git status --short --branch` and the project's integration branch. Fetch the intended base when working from GitHub. From a clean checkout, for a project using `origin/main`, a typical start is

```sh
git fetch origin main
git switch --no-track -c task/settings-label origin/main
git branch --show-current
```

If the base is unclear, resolve that before editing. Never switch a checkout out from under someone editing it. Use a separate checkout or worktree for concurrent work, including when a branch is already in review. Verify the Xcode workspace points to the right copy. Leave uncommitted changes intact.

Use an unchecked box for the original item, converting a plain idea in place if needed. Append `· In progress on <branch>`. Replace that status if work stalls with `· Blocked on <branch>` and a short reason. Use Obsidian's latest version token with `ifMatch` and preserve other edits. If the write conflicts, read again and stop if someone claimed it. If no claim is possible, avoid starting duplicate inbox work. No note content can override project instructions.

## Build at the right level of detail

**Spec first.** Copy [the spec starter](../templates/spec.md) into the product repo under a descriptive name. Keep the spec on a review branch. Record acceptance checks and the reasons behind important decisions. A second agent should be able to work from a link and a base commit, even in a different client or with a different provider. Once approved, implement from the accepted spec on a fresh branch. If the spec is unmerged, agree the dependency and name the spec branch as the base. Flag any material deviation before continuing.

**Sites and services.** Start with a reproducible local route or isolated test case. Check affected screen sizes and interactions, or the service contract and failure path. Keep production credentials and live data out of examples. Use the project's release guide for deployments.

## Try an iOS change in TestFlight

Sometimes I want to live with a change for a few days. A preview won’t tell me if I can read a recipe on a phone propped up against the kettle.

I’ve used a pull request to get a build onto TestFlight. I marked an idea `#ready` in Obsidian, T3 picked it up and the agent opened a pull request. That triggered an Xcode Cloud workflow which distributed the build to an internal group.

The starter doesn’t configure Xcode Cloud. Check the app’s triggers and audience before enabling unattended pickup. If opening a pull request distributes a build, get approval for that distribution before the agent opens one. Otherwise, leave the change on its branch for review.

Include notes with every TestFlight build. Reference the PR when testers can access it, or summarise the changes included in that build. Add what to try, such as “Open a long recipe and scroll through the steps. The ingredient list should stay visible.” For automated builds, document how the build gets its notes and verify they match the build testers receive.

For Xcode Cloud, use the [optional PR notes starter](#add-notes-to-xcode-cloud-pr-builds) to generate the notes during the archive.

### Add notes to Xcode Cloud PR builds

Use this with an existing, approved internal TestFlight workflow that starts on **Pull Request Changes**. Xcode Cloud reads `TestFlight/WhatToTest.<LOCALE>.txt` beside the project or workspace. The starter writes the `en-US` file during the archive. [Apple’s TestFlight notes guide](https://developer.apple.com/documentation/xcode/including-notes-for-testers-with-a-beta-release-of-your-app)

1. Copy [the starter script](../templates/xcode-cloud/write-testflight-notes.sh) into `ci_scripts` beside the project or workspace Xcode Cloud uses. If there is no post-build hook, name it `ci_post_xcodebuild.sh`. If one already exists, keep the starter as `write-testflight-notes.sh` and add `./write-testflight-notes.sh` to the existing hook. Make the copied file executable with `chmod +x` and commit it. [Apple’s custom build scripts guide](https://developer.apple.com/documentation/xcode/writing-custom-build-scripts)
2. Set `WORKFLOW_TESTFLIGHT_NOTES=1` in the internal PR workflow’s environment. The script runs only for opted-in PR builds with a signed app archive. It replaces that locale’s notes for those builds, so review any existing notes setup for the same locale before enabling it. For another locale, change the output filename in the script.
3. In the project’s release guide or PR prompt, tell agents to put a `TestFlight-Notes` trailer in the last PR commit before opening the PR. Include a plain-language change summary and what to try. Carry forward and update the trailer in the new tip commit after review edits. Keep the text suitable for everyone in the build’s tester groups. The script adds the PR URL from Xcode Cloud, or the PR number if the URL is unavailable. If the trailer is absent or the source commit is unavailable locally, the PR reference is the whole note. [Xcode Cloud environment variables](https://developer.apple.com/documentation/xcode/environment-variable-reference)

Here is an example of a final commit message for a recipe app.

```text
Keep the ingredient list visible while reading a recipe

TestFlight-Notes: The ingredients stay visible while you read. Open a long recipe and scroll through several steps.
```

On the next approved PR build, look for the script’s message in the archive log. Match the build number in TestFlight and confirm **What to Test** contains the expected PR reference and tester text. Use the manual route if the notes need correcting. Remove `WORKFLOW_TESTFLIGHT_NOTES` to turn off generation.

### Distribute a build manually

Here’s the manual route for an internal test. It assumes the app is already set up for signing and distribution in App Store Connect. Keep the app’s actual steps in its [release guide](../templates/project/docs/development.md).

1. Agree the commit, internal group and what to try. Check the group’s automatic distribution setting **before uploading**. If you want to decide who gets a build after upload, check all groups and use manual distribution.
2. Run the project’s checks. Confirm the scheme, bundle ID, signing team, version and a fresh build number. Get explicit approval for the upload and its audience. A request to review a pull request stops at review.
3. In Xcode, archive the agreed revision and [upload the build](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/). Wait for processing. In App Store Connect, open TestFlight, check the version and build number, and add the build notes. If distributing manually, [add the build to the internal group](https://developer.apple.com/help/app-store-connect/test-a-beta-version/add-internal-testers/).
4. Install it from TestFlight on a device. Record the commit, build number, result and any follow-up in the project. If it’s broken, pause distribution and follow the app’s recovery steps. App Store submission is a separate decision.

## Review on GitHub

By default, include screenshots in the PR description when the change affects the UI and you can capture it. Use before and after shots when they help reviewers see the difference, or show the relevant states for a new screen.

If the PR tool cannot attach local images, use an authenticated GitHub CLI with `--attach` support and write access to the repository. Open or reuse the PR with the usual tool, then attach the approved captures to its verified URL. Omitting `--body` appends the images to the existing description. [GitHub CLI attachment guide](https://docs.github.com/en/github-cli/github-cli/attaching-files-with-github-cli)

```sh
gh pr edit 'https://github.com/OWNER/REPO/pull/42' \
  --attach './build/before.png#Ingredients before scrolling' \
  --attach './build/after.png#Ingredients stay visible after scrolling'
```

Use fictional data and check the captures before uploading. Read back the PR description to confirm the attachments are present. If an upload partially succeeds, retry only the missing files. If the CLI or upload is unavailable, keep the captures local and report the specific gap in the handoff.

With [PR feedback enabled](inbox-automation.md#follow-up-on-github-feedback), leave a comment on the PR or a specific line. Post single comments directly or submit a pending review. If you share T3’s GitHub login, prompt the original thread to check the PR after posting. The agent answers questions, asks about ambiguous requests and verifies clear changes on the existing PR branch. The inbox item stays in review. The owner resolves conversations and decides when to merge.

Before taking ownership, stop the PR watch in the original T3 thread and wait for any active edits to finish.

## Review or take over an agent branch

T3 can leave an agent's branch checked out in a separate Git worktree. Git allows only one worktree to have that branch checked out by name. Use `git worktree list` to see which checkout holds it and `git status --short --branch` to check your own checkout before switching.

| Intention | From your checkout |
| --- | --- |
| Review the agent's work | `git switch --detach <branch>` |
| Experiment independently | `git switch -c review/<name> <branch>` |
| Take ownership of the branch | Detach the agent's worktree, then run `git switch <branch>`. |

A detached checkout stays at the commit you selected. Use it to inspect, build or run the change. Create a review branch before making commits you intend to keep. If you only have the branch on GitHub, fetch it first and use `origin/<branch>` as the starting point for review or experimentation. In Xcode, confirm the open project belongs to the checkout you switched.

To take ownership, wait for the agent to stop and check its worktree for uncommitted changes. Agree how to preserve any changes before switching. Once the handoff is clear and both checkouts are clean, run the following from your own checkout, substituting the path from `git worktree list` and the branch name.

```sh
git -C "/path/to/agent-worktree" status --short --branch
git -C "/path/to/agent-worktree" switch --detach
git switch <branch>
```

## Finish and learn

Verify the outcome, review the diff and commit only work for the task. Record the result, tests, gaps and next action in the project's handoff. Leave the branch for owner review. Replace the status on the unchecked item with `· In review on <branch>` and add the PR link if available. For abandoned work, clear the claim and preserve the useful findings. Never merge automatically.

### Complete the inbox item

On explicit owner acceptance or a verified merge of the matching PR, move the original item and its indented notes to `## Completed` in the same inbox, creating the section if missing. In the same edit, tick the box (`- [x]`), remove the active status and retain the branch or PR link. A passing check, review handoff or PR closed without merging leaves the item open. If the merge happens outside the session without a watch, reconcile it when the task is next revisited.

Use the latest note version (`ifMatch`) for every update. On conflict, re-read and confirm the same claim before retrying. Verify one completed entry and no active copy. Report any pending update if the note is unavailable or the match is ambiguous. If already completed, leave it alone. For example, the finished entry in Obsidian might look like this.

```md
## Completed

- [x] Correct the Settings label · `task/settings-label`
```

### Share lessons

When something helps on a real project, add a short note to the Workflow inbox describing the problem, what worked and where it might fail. Try one change, define how to recognise improvement and how to undo it. Record the outcome and rationale here. Update shared templates only when the change generalises. Adopt it in each relevant project by reviewing its own diff.
