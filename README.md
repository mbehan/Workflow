# Workflow

This project is where I experiment with how I use coding agents on my personal development projects.

The work I enjoy most in these projects is hands-on interactive and iterative development but I also want to support asynchronous workflows that allow me to take advantage of idle computation / available tokens, and to let me get things done while I'm away from my Mac.

The key use cases for this project are that for any dev project I may be working on
* I can have a thought while out for a walk and have a PR and a build ready to review by the time I get back
* I can leave a tricky task or a half-baked idea for the computer to crunch on overnight while I sleep
* Any ideas I have that aren't fleshed out enough to start work on are recorded and available to agents for us to discuss and elaborate on

## Tools

| Tool | What I use it for |
| --- | --- |
| [T3 Code](https://github.com/pingdotgg/t3code) | Work with agents on my Mac and iPhone, and run unattended tasks on my Mac. |
| [Codex](https://openai.com/codex/) | Plan, implement and review changes with a coding agent. |
| [GitHub](https://docs.github.com/en/pull-requests) | Open pull requests and review code. |
| [Xcode](https://developer.apple.com/xcode/) | Build, run and debug iOS apps. |
| [VS Code](https://code.visualstudio.com/) | Edit and run my other projects. |
| [Xcode Cloud](https://developer.apple.com/xcode-cloud/) | Build and test iOS changes automatically. |
| [TestFlight](https://developer.apple.com/testflight/) | Get iOS review builds onto my phone when I'm not at my Mac. |
| [Obsidian](https://obsidian.md/) | Keep project inboxes and notes. |
| [Shortcuts](https://support.apple.com/guide/shortcuts/welcome/ios) | Dictate a note with Siri and save it to Obsidian. |

Each should be easy enough to swap out with an alternative. Different tool choices may make the setup easier if that's your preference, by making use of existing integrations.

## Per-project inboxes

I already work on my ideas mostly as plain text notes in Obsidian and I’m not interested in creating separate issue or story artifacts so the workflow interacts with my notes directly. I keep one "inbox" note per project.

Here’s what an inbox for a recipe app might look like.

```md
- [ ] Keep the ingredients in view while I scroll through the steps
- [ ] Could I use this with flour all over my hands? #discuss
- [ ] Fix “teaspon” in the unit picker and check the label #ready
- [ ] Photograph the brown bread #manual
```

Larger ideas may link to a separate spec note and design mockups.

## While I’m asleep

I schedule [T3 Code](https://github.com/pingdotgg/t3code) to look through the notes overnight. For overnight runs we're more permissive in allowing it to pick up items that aren't marked as ready. This has been useful for ideas that I haven't fleshed out because by the time I get to it there's already a [straw man](https://en.wikipedia.org/wiki/Straw_man_proposal) implementation I can pick apart as a starting point, or the agent will have figured out something about it that makes it unworkable, or if I'm lucky it will be entirely complete exactly how I want it before I've had to spend any time on it.

```mermaid
flowchart TD
    night(["Overnight, T3 reads my inbox"]) --> idea["Pick one idea to explore"]
    idea --> check{"Clear and safe to try?"}
    check -->|Yes| work["Try it on a branch and run checks"]
    check -->|Needs my input| ask["Look into it and suggest a way forward"]
    work --> note["Leave a link or question in For review"]
    ask --> note
    note --> morning(["I decide what to try"])
    classDef mine fill:#dbeafe,stroke:#2563eb,color:#172554
    class morning mine
```

## When I'm not at my Mac

Edits I make in Obsidian sync to my Mac over iCloud and a [local script nudges T3](docs/inbox-automation.md#from-iphone-edit-to-mac-trigger). The Mac needs to be awake with Obsidian open.

T3 can pick up an eligible item and open a PR once the checks pass. The project’s own build setup takes it from there. For example, for iOS projects [Xcode Cloud will send me a TestFlight build](docs/workflow.md#try-an-ios-change-in-testflight).

I can indicate status to the agent using tags.

| Tag        | When the note syncs | Overnight                                           |
| ---------- | ------------------- | --------------------------------------------------- |
| `#ready`   | Can start work      | Can start work if it’s still free                   |
| No tag     | Ignore              | May try an experiment or ask a question             |
| `#discuss` | Ignore              | Look into it and leave a question or recommendation |
| `#manual`  | Ignore              | Ignore                                              |

I can [take over the branch](docs/workflow.md#review-or-take-over-an-agent-branch) once the agent stops editing. The checkbox stays open through review. Once I accept the work or the agent confirms the merge, the agent [moves the item to Completed](docs/workflow.md#complete-the-inbox-item). Without a PR watch, we catch up next time we look at the task.

Currently I only access my Mac from T3 over my home network, so using iCloud sync for Obsidian gives me a way to start work while I'm away from home. If I'm on my phone at home I can work directly with the T3 app without having to go via an inbox.

## Initiate work via Siri

I use a shortcut on iOS that I can trigger via Siri. It transcribes my words and creates a new note in a specific "transcribed thoughts" directory where it will be picked up and sorted into the appropriate project and tagged.

```mermaid
flowchart TD
    voice(["Dictate a note to Siri"]) --> shortcut["Shortcut saves it in Obsidian"]
    shortcut -->|iCloud sync to my Mac| triage["T3 sorts each idea"]
    triage -->|Errand or reminder| personal["Personal tasks in Obsidian"]
    triage -->|Feature or bug| inbox["Project inbox"]
    triage -->|New or unclear idea| ideas["Ideas note"]
    classDef mine fill:#dbeafe,stroke:#2563eb,color:#172554
    class voice mine
```

Each entry links back to the transcript. T3 checks that every item was filed before marking the original `#triaged`. [Set up transcript triage](docs/inbox-automation.md#triage-transcripts-from-iphone-shortcuts).

## When I’m at the Mac

Depending on what I'm working on I may work directly in my IDE (Xcode for iOS projects, VSCode otherwise) or I may stay in T3. All my project inboxes and notes are available via MCP so I can ask what to work on next when I'm not sure where to start, and it will look at all items besides those tagged `#manual`.

When I switch tools, I ask the agent to leave a [short handoff](templates/project/docs/now.md) beside the code. The next session can read it and the diff.

## Set it up on a project

Start small. Keep the product and development context you’d normally put in a wiki, epic or user story beside the code, where you and your agents can read and update it as the project changes. For a small side project, a few lines about what you’re building, how to run it and what to try next are enough to start. Add specs, release instructions and automation as they become useful.

This project contains documentation / runbooks and helper scripts to implement the workflow. You’ll need Git and Python 3.9 or later for the starter. From this checkout, preview what it would add to a neighbouring Git repo.

```sh
./workflow seed "../My App" "My App"
```

You’ll see which Markdown files it would create and which it would leave alone. You can also [copy the bits you like](templates/project) by hand.

- **[Start a project](docs/adoption.md#start-a-new-project)** or **[add the workflow to an existing one](docs/adoption.md#use-an-existing-project)**. Try a handoff before connecting anything.
- **[Set up my Mac tools](docs/setup.md)** and [try the first inbox task](docs/adoption.md#try-one-task). Use another notes app if you like. My inbox integration assumes Obsidian.
- **[Work through a change](docs/workflow.md)**, from a quick edit to a written spec or an [internal TestFlight build](docs/workflow.md#try-an-ios-change-in-testflight).
- **[Start with a read-only check](docs/inbox-automation.md)** before enabling [phone pickup](docs/inbox-automation.md#from-iphone-edit-to-mac-trigger), [scheduled exploration](docs/inbox-automation.md#overnight-exploration) or [GitHub feedback](docs/inbox-automation.md#follow-up-on-github-feedback).

## How far have I got?

[Documentation index](docs/README.md) · [Rollout and outstanding checks](docs/now.md) · [Decisions along the way](docs/decisions.md) · [Checks for this repo](AGENTS.md)
