#!/usr/bin/env python3
"""Signal T3 when a settled Obsidian inbox gains a ready item."""

import argparse
import fcntl
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import urllib.parse


def ready_items(note):
    items = set()
    eligible_section = True
    in_code = False
    for line in note.splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_code = not in_code
        if in_code:
            continue
        heading = re.match(r"^#{1,6}\s+(.+)", line)
        if heading:
            eligible_section = heading[1].strip().lower() not in {
                "in progress", "in review", "for review", "blocked", "completed"
            }
        item = re.match(r"^\s*[-*+]\s+\[ \]\s+(.+)", line)
        if not eligible_section or not item:
            continue
        body = item[1].strip()
        tags = set(re.findall(r"(?<![\w/])#([\w/-]+)", re.sub(r"`[^`]*`", "", body)))
        if "ready" in tags and "discuss" not in tags and not re.search(
            r"\b(?:in progress on|in review on|blocked on)\b|·\s*\*{0,2}blocked\b",
            body, re.IGNORECASE
        ):
            items.add(hashlib.sha256(body.encode()).hexdigest())
    return sorted(items)


def curl(url, *, headers=(), data=None):
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username:
        raise ValueError("Expected an HTTPS URL")
    config = ["url = " + json.dumps(url)]
    config.extend("header = " + json.dumps(header) for header in headers)
    args = ["/usr/bin/curl", "--disable", "--config", "-", "--proto", "=https",
            "--silent", "--max-time", "15", "--write-out", "\n%{http_code}"]
    if data is not None:
        args.extend(["--data-binary", data])
    # Pass URLs and headers on stdin so credentials stay out of process arguments.
    response = subprocess.run(
        args, input="\n".join(config) + "\n", text=True, capture_output=True,
        check=False,
    )
    if response.returncode:
        raise OSError(f"HTTPS request failed (curl {response.returncode})")
    body, _, status = response.stdout.rpartition("\n")
    if not re.fullmatch(r"2[0-9]{2}", status):
        raise OSError(f"HTTPS request returned HTTP {status[:3]}")
    return body


def read_inbox(path, port):
    key = subprocess.check_output(
        ["/bin/launchctl", "getenv", "OBSIDIAN_API_KEY"], text=True
    ).strip()
    if not key:
        raise ValueError("Missing OBSIDIAN_API_KEY in the macOS launch environment")
    url = f"https://127.0.0.1:{port}/vault/" + urllib.parse.quote(path)
    return curl(url, headers=("Authorization: Bearer " + key, "Accept: text/markdown"))


def signal_t3(url):
    curl(url, headers=("Content-Type: application/json",), data='{"event":"inbox-ready"}')


def check(read_note, state_file, notify):
    state_file.parent.mkdir(parents=True, exist_ok=True)
    with state_file.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        current = ready_items(read_note())
        if state_file.exists():
            state = json.loads(state_file.read_text())
        else:
            state = {"seen": current, "pending": current}
        if current == state["pending"]:
            if set(current) - set(state["seen"]):
                notify()
                print("Sent inbox-ready signal", flush=True)
            state["seen"] = current
        state["pending"] = current
        temporary = state_file.with_suffix(".tmp")
        temporary.write_text(json.dumps(state) + "\n")
        temporary.replace(state_file)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inbox", help="vault-relative inbox path")
    parser.add_argument("--obsidian-port", default=27124, type=int)
    parser.add_argument("state", type=Path)
    parser.add_argument("webhook_file", type=Path)
    args = parser.parse_args()
    try:
        check(lambda: read_inbox(args.inbox, args.obsidian_port), args.state,
              lambda: signal_t3(args.webhook_file.read_text().strip()))
    except BlockingIOError:
        return 0
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        # Report only explicit diagnostic messages and exception types.
        public_prefixes = ("HTTPS request ", "Missing OBSIDIAN_API_KEY")
        print(str(error) if str(error).startswith(public_prefixes)
              else f"Inbox trigger failed ({type(error).__name__})", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
