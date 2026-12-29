# Decisions

## 2026-12-29 · Support Codex and Claude from one set of files

I use both agents, so either should be able to start, continue or review work. Keep `AGENTS.md` as the only project guide because both read it. Keep the inbox skill in `.agents/skills` and symlink it from `.claude/skills` so there’s one copy to maintain. Tool connections live in each client’s own configuration and need setting up and checking separately.

## 2026-12-27 · Use Workflow across my side projects

The inbox, handoff, ready-item pickup and overnight exploration are my defaults for every project. Configure them separately so each project keeps its own build, permissions and review process. Keep a single voice inbox for the vault. Readers can adopt the parts they want.

## 2026-12-27 · Share the experiment

I’m optimising for the time I get to spend on my side projects. Keep the quick back and forth enjoyable, let me start work from a note when I’m away and give me something I can review when I get back. A project should be able to use the starter without taking on my whole Mac setup. Keep distribution instructions with each project and make the iOS parts optional.

## 2026-12-26 · Let a living spec own project decisions

Keep the decision log by default, including in Workflow. Projects that already document choices and rationale in a living spec can use `--skip-decisions` to avoid maintaining two histories. The owner chooses this explicitly because the presence of a spec alone says little about what it records.

## 2026-12-24 · Use main for routine Workflow changes

Routine interactive iteration in this repository goes directly on `main`. Ask the owner whether to create a feature branch before starting a large, risky or highly experimental change. Independent inbox tasks and work in adopting projects still follow their branch and review process.

## 2026-12-22 · Adopt a separate branch for every pickup

An agent can act on a clear, low-risk task without a planning round. The owner still needs a review point before the main line changes. Use a fresh branch per task and leave merging to the owner. Prioritise a manual `#ready` mark, while allowing sufficiently clear unmarked items. Revisit the claiming mechanism if concurrent sessions collide.

## 2026-12-22 · Keep project history in Git and ideas in Obsidian

One note per project helps a session focus and avoids having to tag every thought. A general inbox gives new ideas somewhere to land. Keep specs, development and release instructions, priorities, decisions and active work in Markdown beside the relevant code so another session can resume without access to the vault. A branch reference in Obsidian connects the two without copying private notes into Git.

## 2026-12-22 · Start locally and check on demand

T3 and Codex already reach the local tools. Keep the Mac as the execution environment and use Xcode directly for rapid UI work. Check inboxes during project sessions. A scheduled worker would need a separate policy for claims, unattended permissions and notifications. Revisit only if work is regularly missed. Keep provider-specific setup out of product specs so another agent can take over.

## 2026-12-22 · Copy starters selectively

Existing repos have useful design references and project-specific runbooks. Overwriting them would lose context. Preview changes and create missing files only. The cost is a manual comparison when shared guidance changes. Consider an update tool if that becomes frequent.
