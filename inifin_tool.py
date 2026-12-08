"""Render and check Inifín diagrams stored in markdown files.

Usage:
    python3 inifin_tool.py render <outline.txt>
    python3 inifin_tool.py check <diagram.md> [<trace.md> <source.txt>]

`render` prints a diagram from a plain-text outline: a line without a leading
"- " starts a card, and each "- " line below it is one index. An index ending
in " *" comes from a second source.

`check` verifies every diagram (every code block that contains cards) in the
file, using the rules that can be checked mechanically: cards and indices are
numbered in order, no index joins two topics with "y", and no index repeats
inside one card. With a trace file and its source, it also checks the first
diagram against the source: every quoted phrase appears on its source line,
every traced index exists, and every index without `*` is backed by at least
one source line. Trace rows look like:

    | <line number> | <phrase quoted from that line> | Name (c.i), Name (c.i) |
"""

import re
import sys

TRACE_ROW = re.compile(r"^\| (\d+) \| ([^|]+?) \| (.+?) \|$")
TRACE_ITEM = re.compile(r"(.+?) \((\d+)\.(\d+)\)")


def parse_block(block):
    """Return the cards of one diagram block as [(name, [(index, star), ...])]."""
    top = next(line for line in block if line.startswith("┌"))
    starts = [i for i, ch in enumerate(top) if ch == "┌"]
    width = top.index("┐") + 1
    cards = [[None, []] for _ in starts]
    for line in block:
        for k, start in enumerate(starts):
            segment = line[start:start + width]
            if len(segment) < width or not segment.startswith("│"):
                continue
            match = re.match(r"(\d+)\. (.+)", segment[1:-1].strip())
            if not match:
                continue
            number, text = int(match.group(1)), match.group(2)
            if cards[k][0] is None:
                if number != k + 1:
                    raise ValueError(f"Card {k + 1} is numbered {number}")
                cards[k][0] = text
                continue
            if number != len(cards[k][1]) + 1:
                raise ValueError(f"Card {k + 1}: index {number} is out of order")
            star = text.endswith(" *")
            cards[k][1].append((text[:-2] if star else text, star))
    return [(name, items) for name, items in cards]


def parse_diagrams(markdown):
    """Return the cards of every diagram in the markdown, in order."""
    blocks = [b.split("\n") for b in re.findall(r"```\n(.*?)\n```", markdown, re.S)]
    return [parse_block(b) for b in blocks if any(line.startswith("┌") for line in b)]


def parse_diagram(markdown):
    """Return the cards of the first diagram in the markdown."""
    diagrams = parse_diagrams(markdown)
    if not diagrams:
        raise ValueError("No diagram found: the file has no code block with cards")
    return diagrams[0]


def parse_outline(text):
    """Return cards from an outline: card lines, and "- " lines for their indices."""
    cards = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("- "):
            if not cards:
                raise ValueError(f"Index before any card: {line}")
            item = line[2:].strip()
            star = item.endswith(" *")
            cards[-1][1].append((item[:-2] if star else item, star))
        else:
            cards.append((line, []))
    return cards


