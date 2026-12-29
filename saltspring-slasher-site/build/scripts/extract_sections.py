#!/usr/bin/env python3
"""Deterministic section extractor for the Salt Spring Slasher live snapshot.
Extracts, per <section id=...>, the visible text (tags stripped, entities
unescaped, whitespace normalised exactly as rendered lines) and any asset
references inside the section. Stdlib only (OBCS section 3 hierarchy)."""
import hashlib, html.parser, json, re, sys

SRC = sys.argv[1]

class SectionParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.sections = {}      # id -> list of text chunks
        self.assets = {}        # id -> list of refs
        self.cur = None
        self.depth = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "section":
            if self.cur is None and a.get("id"):
                self.cur = a["id"]; self.depth = 1
                self.sections[self.cur] = []; self.assets[self.cur] = []
                return
            elif self.cur is not None:
                self.depth += 1
        if self.cur is not None:
            for k in ("src", "href"):
                if a.get(k):
                    self.assets[self.cur].append(a[k])
            if tag in ("p","h1","h2","h3","h4","li","div","span","a","strong","em","br"):
                self.sections[self.cur].append("\n")
    def handle_endtag(self, tag):
        if tag == "section" and self.cur is not None:
            self.depth -= 1
            if self.depth == 0:
                self.cur = None
    def handle_data(self, data):
        if self.cur is not None:
            self.sections[self.cur].append(data)

raw = open(SRC, "rb").read()
print("snapshot_bytes", len(raw))
print("snapshot_sha256", hashlib.sha256(raw).hexdigest())
p = SectionParser()
p.feed(raw.decode("utf-8"))
out = {}
for sid, chunks in p.sections.items():
    text = "".join(chunks)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in text.split("\n")]
    lines = [ln for ln in lines if ln]
    body = "\n".join(lines)
    out[sid] = {"text": body, "assets": sorted(set(p.assets[sid]))}
    fn = f"section-{sid}.txt"
    open(fn, "w", encoding="utf-8").write(body + "\n")
    print(sid, "lines", len(lines), "sha256", hashlib.sha256((body + "\n").encode()).hexdigest(), "assets", out[sid]["assets"])
open("sections.json", "w", encoding="utf-8").write(json.dumps(out, indent=1, ensure_ascii=False))
