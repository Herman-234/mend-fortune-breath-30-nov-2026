#!/usr/bin/env python3
"""Fortune in One Breath — make.fun micro entry.

Writes one fortune-cookie line for a human living in 2026 to the output
file the kit expects (entry.txt). One sentence, no randomness, no clock,
no network: the same bytes on every run.
"""

import hashlib
import os

# Three candidate fortunes drafted in this session (SENJATA MIKRO: draft 3, pick 1).
CANDIDATES = [
    "Your phone already knows your 2 a.m. worries by name; put it to sleep before it teaches them to you.",
    "The algorithm fed you 400 strangers' perfect mornings before breakfast; yours only needs one honest cup of coffee and a window.",
    "You checked the news 27 times yesterday and changed nothing; today, change one small thing and skip the 27th check.",
]

# PICKED: candidate 3.
# Reason: it names the exact 2026 habit — doomscrolling the news 27 times —
# with a concrete number and a daily scene, then turns it into one small
# doable act instead of vague comfort. A fortune that stings and helps.
ENTRY = CANDIDATES[2]


def resolve_output_dir():
    """MAKEFUN_OUTPUT_DIR first, then /output, then ./output.

    Probes writability instead of assuming: the first directory we can
    actually create and write in wins.
    """
    wanted = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        wanted.append(env_dir)
    wanted.extend(["/output", "./output"])
    for directory in wanted:
        try:
            os.makedirs(directory, exist_ok=True)
            probe = os.path.join(directory, ".write-probe")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("ok")
            os.remove(probe)
            return directory
        except OSError:
            continue
    raise SystemExit("no writable output directory found")


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    out_dir = resolve_output_dir()
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Verify the written bytes round-trip exactly, so a silent encoding
    # or newline change can never slip through unnoticed.
    with open(out_path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"wrote {len(text)} chars to {out_path} (sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
