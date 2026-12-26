#!/usr/bin/env python3
"""Signal T3 when ready inbox items or transcripts settle in Obsidian."""

import argparse
import fcntl
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time
import urllib.parse


def ready_items(note):
    items = set()
    excluded_level = None
    in_code = False
    for line in note.splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_code = not in_code
        if in_code:
            continue
        heading = re.match(r"^(#{1,6})\s+(.+)", line)
        if heading:
            level = len(heading[1])
            if excluded_level is not None and level > excluded_level:
                continue
            excluded_level = None
            if heading[2].strip().lower() in {
                "in progress", "in review", "for review", "blocked", "completed"
            }:
                excluded_level = level
        item = re.match(r"^\s*[-*+]\s+\[ \]\s+(.+)", line)
        if excluded_level is not None or not item:
            continue
        body = item[1].strip()
        tags = set(re.findall(r"(?<![\w/])#([\w/-]+)", re.sub(r"`[^`]*`", "", body)))
        if "ready" in tags and tags.isdisjoint({"discuss", "manual"}) and not re.search(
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


def obsidian_reader(port):
    key = subprocess.check_output(
        ["/bin/launchctl", "getenv", "OBSIDIAN_API_KEY"], text=True
    ).strip()
    if not key:
        raise ValueError("Missing OBSIDIAN_API_KEY in the macOS launch environment")
    def read(path, media_type):
        url = f"https://127.0.0.1:{port}/vault/" + urllib.parse.quote(path)
        return curl(url, headers=("Authorization: Bearer " + key, "Accept: " + media_type))
    return read


def signal_t3(url, event="inbox-ready"):
    curl(url, headers=("Content-Type: application/json",),
         data=json.dumps({"event": event}, separators=(",", ":")))


def untriaged_transcripts(read, folder):
    prefix = folder.rstrip("/") + "/"
    files = json.loads(read(prefix, "application/json"))["files"]
    pending = {}
    for name in sorted(files):
        if "/" in name or not name.lower().endswith(".md"):
            continue
        path = prefix + name
        note = json.loads(read(path, "application/vnd.olrapi.note+json"))
        tagged = any(tag.lstrip("#").lower() == "triaged" for tag in note["tags"])
        tags = note["frontmatter"].get("tags") or []
        if isinstance(tags, str):
            tags = re.split(r"[,\s]+", tags)
        if not tagged and not any(str(tag).lstrip("#").lower() == "triaged" for tag in tags):
            if note["content"].strip():
                pending[path] = note["version"]
    return pending


def save_state(state_file, state):
    temporary = state_file.with_suffix(".tmp")
    temporary.write_text(json.dumps(state) + "\n")
    temporary.replace(state_file)


def check_transcripts(read_pending, state_file, notify, now):
    state_file.parent.mkdir(parents=True, exist_ok=True)
    with state_file.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        state = json.loads(state_file.read_text()) if state_file.exists() else {}
        current = read_pending()
        previous = state.get("pending", {})
        settled = {path: version for path, version in current.items()
                   if previous.get(path) == version}
        sent = {path: record for path, record in state.get("sent", {}).items()
                if current.get(path) == record["version"]}
        if any(path not in sent or now - sent[path]["at"] >= 600 for path in settled):
            notify()
            print("Sent transcript triage signal", flush=True)
            sent.update({path: {"version": version, "at": now}
                         for path, version in settled.items()})
        save_state(state_file, {"pending": current, "sent": sent})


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
        save_state(state_file, state)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inbox", help="vault-relative inbox path or transcript folder")
    parser.add_argument("--transcripts", action="store_true", help="check a folder for untriaged Markdown")
    parser.add_argument("--obsidian-port", default=27124, type=int)
    parser.add_argument("state", type=Path)
    parser.add_argument("webhook_file", type=Path)
    args = parser.parse_args()
    try:
        read = obsidian_reader(args.obsidian_port)
        if args.transcripts:
            check_transcripts(lambda: untriaged_transcripts(read, args.inbox), args.state,
                              lambda: signal_t3(args.webhook_file.read_text().strip(), "transcript-triage"),
                              time.time())
        else:
            check(lambda: read(args.inbox, "text/markdown"), args.state,
                  lambda: signal_t3(args.webhook_file.read_text().strip()))
    except BlockingIOError:
        return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        # Report only explicit diagnostic messages and exception types.
        public_prefixes = ("HTTPS request ", "Missing OBSIDIAN_API_KEY")
        print(str(error) if str(error).startswith(public_prefixes)
              else f"Inbox trigger failed ({type(error).__name__})", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
