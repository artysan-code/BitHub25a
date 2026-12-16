#!/usr/bin/env python3
"""Converte i wikilink Obsidian in link Markdown relativi e sistema i `$$` (riga vuota prima e dopo).

  [[Nota]]                 -> [Nota](percorso/Nota.md)
  [[Nota#Heading|alias]]   -> [alias](percorso/Nota.md#Heading)   (heading come scritto nel target, codificato)
  ![[img.png|400]]         -> ![descrizione|400](assets/img.png)

Non tocca codice, formule né frontmatter. Idempotente. I link non risolvibili restano com'erano e
sono elencati.

Uso (dalla radice della repo):
  python3 .github/scripts/convert-links.py "Corsi/Secondo Anno/Algoritmi e Strutture Dati"
  python3 .github/scripts/convert-links.py --check <file|cartella>   # exit 1 se qualcosa cambierebbe
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mdlinks  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--check", action="store_true", help="non scrive; exit 1 se un file cambierebbe")
    ap.add_argument("--no-math", action="store_true", help="non toccare le righe vuote attorno a $$")
    ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.root)
    index = mdlinks.Index(root)
    files = []
    for p in a.paths:
        rel = os.path.relpath(os.path.abspath(p), root).replace(os.sep, "/")
        files += [f for f in index.files if f.endswith(".md") and (f == rel or f.startswith(rel.rstrip("/") + "/"))
                  and not any(s in "/" + f for s in mdlinks.EXCLUDE_SUBSTR)]
    changed, skipped = [], []
    for f in sorted(set(files)):
        old = index.read(f)
        new, notes = mdlinks.convert_text(index, f, old, math=not a.no_math)
        skipped += notes
        if new != old:
            changed.append(f)
            if not a.check:
                with open(os.path.join(root, f), "w", encoding="utf-8", newline="") as fh:
                    fh.write(new)
    verb = "da cambiare" if a.check else "cambiati"
    print(f"File {verb}: {len(changed)} su {len(set(files))}")
    for f in changed:
        print("  " + f)
    if skipped:
        print(f"\nLink lasciati come erano: {len(skipped)}")
        for src, raw, why in skipped:
            print(f"  {src}: {raw}  -> {why}")
    return 1 if (a.check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
