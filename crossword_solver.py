#!/usr/bin/env python3
"""
Crossword solver: Claude proposes candidate answers per clue, then a
backtracking search (most-constrained slot first) finds a consistent grid.

Usage:
    pip install anthropic            # plus `puzpy` if you use .puz files
    export ANTHROPIC_API_KEY=...
    python crossword_solver.py puzzle.json
    python crossword_solver.py puzzle.puz --wordlist words.txt

JSON format:
{
  "grid": ["...#....", ...],        # '#' = block, '.' = open, letter = prefilled
  "across": {"1": "clue text", ...},
  "down":   {"1": "clue text", ...}
}
"""
import argparse
import json
import os
import re
import sys


# ---------------------------------------------------------------- grid / slots
def build_slots(grid):
    """Return {(num, 'A'|'D'): [(r, c), ...]} using standard crossword numbering."""
    R, C = len(grid), len(grid[0])

    def blk(r, c):
        return not (0 <= r < R and 0 <= c < C) or grid[r][c] == "#"

    slots, num = {}, 0
    for r in range(R):
        for c in range(C):
            if blk(r, c):
                continue
            starts_across = blk(r, c - 1) and not blk(r, c + 1)
            starts_down = blk(r - 1, c) and not blk(r + 1, c)
            if not (starts_across or starts_down):
                continue
            num += 1
            if starts_across:
                cells, cc = [], c
                while not blk(r, cc):
                    cells.append((r, cc))
                    cc += 1
                slots[(num, "A")] = cells
            if starts_down:
                cells, rr = [], r
                while not blk(rr, c):
                    cells.append((rr, c))
                    rr += 1
                slots[(num, "D")] = cells
    return slots


def load_puzzle(path):
    if path.lower().endswith(".puz"):
        import puz  # pip install puzpy

        p = puz.read(path)
        W = p.width
        grid = []
        for r in range(p.height):
            row = p.fill[r * W:(r + 1) * W]
            grid.append("".join("#" if ch == "." else ("." if ch == "-" else ch) for ch in row))
        numbering = p.clue_numbering()
        clues = {
            (d["num"], "A"): d["clue"] for d in numbering.across
        }
        clues.update({(d["num"], "D"): d["clue"] for d in numbering.down})
        return grid, clues

    with open(path) as f:
        data = json.load(f)
    clues = {(int(n), "A"): t for n, t in data["across"].items()}
    clues.update({(int(n), "D"): t for n, t in data["down"].items()})
    return data["grid"], clues

def candidates_path(puzzle_path):
    """<this script's directory>/<puzzle name>_candidates.json"""
    stem = os.path.splitext(os.path.basename(puzzle_path))[0]
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), f"{stem}_candidates.json")


def normalize_candidates(slots, raw):
    """Turn {"12A": [...]} into {(12, 'A'): [WORDS]}, keeping only right-length words."""
    out = {}
    for (n, d), cells in slots.items():
        words = []
        for w in raw.get(f"{n}{d}", []):
            w = re.sub(r"[^A-Z]", "", str(w).upper())
            if len(w) == len(cells) and w not in words:
                words.append(w)
        out[(n, d)] = words
    return out

# ------------------------------------------------------------ candidate source
def llm_candidates(slots, clues, per_clue, model, puzzle_path):
    """Return {slot: [WORDS]}: from the saved candidates file if it exists,
    otherwise by asking Claude (and then saving the result to that file)."""
    cand_path = candidates_path(puzzle_path)
    if os.path.exists(cand_path):
        print(f"Loading candidates from {cand_path} (skipping Anthropic call)")
        with open(cand_path) as f:
            return normalize_candidates(slots, json.load(f))

    """Ask Claude for ranked candidate answers; returns {slot: [WORDS]}."""
    import anthropic

    client = anthropic.Anthropic()

    lines = [f'{n}{d} ({len(slots[(n, d)])} letters): {clues[(n, d)]}'
             for (n, d) in sorted(slots, key=lambda k: (k[1], k[0]))]

    prompt = (
        f"Solve these crossword clues. For each, give up to {per_clue} candidate "
        "answers of EXACTLY the stated length, best guess first, letters only, "
        "uppercase, no spaces. Reply with only a JSON object mapping the clue id "
        'like "12A" to a list of strings.\n\n' + "\n".join(lines)
    )

    msg = client.messages.create(
        model=model,
        max_tokens=16000,
        messages=[{"role": "user", "content": prompt}],
    )

    # msg = client.messages.create(
    #     model=model,
    #     max_tokens=16000,
    #     messages=[{"role": "user", "content": "What should I search for to find the latest developments in renewable energy?"}],
    # )

    text = "".join(b.text for b in msg.content if b.type == "text")
    text = re.sub(r"```(?:json)?", "", text).strip()
    raw = json.loads(text[text.index("{"): text.rindex("}") + 1])

    out = {}
    for (n, d), cells in slots.items():
        words = []
        for w in raw.get(f"{n}{d}", []):
            w = re.sub(r"[^A-Z]", "", str(w).upper())
            if len(w) == len(cells) and w not in words:
                words.append(w)
        out[(n, d)] = words
    return out


