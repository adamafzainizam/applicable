#!/usr/bin/env python3
"""Make a plain-text twin of a markdown note. Stdlib only.

Usage:
    md_to_txt.py in.md out.txt [rule-char]

Conventions:
    # Title      -> TITLE between two 78-character rules
    ## Heading   -> HEADING with a dash underline
    ### Heading  -> a plain line
    ---          -> a 78-character rule in rule-char (default "-")
    **bold**, *italic*, `code` -> markers stripped
    - item       -> "  * item"
    > quote      -> "    | quote"
Fenced code blocks are copied as they are, without the fence lines.

Trap: the rule character differs per file. Pass the one the existing .txt used,
or the next regeneration rewrites every horizontal rule.
"""
import re
import sys

WIDTH = 78


def strip_inline(s):
    s = re.sub(r"`([^`]*)`", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"__(.+?)__", r"\1", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", s)
    s = re.sub(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])", r"\1", s)
    return s


def convert(text, rule_char="-"):
    out, in_fence = [], False
    rule = rule_char * WIDTH
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            out.append(line)
            continue
        stripped = line.strip()
        if re.fullmatch(r"-{3,}|\*{3,}|_{3,}", stripped):
            out.append(rule)
        elif line.startswith("### "):
            out.append(strip_inline(line[4:].strip()))
        elif line.startswith("## "):
            h = strip_inline(line[3:].strip()).upper()
            out += [h, "-" * len(h)]
        elif line.startswith("# "):
            h = strip_inline(line[2:].strip()).upper()
            out += [rule, h, rule]
        elif re.match(r"\s*[-*] ", line):
            indent = len(line) - len(line.lstrip())
            out.append(" " * indent + "  * " + strip_inline(line.lstrip()[2:]))
        elif line.startswith(">"):
            out.append("    | " + strip_inline(line[1:].strip()))
        else:
            out.append(strip_inline(line))
    return "\n".join(out) + "\n"


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    if len(a) not in (2, 3):
        print(__doc__.split("\n\n")[1].strip(), file=sys.stderr)
        return 2
    with open(a[0], encoding="utf-8") as f:
        text = f.read()
    with open(a[1], "w", encoding="utf-8") as f:
        f.write(convert(text, a[2] if len(a) == 3 else "-"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
