#!/usr/bin/env python3
"""Heuristic scanner for common AI-writing tells.

Based on the "words to watch" lists in Wikipedia:Signs of AI writing.
It flags candidate phrases by category with line numbers. It is a map for a
human (or Claude) to review in context, not a verdict: a hit is not
necessarily wrong, and a clean scan doesn't mean the prose is good.

Usage:
    python scan_tells.py FILE [FILE ...]
    cat draft.md | python scan_tells.py
    python scan_tells.py --json FILE      # machine-readable summary
"""
import argparse
import json
import re
import sys

W = r"\b"

CATEGORIES = {
    "significance/legacy puffery": [
        r"\b(stands|serves|standing|serving) as\b",
        r"\b(is|was|remains|stands as) a (testament|reminder)\b",
        r"\b(crucial|pivotal|vital|significant|key) (role|moment|turning point)\b",
        r"\b(underscor|highlight)(es|ed|ing)? (its|the|their|his|her) (importance|significance)\b",
        r"\breflect(s|ed|ing)? (a )?broader\b",
        r"\b(symboliz|represent)(es|ed|ing) (its|the|their) (ongoing|enduring|lasting)\b",
        r"\bsetting the stage for\b",
        r"\b(marks?|marking|represents?) a (shift|turning point|milestone|new chapter)\b",
        r"\bevolving landscape\b",
        r"\bfocal point\b",
        r"\bindelible mark\b",
        r"\bdeeply rooted\b",
        r"\bforms? part of the (wider|broader)\b",
        r"\b(shaped|sparked|fueled) (conversations|discussions|debates?) (about|around|on)\b",
        r"\b(enduring|lasting) (legacy|impact|influence)\b",
    ],
    "superficial -ing analysis": [
        r",\s+(highlighting|underscoring|emphasizing|showcasing|reflecting|symbolizing|"
        r"ensuring|contributing to|cultivating|fostering|encompassing|enhancing|"
        r"solidifying|cementing|demonstrating|illustrating)\b",
        r"\bvaluable insights?\b",
        r"\b(aligns?|resonates?|resonating|aligning) with\b",
    ],
    "AI vocabulary": [
        r"^\s*Additionally\b|(?<=[.!?]\s)Additionally\b",
        r"\bboast(s|ed|ing)?\b",
        r"\bbolster(s|ed|ing)?\b",
        r"\bcrucial\b",
        r"\bdelv(e|es|ed|ing)\b",
        r"\bdeep dive\b",
        r"\benduring\b",
        r"\bgarner(s|ed|ing)?\b",
        r"\bintricac(y|ies)\b|\bintricate\b",
        r"\binterplay\b",
        r"\blandscape\b",
        r"\bmeticulous(ly)?\b",
        r"\bpivotal\b",
        r"\brobust\b",
        r"\bshowcas(e|es|ed|ing)\b",
        r"\btapestry\b",
        r"\btestament\b",
        r"\bunderscor(e|es|ed|ing)\b",
        r"\bvibrant\b",
        r"\bfoster(s|ed|ing)?\b",
        r"\benhanc(e|es|ed|ing)\b",
        r"\bhighlight(s|ed|ing)?\b",
        r"\bleverag(e|es|ed|ing)\b",
        r"\bmultifaceted\b",
        r"\bseamless(ly)?\b",
        r"\bnavigat(e|es|ed|ing) the\b",
        r"\brealm\b",
        r"\bever-evolving\b",
        r"\bgame[- ]changer\b",
    ],
    "copula avoidance (serves as / boasts / features)": [
        r"\b(serves|functions|operates|acts) as (a|an|the)\b",
        r"\b(boasts|features|offers) (a|an|over|more than|\d)\b",
        r"\bholds the distinction of\b",
        r"\brefers to (a|an|the)\b",
    ],
    "negative parallelism": [
        r"\bnot (just|only|merely|simply)\b[^.?!]{0,80}\b(but|it'?s|it is)\b",
        r"\b(it|this|that)(?:'s| is|’s) not (about )?[^.?!]{1,60}[,;—–-]+\s*(it|this|that)(?:'s| is|’s)\b",
        r"\bisn['’]t just\b",
        r"\bmore than (just|merely|simply)\b",
        r"\brather than\b",
        r"\bno [^,.;]{1,30}, no [^,.;]{1,30}, just\b",
    ],
    "vague connection/attribution": [
        r"\b(in connection with|connected (with|to)|in association with|associated with)\b",
        r"\b(experts|observers|critics|scholars|analysts|industry reports?) (argue|say|note|have (noted|cited|argued)|suggest)\b",
        r"\bsome critics\b",
        r"\b(several|numerous|many|various) (sources|publications|outlets|reviewers)\b",
        r"\b(widely|particularly) (associated|recognized|regarded|acclaimed)\b",
    ],
    "notability / media-coverage emphasis": [
        r"\bindependent coverage\b",
        r"\b(local|regional|national|international|major) (and \w+ )?(media|news) (outlets|networks|coverage)\b",
        r"\btrade publications?\b",
        r"\b(profiled|featured|cited|covered) (in|by) (numerous|several|various|major|multiple)\b",
        r"\b(maintains|has) (an active|a strong|a growing) (digital |online |social media )?presence\b",
        r"\b(records|databases|listings|filings) (identify|list|describe)\b",
    ],
    "hedging disclaimers": [
        r"\b(specific )?details (are|remain) (limited|scarce)\b",
        r"\bnot (widely|publicly) (available|documented|disclosed)\b",
        r"\bbased on (the )?available (information|sources)\b",
        r"\bin the (provided|available) (sources|search results)\b",
        r"\bdoes not (by itself )?establish\b",
        r"\bshould not be confused with\b",
        r"\bit is important to note\b|\bit['’]s important to note\b|\bit is worth noting\b",
        r"\bmaintains a low profile\b|\bkeeps (his|her|their) personal (life|details) private\b",
        r"\bas of my (last|latest) (training|knowledge) (update|cutoff)\b",
    ],
    "challenges / future-prospects formula": [
        r"\bdespite (its|their|his|her|these)\b[^.]{0,80}\bfaces?\b",
        r"\bdespite these challenges\b",
        r"\bfuture (outlook|prospects)\b",
        r"\bawards and recognition\b",
    ],
    "summary / conclusion": [
        r"\bin (summary|conclusion)\b",
        r"^\s*overall,",
        r"\bto sum up\b",
    ],
    "chat leaking into text": [
        r"\b(certainly|of course|absolutely)!",
        r"\byou['’]re absolutely right\b",
        r"\bI hope this helps\b",
        r"\blet me know\b",
        r"\bwould you like\b",
        r"\bis there anything else\b",
        r"\bhere(?:'s| is) (a|an|the|your)\b",
        r"\bas an AI\b|\bas a (large )?language model\b",
        r"\bwikipedia-style\b",
    ],
    "placeholders / artifacts": [
        r"\[(your|insert|company|name|date|link)[^\]]*\]",
        r"\b20\d\d-xx-xx\b",
        r"INSERT_\w+",
        r"example\.com/\w+",
        r"contentReference\[|oaicite|turn\d+search\d+",
        r"utm_source=",
    ],
    "promotional tone": [
        r"\bnestled\b",
        r"\bin the heart of\b",
        r"\bgroundbreaking\b",
        r"\brenowned\b",
        r"\bdiverse array\b",
        r"\bcommitment to\b",
        r"\bnatural beauty\b",
        r"\brich (history|heritage|tradition|culture)\b",
        r"\bexemplif(y|ies|ied)\b",
        r"\bunparalleled\b",
        r"\bworld-class\b",
    ],
}

EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U00002B50\U00002705]"
)


def strip_code(text):
    """Blank out fenced code blocks and inline code so they aren't flagged; keeps line numbers."""
    out, fence = [], False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
            out.append("")
            continue
        out.append("" if fence else re.sub(r"`[^`]*`", "", line))
    return "\n".join(out)


def scan(text):
    text = strip_code(text)
    lines = text.splitlines()
    hits = {}
    for cat, pats in CATEGORIES.items():
        rx = re.compile("|".join(f"(?:{p})" for p in pats), re.IGNORECASE | re.MULTILINE)
        for i, line in enumerate(lines, 1):
            for m in rx.finditer(line):
                hits.setdefault(cat, []).append((i, m.group(0).strip()))

    fmt = []
    for i, line in enumerate(lines, 1):
        s = line.strip()
        h = re.match(r"^(#{1,6})\s+(.*)$", s)
        if h:
            words = [w for w in re.findall(r"[A-Za-z][\w'-]*", h.group(2))]
            small = {"a", "an", "the", "and", "or", "of", "in", "on", "for", "to", "at", "by", "with"}
            caps = [w for w in words[1:] if w.lower() not in small and sum(c.isupper() for c in w) < 2]
            if len(caps) >= 3 and all(w[0].isupper() for w in caps):
                fmt.append((i, "Title Case heading: " + s[:60]))
            if EMOJI.search(h.group(2)):
                fmt.append((i, "emoji in heading: " + s[:60]))
        if re.match(r"^([-*]|\d+\.)\s+\*\*[^*]+:?\*\*:?", s):
            fmt.append((i, "inline-header list item: " + s[:60]))
        elif re.match(r"^([-*]|\d+\.)\s+", s) and EMOJI.search(s[:6]):
            fmt.append((i, "emoji-led list item: " + s[:60]))
    if fmt:
        hits["formatting"] = fmt

    words = len(re.findall(r"\b\w+\b", text))
    em = text.count("—")
    bold = len(re.findall(r"\*\*[^*\n]+\*\*", text))
    curly = len(re.findall("[“”‘’]", text))
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", text)) if len(s.split()) > 2]
    lens = [len(s.split()) for s in sentences]
    stats = {
        "words": words,
        "em_dashes": em,
        "em_dashes_per_1000_words": round(em * 1000 / words, 1) if words else 0,
        "bold_spans": bold,
        "curly_quotes": curly,
        "sentences": len(lens),
        "mean_sentence_len": round(sum(lens) / len(lens), 1) if lens else 0,
        "pct_sentences_8_to_20_words": round(100 * sum(8 <= n <= 20 for n in lens) / len(lens)) if lens else 0,
    }
    total = sum(len(v) for v in hits.values())
    stats["total_flags"] = total
    stats["flags_per_100_words"] = round(total * 100 / words, 2) if words else 0
    return hits, stats


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*")
    ap.add_argument("--json", action="store_true", help="print a JSON summary")
    a = ap.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")
    sources = [(f, open(f, encoding="utf-8").read()) for f in a.files] or [("<stdin>", sys.stdin.read())]
    report = {}
    for name, text in sources:
        hits, stats = scan(text)
        report[name] = {"stats": stats, "hits": {k: [{"line": l, "match": m} for l, m in v] for k, v in hits.items()}}
        if a.json:
            continue
        print(f"== {name}")
        for cat, items in hits.items():
            print(f"\n[{cat}] ({len(items)})")
            for line, m in items:
                print(f"  L{line}: {m}")
        print("\nstats: " + ", ".join(f"{k}={v}" for k, v in stats.items()))
        if stats["em_dashes_per_1000_words"] > 5:
            print("note: em dashes are dense; consider commas, parentheses, colons or new sentences.")
        if stats["sentences"] >= 8 and stats["pct_sentences_8_to_20_words"] >= 85:
            print("note: sentence lengths are very uniform; vary them.")
        print()
    if a.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
