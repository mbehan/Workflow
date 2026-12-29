# Connect Xcode's agents to Obsidian

Tested with Xcode 27.3. This connects the Codex and Claude agents **inside Xcode** to the local vault. I’ve verified a vault read with Codex. For Claude, I’ve only confirmed that Xcode generated a Claude manifest when it imported the same plug-in, so run the [check below](#import-and-verify) before relying on it.

The regular Codex and Claude setups used by T3 can connect directly over HTTPS. Xcode has its own config for each agent. When I set up Codex, the plug-in importer dropped the bearer-token environment setting from our HTTPS entry. The imported server appeared in Settings but returned HTTP 401. A plug-in that launches a local stdio bridge worked. [Apple's agent setup guide](https://developer.apple.com/documentation/Xcode/extending-and-customizing-agents)

## Prepare the plug-in

Set up the [Obsidian HTTPS endpoint](setup.md#obsidian) first. Use a recent Node.js with npm for this optional integration. Run the following from the Workflow checkout to create a local plug-in and install the tested bridge version. Keep this folder in place after import because Xcode uses the absolute launcher path.

```sh
bridge_dir="$PWD/.local/obsidian-mcp-bridge"
mkdir -p "$bridge_dir/.codex-plugin"
npm install --prefix "$bridge_dir" --save-exact --ignore-scripts mcp-remote@0.19.0

python3 - "$bridge_dir" "$(command -v node)" <<'PY'
import json
from pathlib import Path
import shlex
import sys

folder = Path(sys.argv[1]).resolve()
node = shlex.quote(sys.argv[2])
manifest = {
    "name": "obsidian-authenticated",
    "version": "1.0.0",
    "description": "Connect to the local Obsidian vault.",
    "mcpServers": "./.mcp.json",
}
servers = {"mcpServers": {"obsidian-vault": {
    "type": "stdio",
    "command": str(folder / "launch"),
}}}
(folder / ".codex-plugin/plugin.json").write_text(json.dumps(manifest, indent=2) + "\n")
(folder / ".mcp.json").write_text(json.dumps(servers, indent=2) + "\n")

launcher = folder / "launch"
launcher.write_text(r"""#!/bin/sh
set -eu
if [ -z "${OBSIDIAN_API_KEY:-}" ]; then
    OBSIDIAN_API_KEY="$(/bin/launchctl getenv OBSIDIAN_API_KEY)"
fi
: "${OBSIDIAN_API_KEY:?Obsidian API key is missing}"
export OBSIDIAN_AUTH_HEADER="Bearer $OBSIDIAN_API_KEY"
cd "$(dirname "$0")"
export NODE_EXTRA_CA_CERTS="$PWD/obsidian-ca.pem"
exec """ + node + r""" ./node_modules/mcp-remote/dist/proxy.js \
    https://127.0.0.1:27124/mcp/ --transport http-only \
    --header 'Authorization:${OBSIDIAN_AUTH_HEADER}'
""")
launcher.chmod(0o700)
PY
```

Save the CA certificate from your Obsidian Local REST API settings as `.local/obsidian-mcp-bridge/obsidian-ca.pem`. If your installation uses a different HTTPS port, update the URL in `launch`. The bridge reads the existing `OBSIDIAN_API_KEY` from its environment or the macOS user launch environment. Make it available there through your local secret setup. Keep the key out of the launcher, plug-in files and Git. [Obsidian certificate instructions](https://github.com/coddingtonbear/obsidian-local-rest-api#readme) · [Bridge header configuration](https://github.com/punkpeye/mcp-remote#custom-headers)

## Import and verify

1. In **Xcode → Settings → Intelligence → Plug-ins → Add Plug-in → Add from file**, select the `.local/obsidian-mcp-bridge` folder. Import **obsidian-authenticated**. The recipe writes a Codex manifest and Xcode adds the Claude one to its imported copy. Leave Obsidian running with the correct vault open.
2. Quit Xcode. For Codex, if an earlier manual setup left a `[mcp_servers.obsidian-vault]` entry with `enabled = false` in `~/Library/Developer/Xcode/CodingAssistant/codex/config.toml`, back up the file locally and remove that stale stanza. It overrode the imported server on our Mac.
3. Reopen Xcode, start a fresh chat with each agent you use and ask it to use `obsidian-vault` → `vault_read` to read a known inbox. Ask it to report tool errors and stop if the tool is unavailable. Look for a successful **Vault Read** in the transcript. A correct answer can also come from a fallback filesystem read.

An old direct-HTTPS plug-in can still produce 401s alongside the bridge. If you imported one during troubleshooting, remove that earlier plug-in from Xcode Settings. If the bridge itself fails to start, check the launcher and Node paths, GUI key availability, and the certificate for the active vault.
