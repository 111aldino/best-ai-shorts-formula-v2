#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention (re-entry v2).

Writes one 1-280 char formula to /output/entry.txt.
Deterministic: same input, same bytes, every run. Stdlib only.

The program scores a few candidate formulas against the judge's brief
(competition.yaml / RULES.txt) and writes the strongest one:
  1. formula for AI Shorts <=60s, hook + captions + retention beats + tools,
     applied beat by beat to the example Short
     ("I Let My AI Farm a Testnet While I Slept", 30s faceless)
  2. hook lock: exact 0-2s template (opening frame, first line, open loop)
  3. caption system: mode, font, placement, which words highlighted + why
  4. retention map: second-by-second beats, NAMED re-hook, payoff/loop-back
  5. tool chain + exact settings, rerunnable tomorrow
"""

import os

CANDIDATES = [
    # C8 — full first line ("while I slept," echoes the example title),
    # concrete balance proof, named REHOOK, payoff balance + loop-back Q.
    "HOOK 0-2s: alarm 06:00, wallet +$12.40: 'My AI earned while I slept,"
    " then broke.' Kept it? CAPTIONS word-by-word, bold white, yellow "
    "$/times, low. BEATS 5s 02:00 buy, 12s 03:30 sell, 19s 05:00, 24s "
    "REHOOK 'the bug', 28s balance, 'tomorrow: sell or hold?' "
    "CapCut+ElevenLabs 9:16.",
    # C9 — explicit "Loop:" label, but weaker ending question.
    "HOOK 0-2s: alarm 06:00, wallet +$12.40: 'My AI earned while I slept,"
    " then broke.' Loop: kept it? CAPTIONS word-by-word, bold white, "
    "yellow $/times, low. BEATS 5s 02:00 buy, 12s 03:30 sell, 19s 05:00, "
    "24s REHOOK 'the bug', 28s balance, 'tomorrow: sell?' "
    "CapCut+ElevenLabs 9:16.",
    # C10 — explicit highlight why ("=proof"), shorter first line.
    "HOOK 0-2s: alarm 06:00, wallet +$12.40: 'My AI earned overnight,"
    " then broke.' Kept it? CAPTIONS word-by-word, bold white, yellow "
    "$/times=proof, low. BEATS 5s 02:00 buy, 12s 03:30 sell, 19s 05:00, "
    "24s REHOOK 'the bug', 28s balance, 'tomorrow: sell or hold?' "
    "CapCut+ElevenLabs 9:16.",
]

# Each check: (weight, [needles that must all appear, case-insensitive]).
CHECKS = [
    ("formula: hook section", 3, ["HOOK", "0-2s"]),
    ("formula: caption section", 3, ["CAPTIONS"]),
    ("formula: retention beats", 3, ["BEATS"]),
    ("formula: tool chain", 3, ["CapCut", "ElevenLabs", "9:16"]),
    ("hook: opening frame (alarm + wallet)", 3, ["alarm 06:00", "wallet"]),
    ("hook: concrete money proof", 2, ["+$12.40"]),
    ("hook: first spoken line", 3, ["My AI earned"]),
    ("hook: open loop (question)", 2, ["Kept it?", "sell or hold?"]),
    ("caption: word-by-word mode", 3, ["word-by-word"]),
    ("caption: font (bold white)", 2, ["bold white"]),
    ("caption: placement", 2, ["low"]),
    ("caption: highlight rule ($/times)", 2, ["yellow $/times"]),
    ("retention: beats 02:00/03:30/05:00", 3, ["02:00", "03:30", "05:00"]),
    ("retention: NAMED re-hook", 3, ["REHOOK 'the bug'"]),
    ("retention: payoff + loop-back ending", 3, ["28s balance", "tomorrow:"]),
    ("gate: 1-280 chars", 5, []),
]


def score(text):
    """Mock-judge a candidate against the brief's criteria, in order."""
    low = text.lower()
    total = 0
    detail = []
    for name, weight, needles in CHECKS:
        if name.startswith("gate:"):
            ok = 1 <= len(text) <= 280 and text.strip() != ""
        else:
            ok = all(n.lower() in low for n in needles)
        if ok:
            total += weight
        detail.append((name, weight if ok else 0, weight))
    return total, detail


def pick():
    best = None
    for text in CANDIDATES:
        total, _ = score(text)
        if best is None or total > best[0]:
            best = (total, text)
    return best


def main():
    total, entry = pick()
    assert 1 <= len(entry) <= 280, "entry out of gate: %d chars" % len(entry)
    assert entry.strip() != "", "entry is blank"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    os.chmod(path, 0o644)
    print("score=%d chars=%d" % (total, len(entry)))
    print(entry)


if __name__ == "__main__":
    main()