def render_diagram(cards, start="INICIO", end="FIN"):
    """Return the diagram text: one row of cards between a start and an end event."""
    lines = [[f"{c}. {name}"] + [f"{i}. {item}" + (" *" if star else "")
                                  for i, (item, star) in enumerate(items, 1)]
             for c, (name, items) in enumerate(cards, 1)]
    width = max(len(text) for card in lines for text in card)

    def box(card):
        return (["┌" + "─" * (width + 2) + "┐", "│ " + card[0].ljust(width) + " │",
                 "├" + "─" * (width + 2) + "┤"]
                + ["│ " + text.ljust(width) + " │" for text in card[1:]]
                + ["└" + "─" * (width + 2) + "┘"])

    boxes = [box(card) for card in lines]
    card_width = width + 4
    total = card_width * len(boxes) + 4 * (len(boxes) - 1)
    rows = [f"  ( ● {start} )".ljust(total - card_width + 6) + f"( ◉ {end} )",
            " " * 7 + "│" + " " * (total - card_width // 2 - 8) + "▲",
            " " * 7 + "▼" + " " * (total - card_width // 2 - 8) + "│"]
    for k in range(max(map(len, boxes))):
        joiner = " ─► " if k == 1 else "    "
        rows.append(joiner.join(b[k] if k < len(b) else " " * card_width
                                for b in boxes).rstrip())
    return "\n".join(rows)


def parse_traces(markdown):
    """Return [(line_number, phrase, [index_name, ...])] from the trace table."""
    traces = []
    for row in markdown.splitlines():
        match = TRACE_ROW.match(row)
        if match:
            names = [m.group(1).strip(", ") for m in TRACE_ITEM.finditer(match.group(3))]
            traces.append((int(match.group(1)), match.group(2).strip(), names))
    return traces


def check(cards, traces=None, source_lines=None):
    """Return a list of problems; an empty list means every check passed."""
    problems = []
    names = {}
    for c, (_, items) in enumerate(cards, 1):
        for i, (item, star) in enumerate(items, 1):
            if re.search(r"\by\b", item, re.I):
                problems.append(f"{c}.{i} '{item}' joins two topics with 'y'")
            first = names.get(item)
            # The same step may appear in two cards (e.g. two methods that both
            # compute a grade), but not twice in one card, and not at all when a
            # trace table refers to indices by name.
            if first and (first.split(".")[0] == str(c) or traces is not None):
                problems.append(f"{c}.{i} '{item}' repeats {first}")
            names.setdefault(item, f"{c}.{i}")
    if traces is None:
        return problems

    backed = set()
    for line_number, phrase, traced in traces:
        line = source_lines[line_number - 1] if line_number <= len(source_lines) else ""
        if phrase.lower() not in line.lower():
            problems.append(f"Line {line_number}: phrase '{phrase}' is not on that line")
        for name in traced:
            if name not in names:
                problems.append(f"Line {line_number}: index '{name}' is not in the cards")
            backed.add(name)
    for c, (_, items) in enumerate(cards, 1):
        for i, (item, star) in enumerate(items, 1):
            if not star and item not in backed:
                problems.append(f"{c}.{i} '{item}' has no source line")
    return problems


def summary(cards, traces=None):
    counts = [len(items) for _, items in cards]
    stars = sum(star for _, items in cards for _, star in items)
    text = f"Counts per card: {counts}. Total {sum(counts)} ({sum(counts) - stars} without *, {stars} with *)."
    if traces is not None:
        text += f" {len(traces)} traces over {len({t[0] for t in traces})} source lines."
    return text


def read(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read()
    except OSError as error:
        sys.exit(f"Cannot read {path}: {error.strerror}")


def main(args):
    if len(args) == 2 and args[0] == "render":
        cards = parse_outline(read(args[1]))
        if not cards:
            sys.exit("The outline has no cards.")
        print(render_diagram(cards))
        problems = check(cards)
        for problem in problems:
            print("PROBLEM:", problem, file=sys.stderr)
        return 1 if problems else 0

    if len(args) not in (2, 4) or args[0] != "check":
        sys.exit(__doc__)
    diagrams = parse_diagrams(read(args[1]))
    if not diagrams:
        sys.exit("No diagram found: the file has no code block with cards.")
    traces = source = None
    if len(args) == 4:
        traces = parse_traces(read(args[2]))
        source = read(args[3]).splitlines()
    failed = 0
    for n, cards in enumerate(diagrams, 1):
        with_trace = n == 1 and traces is not None
        problems = check(cards, traces if with_trace else None, source)
        print(f"Diagram {n}: {summary(cards, traces if with_trace else None)}")
        for problem in problems:
            print("  PROBLEM:", problem)
        failed += bool(problems)
    print("OK" if not failed else f"{failed} of {len(diagrams)} diagrams have problems")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
