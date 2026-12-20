#!/usr/bin/env python3
"""Learning log tooling for EASY-WORK. Standard library only.

Commands:
  new <milestone> <slug> [--title T] [--concepts "a,b,c"] [--force]
  check [--strict]
  index
  due [--days N]
  mark <card-id> [<card-id> ...]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEARN = ROOT / "docs" / "learning"
STATE = LEARN / ".state.json"

MAX_WORDS = 90
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FILE_RE = re.compile(r"^M\d{2}-[a-z0-9-]+\.md$")
URL_RE = re.compile(r"https?://\S+")

SECTIONS = [
    "What is it?",
    "What does it do in this project?",
    "How does it work?",
    "Why this and not something else?",
]

# characters and phrases the style guide forbids
BAD_CHARS = {
    "\u2014": "em dash",
    "\u2013": "en dash",
    "\u2018": "curly single quote",
    "\u2019": "curly apostrophe",
    "\u201c": "curly double quote",
    "\u201d": "curly double quote",
}
WATCH_WORDS = [
    "delve", "tapestry", "testament", "pivotal", "crucial", "vibrant", "seamless",
    "robust", "leverage", "showcase", "underscore", "serves as", "stands as",
    "not just", "moreover", "furthermore", "in conclusion", "it's important to note",
]


@dataclass
class Card:
    file: Path
    title: str
    id: str = ""
    tags: str = ""
    status: str = "done"
    sections: dict[str, str] = field(default_factory=dict)
    where: str = ""
    sources: str = ""
    qa: list[tuple[str, str]] = field(default_factory=list)
    raw: str = ""
    milestone: str = ""

    @property
    def anchor(self) -> str:
        a = self.title.lower()
        a = re.sub(r"[^\w\s-]", "", a)
        return re.sub(r"\s+", "-", a.strip())


def norm_milestone(m: str) -> str:
    m = m.strip().upper()
    mm = re.fullmatch(r"M?(\d{1,2})", m)
    if not mm:
        raise SystemExit(f"bad milestone id: {m!r} (use M3 or M03)")
    return f"M{int(mm.group(1)):02d}"


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s or "card"


def split_front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, text[end + 5 :]


def parse_cards(path: Path) -> tuple[dict[str, str], list[Card]]:
    text = path.read_text(encoding="utf-8")
    meta, body = split_front_matter(text)
    cards: list[Card] = []
    chunks = re.split(r"(?m)^## ", body)
    for chunk in chunks[1:]:
        lines = chunk.splitlines()
        card = Card(file=path, title=lines[0].strip(), raw=chunk, milestone=meta.get("milestone", ""))
        current: str | None = None
        buf: list[str] = []

        def flush() -> None:
            nonlocal buf, current
            if current in SECTIONS:
                card.sections[current] = " ".join(x.strip() for x in buf if x.strip())
            buf = []

        in_quick = False
        pending_q: str | None = None
        for line in lines[1:]:
            s = line.strip()
            if m := re.match(r"^id:\s*(.+)$", s):
                card.id = m.group(1).strip()
            elif m := re.match(r"^tags:\s*(.*)$", s):
                card.tags = m.group(1).strip()
            elif m := re.match(r"^status:\s*(.+)$", s):
                card.status = m.group(1).strip()
            elif m := re.match(r"^Where to look:\s*(.*)$", s):
                flush(); current = None; in_quick = False
                card.where = m.group(1).strip()
            elif m := re.match(r"^Sources?:\s*(.*)$", s):
                flush(); current = None; in_quick = False
                card.sources = m.group(1).strip()
            elif s == "Quick check":
                flush(); current = None; in_quick = True
            elif s in SECTIONS:
                flush(); current = s; in_quick = False
            elif in_quick and (m := re.match(r"^Q:\s*(.*)$", s)):
                pending_q = m.group(1).strip()
            elif in_quick and (m := re.match(r"^A:\s*(.*)$", s)):
                if pending_q is not None:
                    card.qa.append((pending_q, m.group(1).strip()))
                    pending_q = None
                else:
                    card.qa.append(("", m.group(1).strip()))
            elif current:
                buf.append(line)
        flush()
        if pending_q is not None:
            card.qa.append((pending_q, ""))
        cards.append(card)
    return meta, cards


def milestone_files() -> list[Path]:
    if not LEARN.exists():
        return []
    return sorted(p for p in LEARN.glob("M*.md") if FILE_RE.match(p.name))


def all_cards() -> list[tuple[dict[str, str], list[Card]]]:
    return [parse_cards(p) for p in milestone_files()]


def words(text: str) -> int:
    return len(text.split())


# ---------------------------------------------------------------- commands

def cmd_new(args: argparse.Namespace) -> int:
    m = norm_milestone(args.milestone)
    slug = slugify(args.slug)
    path = LEARN / f"{m}-{slug}.md"
    if path.exists() and not args.force:
        print(f"{path.relative_to(ROOT)} exists, use --force to overwrite", file=sys.stderr)
        return 1
    title = args.title or slug.replace("-", " ").capitalize()
    today = dt.date.today().isoformat()
    out = [
        "---",
        f"milestone: {m}",
        f"title: {title}",
        "status: draft",
        f"created: {today}",
        "---",
        "",
        f"# {m} learning log: {title}",
        "",
    ]
    concepts = [c.strip() for c in (args.concepts or "").split(",") if c.strip()]
    seen: set[str] = set()
    for c in concepts:
        cid = slugify(c)
        if cid in seen:
            continue
        seen.add(cid)
        out += [f"## {c}", f"id: {cid}", "tags: ", "status: todo", "", "TODO: fill with the ew-learn-log skill.", ""]
    LEARN.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out), encoding="utf-8")
    print(f"created {path.relative_to(ROOT)} with {len(seen)} placeholder cards")
    return 0


def lint_text(text: str, label: str, errors: list[str], warnings: list[str]) -> None:
    for ch, name in BAD_CHARS.items():
        if ch in text:
            errors.append(f"{label}: contains {name}")
    low = text.lower()
    for w in WATCH_WORDS:
        if w in low:
            warnings.append(f"{label}: watch word '{w}'")


def cmd_check(args: argparse.Namespace) -> int:
    errors: list[str] = []
    warnings: list[str] = []
    ids: dict[str, str] = {}
    todo = 0
    total = 0
    for meta, cards in all_cards():
        for c in cards:
            total += 1
            where = f"{c.file.name}#{c.anchor}"
            if not c.id or not ID_RE.match(c.id):
                errors.append(f"{where}: missing or bad id (use kebab-case)")
                continue
            if c.id in ids:
                errors.append(f"{where}: duplicate id '{c.id}' also in {ids[c.id]}")
            ids[c.id] = where
            if c.status == "todo":
                todo += 1
                if args.strict:
                    errors.append(f"{where}: still marked todo")
                continue
            for s in SECTIONS:
                text = c.sections.get(s, "")
                if not text:
                    errors.append(f"{where}: empty section '{s}'")
                elif words(text) > MAX_WORDS:
                    errors.append(f"{where}: section '{s}' has {words(text)} words (max {MAX_WORDS})")
            if not c.qa:
                errors.append(f"{where}: needs at least one Q and A")
            for q, a in c.qa:
                if not q or not a:
                    errors.append(f"{where}: incomplete Q and A pair")
            if not URL_RE.search(c.sources):
                errors.append(f"{where}: Sources needs at least one http(s) URL")
            if "TODO" in c.raw:
                errors.append(f"{where}: contains TODO")
            lint_text(c.raw, where, errors, warnings)
    for w in warnings:
        print("warn ", w)
    for e in errors:
        print("error", e)
    print(f"{total} cards, {todo} todo, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def first_sentence(text: str) -> str:
    m = re.match(r"(.+?[.!?])(\s|$)", text.strip())
    return m.group(1) if m else text.strip()


def cmd_index(_: argparse.Namespace) -> int:
    LEARN.mkdir(parents=True, exist_ok=True)
    rows = []
    gloss = []
    for meta, cards in all_cards():
        path = cards[0].file if cards else None
        if path is None:
            continue
        done = [c for c in cards if c.status != "todo"]
        todo = len(cards) - len(done)
        rows.append((meta.get("milestone", ""), meta.get("title", ""), meta.get("status", ""), len(done), todo, path.name))
        for c in done:
            gloss.append((c.title, first_sentence(c.sections.get(SECTIONS[0], "")), c.milestone, f"{path.name}#{c.anchor}"))
    idx = ["# Learning log index", "", "Generated by `tools/learn.py index`. Do not edit by hand.", ""]
    if rows:
        idx += ["| Milestone | Title | Status | Cards | Todo | File |", "|---|---|---|---|---|---|"]
        for m, t, s, n, td, f in rows:
            idx.append(f"| {m} | {t} | {s} | {n} | {td} | [{f}]({f}) |")
    else:
        idx.append("No milestone logs yet. They appear here after `just learn-new`.")
    (LEARN / "INDEX.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
    g = ["# Glossary", "", "Generated by `tools/learn.py index` from the learning cards. Do not edit by hand.", ""]
    if gloss:
        g += ["| Term | In one line | Milestone | Card |", "|---|---|---|---|"]
        for term, line, m, link in sorted(gloss, key=lambda x: x[0].lower()):
            g.append(f"| {term} | {line.replace('|', '/')} | {m} | [card]({link}) |")
    else:
        g.append("No cards yet.")
    (LEARN / "GLOSSARY.md").write_text("\n".join(g) + "\n", encoding="utf-8")
    print(f"index: {len(rows)} logs, glossary: {len(gloss)} terms")
    return 0


def load_state() -> dict[str, str]:
    if STATE.exists():
        try:
            return json.loads(STATE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def cmd_due(args: argparse.Namespace) -> int:
    state = load_state()
    today = dt.date.today()
    due = []
    for meta, cards in all_cards():
        for c in cards:
            if c.status == "todo" or not c.id:
                continue
            last = state.get(c.id)
            if last is None:
                due.append((c.milestone, c.id, "never"))
                continue
            days = (today - dt.date.fromisoformat(last)).days
            if days >= args.days:
                due.append((c.milestone, c.id, f"{days} days ago"))
    for m, cid, when in sorted(due):
        print(f"{m} {cid} (last reviewed: {when})")
    print(f"{len(due)} cards due")
    return 0


def cmd_mark(args: argparse.Namespace) -> int:
    known = {c.id for _, cards in all_cards() for c in cards if c.id}
    state = load_state()
    today = dt.date.today().isoformat()
    bad = [i for i in args.ids if i not in known]
    if bad:
        print(f"unknown card ids: {', '.join(bad)}", file=sys.stderr)
        return 1
    for i in args.ids:
        state[i] = today
    LEARN.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"marked {len(args.ids)} cards reviewed on {today}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new")
    n.add_argument("milestone")
    n.add_argument("slug")
    n.add_argument("--title")
    n.add_argument("--concepts")
    n.add_argument("--force", action="store_true")
    n.set_defaults(fn=cmd_new)
    c = sub.add_parser("check")
    c.add_argument("--strict", action="store_true", help="fail on cards still marked todo")
    c.set_defaults(fn=cmd_check)
    i = sub.add_parser("index")
    i.set_defaults(fn=cmd_index)
    d = sub.add_parser("due")
    d.add_argument("--days", type=int, default=7)
    d.set_defaults(fn=cmd_due)
    m = sub.add_parser("mark")
    m.add_argument("ids", nargs="+")
    m.set_defaults(fn=cmd_mark)
    args = p.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
