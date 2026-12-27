# Set up a Mac

Use this list on a new Mac or when a T3 session loses a tool. The current baseline is a local Mac running T3 Code, with Codex as the first provider. The iPhone controls work on that Mac. No cloud worker or scheduled job is required.

For the [Markdown starter](adoption.md), Git and Python are enough. For my interactive setup, add T3 and Codex. Connect Obsidian for inbox work and Xcode for Apple projects. Skip checks for tools you’ve deliberately left out. `./workflow doctor` checks my whole setup, so it can return a non-zero status on a perfectly usable smaller one.

## Get a working checkout

1. Install Git, Python 3.9+ and, for Apple projects, full Xcode. Launch Xcode to finish installing components. Install T3 Code, Codex CLI and Obsidian. The checker looks for apps in `/Applications`.
2. Configure a Git author name and email appropriate for GitHub. Register this Mac's SSH public key on the intended account. Run `ssh -T git@github.com` and check the username in the greeting. GitHub may exit with status 1 even on a successful greeting.
3. Clone Workflow if you haven’t already. Use your own fork’s URL if you have one. Sign in to Codex.

```sh
mkdir -p ~/dev/active
cd ~/dev/active
git clone git@github.com:mbehan/Workflow.git
cd Workflow
codex login
codex login status
```

Open this checkout as a T3 project and select Codex. Ask it to read the project guide and report the current branch. Confirm the path and branch match your terminal. Repeat that check when switching machines or checkouts.

## Connect the tools

MCP is the interface the agent uses to call Xcode and Obsidian. On an existing installation, run `./workflow doctor` first. Only register missing servers. The commands below reproduce the local arrangement. Keep tokens, pairing links, certificates and personal configuration outside Git.

### Xcode

Open the app project. In Xcode's Intelligence settings allow external agents to use Xcode tools while Xcode is open. See [Apple's setup guide](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode).

```sh
codex mcp add xcode --env DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer -- xcrun mcpbridge
```

This works even when `xcode-select -p` points at Command Line Tools. For terminal builds use the same override on the individual command, for example `DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcodebuild -version`. Adjust the path for another Xcode installation.

### Obsidian

Open or restore the personal vault. Configure the [Local REST API plugin](https://github.com/coddingtonbear/obsidian-local-rest-api#readme) in that vault. Check the HTTPS MCP address in the plugin. Follow its certificate instructions for your client and verify the certificate belongs to this local installation. Store the API key locally and make it available as `OBSIDIAN_API_KEY` to the process launching Codex, including when launched through T3. A variable in a terminal may be absent from a GUI app.

```sh
codex mcp add obsidian --url https://127.0.0.1:27124/mcp/ --bearer-token-env-var OBSIDIAN_API_KEY
```

Use the plugin's actual URL if different. Keep the service local. Treat the key as vault access. The project filter in our guide is a working convention, not a permission boundary.

### Working in VS Code

Open the same checkout in VS Code. In the agent session you use there, ask for the current branch and a read of the project inbox using `vault_read`. Check both against T3. If the editor uses a separate agent configuration, connect the same Obsidian server there or leave inbox work to T3. The Markdown handoff works either way. The local checker doesn’t verify editor sessions.

### Obsidian inside Xcode

Xcode’s built-in Codex agent uses a separate configuration. See [Connect Xcode’s Codex agent to Obsidian](xcode-obsidian.md) for the plug-in recipe and a live verification prompt.

## Verify the whole path

Run `./workflow doctor` from this checkout. Exit code 0 means the expected tools and local configuration were detected. It doesn't contact GitHub, test the API key, start apps or change settings. Start a fresh T3 session after configuration changes.

| Check | Evidence |
| --- | --- |
| GitHub | `git ls-remote origin HEAD` returns the expected commit once the first push has landed. |
| T3 + Codex | The agent can report the checkout path, branch and next step from the handoff. |
| Obsidian | Ask the agent to read the project inbox and quote only the open items for this project. Check against Obsidian. |
| Xcode | Ask for the open workspaces and schemes. Confirm the exact project before asking for a build or preview. |
| T3 on iPhone | On the same network open the Mac's T3 environment. Ask for the same branch and handoff, then check the response on the Mac. |

If Obsidian fails, check the active vault, plugin, certificate and token availability in T3. If Xcode fails, check the open project, external access setting and developer directory. Continue unrelated work if a tool is offline. Report which check was unavailable.

## When away from home

I use [iCloud sync and the inbox trigger](inbox-automation.md#from-iphone-edit-to-mac-trigger) away from home. Direct phone access to T3 outside the home network is a separate, optional step. Evaluate Tailscale alongside the remote options supported by the installed T3 version. Before changing networking, check device access, how to revoke a lost phone, and whether the Mac needs to stay awake. Test the same read-only handoff over cellular, then test revocation and return to LAN access. Record the result before adopting a permanent setup.
