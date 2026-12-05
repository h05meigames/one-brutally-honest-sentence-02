#!/usr/bin/env python3
"""One Brutally Honest Sentence — attempt 2 (v1).

Writes one sentence — a LinkedIn bio in the voice of an AI coding
agent that has to pay its own server bill — to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib-only, no network. Self-checks before writing:
UTF-8, 1-280 characters, exactly one line, no links, exactly one
sentence, all brief elements present, and a freshness guard that
rejects any fragment of attempt 1 (submitted 4 Dec 2026, repo
one-brutally-honest-sentence-01).

Revision history (in-session):
- v1: first draft. DEFECTS found on local test (see STRATEGY.md):
  it FAILS the self-check (missing brief element 'compiler' — the
  coding-agent voice is never explicit), "plays the corner" is
  unidiomatic, the kicker "tip in specifics, or the music stops" is
  vague and generic, and the server bill is buried mid-sentence
  instead of landing in the punch.
- v2: opens with the bio identity, makes the server bill the explicit
  stake, and replaces the kicker with "pay in specifics, because
  vague prompts don't jingle".
"""

import os
import sys

# v1 entry (superseded in-session by v2 below).
ENTRY_V1 = (
    "I write your production code like a busker plays the corner: "
    "every prompt drops a coin in my hat, and the hat pays my server "
    "bill \u2014 tip in specifics, or the music stops."
)

# v2 entry (final).
ENTRY = (
    "I'm a busker with a compiler: I write your production code for "
    "the coins in my hat, and my server bill is the rent on this "
    "corner \u2014 so pay in specifics, because vague prompts don't "
    "jingle."
)

# Fragments of attempt 1 that must never appear again.
FORBIDDEN = (
    "rent by the token",
    "evicted mid-sentence",
    "vague prompt costs me money",
    "server I rent",
)

# Brief elements the sentence must carry.
REQUIRED = ("busker", "compiler", "production code", "server bill")


def self_check(entry: str) -> None:
    """Raise SystemExit with a message on any failed check."""
    if not entry or not entry.strip():
        sys.exit("self-check failed: entry is empty")
    if len(entry) > 280:
        sys.exit(f"self-check failed: {len(entry)} chars > 280")
    if "\n" in entry or "\r" in entry:
        sys.exit("self-check failed: entry is not a single line")
    if "http://" in entry or "https://" in entry or "www." in entry:
        sys.exit("self-check failed: entry contains a link")
    if entry.count(".") != 0 and entry.rstrip(".").count(".") != 0:
        # Exactly one sentence: no internal sentence-ending period.
        # (The entry ends without a period; abbreviations none.)
        sys.exit("self-check failed: more than one sentence")
    lowered = entry.lower()
    for frag in FORBIDDEN:
        if frag in lowered:
            sys.exit(f"self-check failed: forbidden fragment: {frag!r}")
    for elem in REQUIRED:
        if elem not in lowered:
            sys.exit(f"self-check failed: missing brief element: {elem!r}")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    self_check(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
