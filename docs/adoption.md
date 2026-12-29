# Set up Workflow

You need Git with a commit identity and Python 3.9 or later. [Download or clone Workflow](https://github.com/mbehan/Workflow) and open a terminal in its top-level folder. Keep the two projects side by side. All the commands below run from the Workflow folder.

## Start a new project

Pick an unused folder name. This creates a local Git repo with a first commit so you have something to compare the starter against. If you’re starting with an Xcode project that already has a Git repo, skip to the existing project instructions.

```sh
mkdir "../My App" &&
git -C "../My App" init -b main &&
git -C "../My App" commit --allow-empty -m "Start My App"
```

[Preview the starter](#bring-in-the-useful-pieces). You can decide where to host the project later.

## Use an existing project

Replace `../My App` with the path to the checkout and `My App` with the name you want for its inbox. Check the branch and any work in progress.

```sh
git -C "../My App" status --short --branch
```

Start from your usual integration branch. If someone’s working in this checkout, use a separate clean checkout or come back later. Keep your existing build, design and release instructions.

## Bring in the useful pieces

Check the preview first. If you’re happy with the list, create a review branch and apply it.

```sh
./workflow seed "../My App" "My App"
```

```sh
git -C "../My App" switch -c task/project-guide
./workflow seed "../My App" "My App" --apply
git -C "../My App" status --short
```

By default the starter creates a decision log. If a living spec already records decisions and their rationale, pass `--skip-decisions` on both preview and apply, including later runs. A new agent guide will refer to the living spec. Add its project-specific link during review. Existing guides and logs stay untouched.

The starter creates missing Markdown files only. It never writes to the vault or changes Git history. It refuses to apply on a detached HEAD, main, master or the locally recorded origin default. Pass `--base develop` to protect another integration branch. It cannot detect who else is editing.

| Starter | Fill in from the actual project |
| --- | --- |
| [AGENTS.md](../templates/project/AGENTS.md) | A living guide to product priorities, ownership and architectural principles, with links to detailed docs. |
| [Development](../templates/project/docs/development.md) | A known working setup, verification steps, release and recovery. |
| [Decisions](../templates/project/docs/decisions.md) | Significant choices and reasons, including what was superseded. |
| [Current work](../templates/project/docs/now.md) | A short snapshot for the next person or agent. |

If a file says `keep`, compare it with the starter. Fold only missing guidance into the existing structure. In particular, add the **Picking up work** section to an existing agent guide and substitute the real inbox name. Link existing specs and runbooks instead of maintaining two copies. Remove unused placeholders and redundant files before review. For a public project keep personal details out of the guide. Agents without the vault can work from explicit requests and the checked-in context.

Update the agent guide as part of any change to agreed priorities or architectural principles. If a topic outgrows the guide, move its details to a dedicated document such as `docs/architecture.md` and keep a short summary and link in `AGENTS.md`.

## Prove the handoff

For a first pass, fill in the current priority, a way to check it and what to try next. Add detail to the other sections when it helps the work in front of you. Open the **target project** in a fresh agent session and ask it this. Repeat in each client you’ll use, and check that each one reads the project guide. Codex reads `AGENTS.md`. Claude Code 2.1.277 or later reads it too, but by default only when there’s no `CLAUDE.md` in the project or a folder above it. If you have a `CLAUDE.md`, or use an older version, add a line containing `@AGENTS.md` to the project’s `CLAUDE.md` so both agents share one guide. [Claude Code project instructions](https://code.claude.com/docs/en/memory)

> Read the agent guide and handoff. What are we working on, how would you check it and which note would you read if I asked for ideas? Don’t open the note or change anything.

If the answer’s wrong, you’ve found a gap in the guide. Review the files, including untracked ones, then commit and merge the parts you want using your usual process. Future starter changes are opt-in. Repeat the preview and compare any files marked `keep` by hand.

## Try one task

You can give the agent a specific task now. To have it pick from a note, [connect Obsidian](setup.md#obsidian) and create `Inboxes/My App.md` in your vault. The name must match the one you gave the starter. I link mine from a `TODO.md` index alongside `Inboxes/General.md` for ideas that haven’t found a home.

A project note can start with just this Markdown.

```md
# My App inbox

## Ideas

- [ ] Check the empty list in dark mode
- [ ] Explore a shorter first launch #discuss
- [ ] Gather examples for the redesign #manual

## Completed
```

1. Replace the first line under Ideas with something small you can check. Leave it untagged while you’re setting up.
2. Ask **“What could we tackle next? Read the inbox and suggest one change. Don’t edit anything.”** Check that the agent found the right note and skipped your manual work.
3. Agree the base branch and ask **“Pick up that change on a fresh branch and leave it for review.”** Check the branch, the result and the unchecked item in the note. [Review the change](workflow.md#review-or-take-over-an-agent-branch) and tell the agent when you accept it.

If you use another notes app, replace the Obsidian instructions in the project guide. You can paste one idea into the session and tick it off yourself. Leave automatic pickup off until you have a way to read and claim the same item safely.

If you use Codex or Claude, you can [pilot the inbox skill](inbox-automation.md#pilot-the-inbox-skill) after this check. Copy it separately when you want to try it in a project.

## Repeat for each project

I’m using the same workflow across my side projects. Start with the handoff check and use the rest of this checklist for the integrations you choose to add. I keep the results private for each repo.

- [ ] Check the project’s priority, base branch, build command and handoff from a fresh session in each editor I use.
- [ ] Check the inbox name against the agent guide and voice routing index. Use one [transcript watcher](inbox-automation.md#triage-transcripts-from-iphone-shortcuts) per capture folder.
- [ ] Set up a [project webhook](inbox-automation.md#from-iphone-edit-to-mac-trigger). Check a fresh ready item wakes only that project. Confirm an untagged edit doesn’t wake it.
- [ ] Set up [overnight exploration](inbox-automation.md#overnight-exploration). Check an untagged idea can produce a branch or a question, a discussion stays unclaimed and manual work stays untouched.
- [ ] Verify a PR runs the expected checks. For a review build, record where to find it and confirm it matches the PR commit. Check who gets it before enabling unattended pushes.
- [ ] On a UI PR, check that the description shows the change in screenshots when available. If you distribute TestFlight builds, check that testers see build notes referencing the PR or describing the included changes.
- [ ] Verify acceptance or a confirmed merge moves the item to Completed once. Enable [PR feedback](inbox-automation.md#follow-up-on-github-feedback) for automatic follow-up.

When the workflow changes, compare existing guides, saved T3 prompts and installed runner copies. Updating this checkout alone leaves those copies unchanged.
