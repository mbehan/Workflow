# Adopt the workflow in one project

## Set the boundary

Choose one repository for the project and decide public or private before creating it in the intended GitHub account. If it already exists, confirm the origin and base branch. For a new repository, establish the initial mainline commit first. Keep separate products in separate checkouts even if they share an Obsidian overview.

In Obsidian, create a note under `Inboxes/` if missing. Use a short, unique name such as `My App` and link it from `TODO.md` with `[[Inboxes/My App]]`. Use the same name when running the starter. For a fresh vault, also create `Inboxes/General.md` and link it from the index. The general inbox can stay free-form.

A project note can start with just this Markdown.

```md
# My App inbox

## Ideas

- [ ] Check the empty list in dark mode #ready
- [ ] Explore a shorter first launch #discuss
- [ ] Gather examples for the redesign #manual

## Completed
```

## Bring in the useful pieces

Run from the Workflow checkout, changing the example path and name. The target must be a Git root. Confirm it is clean, on the intended base and idle before switching branches.

```sh
./workflow seed "../My App" "My App"
git -C "../My App" status --short --branch
git -C "../My App" switch -c task/project-guide
./workflow seed "../My App" "My App" --apply
git -C "../My App" status --short
```

By default the starter creates a decision log. If a living spec already records decisions and their rationale, pass `--skip-decisions` on both preview and apply, including later runs. A new agent guide will refer to the living spec. Add its project-specific link during review. Existing guides and logs stay untouched.

The starter creates missing Markdown files only. It never writes to the vault or changes Git history. It refuses to apply on a detached HEAD, main, master or the locally recorded origin default. Pass `--base develop` to protect another integration branch. It cannot detect who else is editing.

| Starter | Fill in from the actual project |
| --- | --- |
| [AGENTS.md](../templates/project/AGENTS.md) | Product priorities, ownership, architecture and links to current designs. |
| [Development](../templates/project/docs/development.md) | A known working setup, verification steps, release and recovery. |
| [Decisions](../templates/project/docs/decisions.md) | Significant choices and reasons, including what was superseded. |
| [Current work](../templates/project/docs/now.md) | A short snapshot for the next person or agent. |

If a file says `keep`, compare it with the starter. Fold only missing guidance into the existing structure. In particular, add the **Picking up work** section to an existing agent guide and substitute the real inbox name. Link existing specs and runbooks instead of maintaining two copies. Remove unused placeholders and redundant files before review. For a public project keep personal details out of the guide. Agents without the vault can work from explicit requests and the checked-in context.

## Prove the handoff

Ask a fresh T3 session to name the project's highest priority, the next action, how to verify it and which inbox it would read. Check the answer against the repo. Review the branch before adopting. Later changes to Workflow are opt-in. Repeat the preview and compare the affected templates whenever a project needs an update.
