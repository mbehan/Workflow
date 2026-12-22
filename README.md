# Workflow

A working notebook and toolkit for building personal software with agents. Start with one Mac, make the process easy to repeat, and keep the useful parts portable across projects and providers.

## What matters

- Keep one GitHub repository per project. Choose visibility separately for each. Workflow starts private.
- Use T3 and Codex for everyday work. Move into Xcode for rapid iOS design iterations and hands-on edits.
- Capture rough ideas in Obsidian. Keep current behaviour, decisions, specs and handoffs beside the code.
- Let an agent start clear, low-risk work on a separate branch. Keep the decision to bring it into the main line with the project owner.
- Learn from real apps and websites. Try changes in one project before making them defaults.

The first milestone is a documented local setup and a complete trip from an inbox idea to a reviewable change. Later experiments include access away from the local network, a fresh Mac setup and other agent providers.

## Start here

1. Open **TODO** in Obsidian. Follow a project link, or choose **General** for ideas without a project. Write a line in the note. For example, `- [ ] Fix the typo in the Settings title #ready`.
2. Open that project's checkout in T3. Ask **“What could we tackle next?”** to discuss, **“Pick up one task from the inbox”** to start, or **“Write a spec and stop there”** to hand implementation to a later session.
3. Review the change on its branch. The item stays open until you accept it. `#ready` puts a candidate first in line. Clear untagged tasks also qualify. Mark conversation-only ideas `#discuss`.

An inbox is a note. Agents discover it through the project's guide or an explicit prompt during a session. For an existing repo that hasn't adopted the guide, try this in T3, substituting the note's exact name.

> Read only Inboxes/My App.md in Obsidian. Compare open items with this project's priorities and current work. Suggest one low-risk task and one question. Don't edit anything yet.

For actual pickup before adoption, point the agent to [the working agreement](docs/workflow.md) in this checkout and ask it to follow the claim, branch and review steps.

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

The [project starter](templates/project/AGENTS.md) travels with the code. The optional [spec starter](templates/spec.md) is for larger changes. Existing projects keep their own instructions, release process and design references.