def load_wordlist(path):
    by_len = {}
    if path:
        with open(path) as f:
            for line in f:
                w = re.sub(r"[^A-Z]", "", line.strip().upper())
                if w:
                    by_len.setdefault(len(w), []).append(w)
    return by_len


# ----------------------------------------------------------------- the solver
def solve(grid, slots, cands, wordlist, node_limit=2_000_000):
    cell_val = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch not in "#.":
                cell_val[(r, c)] = ch.upper()

    assigned = {}
    nodes = 0

    def options(slot):
        cells = slots[slot]
        pat = [cell_val.get(cell) for cell in cells]
        ok = lambda w: all(p is None or p == ch for p, ch in zip(pat, w))
        primary = [w for w in cands[slot] if ok(w)]
        extra = []
        if wordlist and len(primary) < 3:  # wordlist is a low-priority fallback
            extra = [w for w in wordlist.get(len(cells), []) if ok(w) and w not in primary][:200]
        return primary + extra

    def backtrack():
        nonlocal nodes
        nodes += 1
        if nodes > node_limit:
            return False
        todo = [s for s in slots if s not in assigned]
        if not todo:
            return True
        # most constrained slot first
        opts = {s: options(s) for s in todo}
        slot = min(todo, key=lambda s: len(opts[s]))
        if not opts[slot]:
            return False
        for w in opts[slot]:
            changed = []
            for cell, ch in zip(slots[slot], w):
                if cell not in cell_val:
                    cell_val[cell] = ch
                    changed.append(cell)
            assigned[slot] = w
            # forward check: every crossing slot must still have an option
            if all(options(s) for s in todo if s != slot) and backtrack():
                return True
            del assigned[slot]
            for cell in changed:
                del cell_val[cell]
        return False

    return (dict(assigned), dict(cell_val)) if backtrack() else (None, None)


def render(grid, cell_val):
    rows = []
    for r, row in enumerate(grid):
        rows.append(" ".join("#" if ch == "#" else cell_val.get((r, c), "?")
                             for c, ch in enumerate(row)))
    return "\n".join(rows)


# ------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("puzzle", help="puzzle .json or .puz file")
    ap.add_argument("--model", default=os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5"))
    ap.add_argument("--per-clue", type=int, default=5, help="candidates requested per clue")
    ap.add_argument("--wordlist", help="optional text file, one word per line (fallback fill)")
    ap.add_argument("--out", help="write solution JSON here")
    args = ap.parse_args()

    grid, clues = load_puzzle(args.puzzle)
    slots = build_slots(grid)
    missing = [s for s in slots if s not in clues]
    if missing:
        sys.exit(f"No clue text for slots: {missing}")

    print(f"{len(slots)} entries; asking {args.model} for candidates...")
    cands = llm_candidates(slots, clues, args.per_clue, args.model, args.puzzle)

    # Save the candidates next to this script as <puzzle name>_candidates.json
    stem = os.path.splitext(os.path.basename(args.puzzle))[0]
    cand_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"{stem}_candidates.json")
    if not os.path.exists(cand_path):
        with open(cand_path, "w") as f:
            json.dump({f"{n}{d}": w for (n, d), w in sorted(cands.items(), key=lambda kv: (kv[0][1], kv[0][0]))},
                      f, indent=2)
        print(f"Candidates written to {cand_path}")

    wordlist = load_wordlist(args.wordlist)

    answers, cells = solve(grid, slots, cands, wordlist)
    if answers is None:
        sys.exit("No consistent fill found. Try --per-clue 10 or supply --wordlist.")

    print(render(grid, cells))
    if args.out:
        with open(args.out, "w") as f:
            json.dump({f"{n}{d}": w for (n, d), w in sorted(answers.items())}, f, indent=2)


if __name__ == "__main__":
    main()
