# Set up a Mac

Git and Python are enough for the [Markdown starter](adoption.md). Use whichever coding agent your editor, terminal or runner supports. I use T3 for unattended work. I use both Codex and Claude, and the commands below cover each. Set up the ones you use. For another client, configure the same tools in that client and run the live checks below.

## Get a working checkout

1. Install Git and Python 3.9+. Add T3 Code for the automation in this guide and Obsidian for inbox work. For Apple projects, install and launch Xcode to finish installing its components.
2. Configure a Git author name and email appropriate for GitHub. Register this Mac's SSH public key on the intended account. Run `ssh -T git@github.com` and check the username in the greeting. GitHub may exit with status 1 even on a successful greeting.
3. Clone Workflow if you haven’t already. Use your own fork’s URL if you have one.

```sh
mkdir -p ~/dev/active
cd ~/dev/active
git clone git@github.com:mbehan/Workflow.git
cd Workflow
```

Open this checkout in your agent client. If you use T3, add it as a project and select your preferred provider and model. Sign in through the client. For Codex CLI, run `codex login` and `codex login status`. For Claude Code, run `claude auth login` and `claude auth status`. Ask the agent to read the project guide and report the checkout path and branch. Compare its answer with your terminal.

## Connect the tools

MCP is the interface the agent uses to call Xcode and Obsidian. Register the servers your session needs. Codex and Claude keep separate configurations, so register each server in both if you use both. The Claude examples use `--scope user` to make the server available in every project. Keep tokens, pairing links, certificates and personal configuration outside Git.

### Xcode

Open the app project. In Xcode's Intelligence settings allow external agents to use Xcode tools while Xcode is open. Register a local stdio server that runs `xcrun mcpbridge` with `DEVELOPER_DIR` pointing to the Xcode developer directory. See [Apple's setup guide](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode).

```sh
# Codex
codex mcp add xcode --env DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer -- xcrun mcpbridge

# Claude
claude mcp add --scope user --env DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer -- xcode xcrun mcpbridge
```

This works even when `xcode-select -p` points at Command Line Tools. For terminal builds use the same override on the individual command, for example `DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcodebuild -version`. Adjust the path for another Xcode installation.

### Obsidian

Open or restore the personal vault. Configure the [Local REST API plugin](https://github.com/coddingtonbear/obsidian-local-rest-api#readme) in that vault. Check the HTTPS MCP address in the plugin. Follow its certificate instructions for your client and verify the certificate belongs to this local installation. Store the API key locally and make it available as `OBSIDIAN_API_KEY` to the process hosting the MCP client, including when launched through T3. Configure the client to send the key as a bearer token over HTTPS. A variable in a terminal may be absent from a GUI app.

```sh
# Codex
codex mcp add obsidian --url https://127.0.0.1:27124/mcp/ --bearer-token-env-var OBSIDIAN_API_KEY

# Claude
claude mcp add --scope user --transport http obsidian https://127.0.0.1:27124/mcp/ --header 'Authorization: Bearer ${OBSIDIAN_API_KEY}'
```

Keep the single quotes in the Claude command. They save a reference to the variable instead of the key itself.

Run `codex mcp list` and `claude mcp list` to review what’s registered. Claude also reports whether each server connects, but skips local servers in folders you haven’t trusted. Start a new session after adding a server.

Use the plugin's actual URL if different. Keep the service local. Treat the key as vault access. The project filter in our guide is a working convention, not a permission boundary.

### Working in VS Code

Open the same checkout in VS Code. In the agent session you use there, ask for the current branch and a read of the project inbox using `vault_read`. Check both against T3. If the editor uses a separate agent configuration, connect the same Obsidian server there or leave inbox work to T3. The Markdown handoff works either way. The local checker doesn’t verify editor sessions.

### Obsidian inside Xcode

Xcode’s built-in Codex and Claude agents use separate configurations from the command-line tools. See [Connect Xcode’s agents to Obsidian](xcode-obsidian.md) for the plug-in recipe and a live verification prompt.

## Verify the whole path

Run `./workflow doctor` to check Git and the commit identity. Add `--t3`, `--obsidian` or `--xcode` to check for those tools locally. For my full Mac setup, run `./workflow doctor --t3 --obsidian --xcode`. Exit code 0 means the selected local checks passed. Verify authentication, MCP and repository access in a fresh session with each client and provider you plan to use.

| Check | Evidence |
| --- | --- |
| GitHub | `git ls-remote origin HEAD` returns the expected commit once the first push has landed. |
| Agent session | The agent can report the checkout path, branch and next step from the handoff. |
| Obsidian | Ask the agent to read the project inbox and quote only the open items for this project. Check against Obsidian. |
| Xcode | Ask for the open workspaces and schemes. Confirm the exact project before asking for a build or preview. |
| T3 on iPhone | On the same network open the Mac's T3 environment. Ask for the same branch and handoff, then check the response on the Mac. |

For a provider switch or a mixed-provider handoff, ask the receiving agent to read the project guidance, handoff and branch diff. For unattended work, also check vault access, version-checked edits, the isolated checkout and PR access in the actual scheduled session. The Markdown handoff still works in sessions with fewer tools.

If Obsidian fails, check the active vault, plugin, certificate and token availability in T3. If Xcode fails, check the open project, external access setting and developer directory. Continue unrelated work if a tool is offline. Report which check was unavailable.

## When away from home

I use [iCloud sync and the inbox trigger](inbox-automation.md#from-iphone-edit-to-mac-trigger) away from home. Direct phone access to T3 outside the home network is a separate, optional step. Evaluate Tailscale alongside the remote options supported by the installed T3 version. Before changing networking, check device access, how to revoke a lost phone, and whether the Mac needs to stay awake. Test the same read-only handoff over cellular, then test revocation and return to LAN access. Record the result before adopting a permanent setup.
