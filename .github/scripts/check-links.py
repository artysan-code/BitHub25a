#!/usr/bin/env python3
"""Verifica i link interni del vault come li risolve Obsidian.

Copre wikilink, embed, link Markdown, immagini e PDF (con `#page=N`), heading e blocchi (`#^id`).
Ignora codice, formule e frontmatter. I link esterni (http, mailto) non sono controllati.

Uso (dalla radice della repo):
  python3 .github/scripts/check-links.py                     # report (exit 0)
  python3 .github/scripts/check-links.py --strict            # exit 1 se trova link rotti
  python3 .github/scripts/check-links.py --dump out.tsv      # elenco ordinato (sorgente, target, frammento)
  python3 .github/scripts/check-links.py "Corsi/Secondo Anno/Algoritmi e Strutture Dati"   # solo quei sorgenti
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mdlinks  # noqa: E402


def collect(index, scope):
    notes = [f for f in index.files if f.endswith(".md") and not any(s in "/" + f for s in mdlinks.EXCLUDE_SUBSTR)]
    if scope:
        keep = []
        for s in scope:
            s = os.path.relpath(s, index.root).replace(os.sep, "/")
            keep += [f for f in notes if f == s or f.startswith(s.rstrip("/") + "/")]
        notes = keep
    return sorted(notes)


def scan(index, sources):
    """-> (righe di dump, rotti). Una riga per link interno: sorgente, target, frammento."""
    rows, broken = [], []
    for src in sources:
        lines = mdlinks.split_lines(index.read(src))
        kinds, _ = mdlinks.classify(lines)
        for t in mdlinks.iter_tokens(lines, kinds):
            path, frag, st = mdlinks.resolve_token(index, src, t)
            if st == "external" or st == "personal":
                continue
            if st == "ok":
                rows.append((src, path, frag))
            else:
                what = t.raw
                broken.append((src, t.line + 1, what, st))
                rows.append((src, "?" + (t.target if t.kind == "wiki" else t.url), t.frag if t.kind == "wiki" else ""))
    return sorted(rows), sorted(broken)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*", help="file o cartelle da controllare (default: tutto)")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--dump", metavar="FILE", help="scrive l'elenco TSV ordinato")
    ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    index = mdlinks.Index(os.path.abspath(a.root))
    sources = collect(index, a.paths)
    rows, broken = scan(index, sources)
    if a.dump:
        with open(a.dump, "w", encoding="utf-8") as fh:
            for r in rows:
                fh.write("\t".join(r) + "\n")
    if broken:
        print(f"Link rotti: {len(broken)} (su {len(rows)} link, {len(sources)} note)\n")
        for src, ln, what, st in broken:
            print(f"  {src}:{ln}\n    {what}  -> {st}")
    else:
        print(f"OK: nessun link rotto ({len(rows)} link, {len(sources)} note).")
    return 1 if (broken and a.strict) else 0


if __name__ == "__main__":
    sys.exit(main())
