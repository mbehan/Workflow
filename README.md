# Workflow

A working notebook and toolkit for building personal software with agents. Start with one Mac, make the process easy to repeat, and keep the useful parts portable across projects and providers.

## How I use each tool

| Tool | When I reach for it |
| --- | --- |
| **T3** | I plan work, review the backlog with Codex and give agents tasks they can tackle independently. I use it to manage several projects on my Mac and check in from my iPhone. |
| **Xcode** | When I'm refining an iOS interaction, I work alongside Codex in the IDE. I can try a change in a preview, tweak the code myself and debug it on a device. |
| **Obsidian** | I capture rough ideas and track progress. Each project has an inbox, and General is for new projects or ideas that span several of them. |
| **Git and GitHub** | I keep specs, decisions and handoffs beside the code so the next agent can pick up the work. I review changes on their own branches before merging. |

When I switch from T3 to Xcode or back, I ask the outgoing agent to update the project's handoff with what changed, what it checked and what to try next. I open the same branch and ask the next agent to read the handoff and inspect the diff. That way, it can continue without the previous chat.

## Project principles

- Keep one GitHub repository per project. Choose visibility separately for each. Workflow starts private.
- Let an agent start clear, low-risk work on a separate branch. Keep the decision to bring it into the main line with the project owner.
- Learn from real apps and websites. Try changes in one project before making them defaults.
- Share reusable procedures here. Keep each project’s setup and results with that project or in local configuration.

The first milestone is a documented local setup and a complete trip from an inbox idea to a reviewable change. Later experiments include access away from the local network, a fresh Mac setup and other agent providers.

## Start here

1. Open **TODO** in Obsidian. Follow a project link, or choose **General** for ideas without a project. Write a line in the note. For example, `- [ ] Fix the typo in the Settings title #ready`.
2. Open that project's checkout in T3. Ask **“What could we tackle next?”** to discuss, **“Pick up one task from the inbox”** to start, or **“Write a spec and stop there”** to hand implementation to a later session.
3. Review the change on its branch. The item stays open until you accept it. `#ready` puts a candidate first in line. Clear untagged tasks also qualify. Mark conversation-only ideas `#discuss`. Add `#manual` to reserve a task for yourself, even if it also has `#ready`.

An inbox is a note. Agents discover it through the project's guide or an explicit prompt during a session. For an existing repo that hasn't adopted the guide, try this in T3, substituting the note's exact name.

> Read only Inboxes/My App.md in Obsidian. Compare open items with this project's priorities and current work. Suggest one low-risk task and one question. Don't edit anything yet.

For actual pickup before adoption, point the agent to [the working agreement](docs/workflow.md) in this checkout and ask it to follow the claim, branch and review steps.

## Capture a thought by voice

I can capture several ideas in one Siri recording. My iPhone Shortcut saves the transcript as a new Markdown note in Obsidian.

```mermaid
flowchart TD
    voice["I dictate a note to Siri"] --> shortcut["My Shortcut saves it in Obsidian"]
    shortcut -->|iCloud sync to my Mac| triage["T3 sorts each idea"]
    triage -->|Errand or reminder| personal["Personal tasks in Obsidian"]
    triage -->|Feature or bug| inbox["Project inbox"]
    triage -->|New or unclear idea| ideas["Ideas note"]
```

Only I act on personal tasks. Dictating a reminder adds a checkbox and leaves any timing in the text. It doesn’t set an alarm. Each entry links back to the transcript. T3 checks that every item was filed before marking the original `#triaged`. Project tasks stay unchecked and untagged until I decide what to pick up. [Set up transcript triage](docs/inbox-automation.md#triage-transcripts-from-iphone-shortcuts).

## From inbox to review

```mermaid
flowchart TD
    ask["I ask T3 to pick up a task"] --> claim["The agent claims one eligible item on a fresh branch"]
    ready["I add #ready in Obsidian"] -->|With automation enabled| claim
    claim --> work["The agent makes and checks the change"]
    work -->|Interactive pickup| review["I review the change"]
    work -->|Automated pickup| pr["The agent opens a PR"]
    pr --> review
    review -->|Refine an iOS interaction| xcode["I try it in Xcode and adjust it with Codex"]
    xcode --> review
    review -->|Approved| merge["I merge the branch"]
    merge --> done["The agent checks off the task and moves it to Completed"]
```

For hands-on iOS work, I [take over the branch](docs/workflow.md#review-or-take-over-an-agent-branch) before editing in Xcode. The inbox item stays open through review. On acceptance or a confirmed merge, the agent [checks it off and moves it to Completed](docs/workflow.md#complete-the-inbox-item). Without a PR watch, a merge outside the session is picked up when we revisit the task.

## Start work from Obsidian

Once I've enabled automation for a project, its inbox can start work in T3 in two ways. I configure the tasks per project in **T3 → Settings → Scheduled tasks**.

| Mode | What starts it | What the agent does |
| --- | --- | --- |
| **Triggered pickup** | I add `#ready` to an unchecked inbox item. | Claims one ready item, works on a fresh branch and opens a PR for me when it can verify the change. |
| **Scheduled exploration** | T3 starts a run at a time I choose, such as overnight. | Can try an untagged idea on its own branch or leave a question in the inbox's **For review** section. I can pick up the result interactively later. |

I can add `#ready` from my iPhone. With the same Obsidian vault open on both devices, iCloud syncs the edit to the Mac. A background job checks the Mac's inbox through Obsidian's local API and sends T3 a webhook once the edit settles. T3 reads the item from the vault. The Mac needs to be awake with Obsidian open.

With [PR feedback enabled](docs/inbox-automation.md#follow-up-on-github-feedback), I can ask a question or request a change directly on GitHub. T3 can wake the agent for feedback from another GitHub account. When I share the agent’s GitHub login, I ask the original T3 thread to read my comments and follow up on the same PR. I review and merge when ready. See [how to review or take over an agent branch](docs/workflow.md#review-or-take-over-an-agent-branch) and the [inbox automation runbook](docs/inbox-automation.md) for setup and pause instructions.

## Run locally

```sh
./workflow doctor
python3 -m unittest discover -s tests -v
```

See [Mac setup and live checks](docs/setup.md) for GitHub, T3, Codex, Obsidian, Xcode and phone access. See [current work](docs/now.md) for the latest verification and [decisions](docs/decisions.md) for the reasoning.

## Adopt in another project

Start with [the adoption guide](docs/adoption.md). This command previews missing Markdown files without changing anything.

```sh
./workflow seed "../My App" "My App"
```

Add `--skip-decisions` to preview and apply when a living spec already records decisions.

The [project starter](templates/project/AGENTS.md) travels with the code. The optional [spec starter](templates/spec.md) is for larger changes. Existing projects keep their own instructions, release process and design references.
