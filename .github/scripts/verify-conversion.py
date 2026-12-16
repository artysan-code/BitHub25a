#!/usr/bin/env python3
"""Confronta lo stato di una cartella con una revisione git precedente alla conversione dei link.

Controlla, per ogni nota sotto PATH:
  1. l'insieme dei link risolti (sorgente, target, frammento) è identico (multiinsieme, non solo il conto);
  2. nessun `[[` rimasto fuori da codice e formule (esclusi i link non risolvibili, elencati);
  3. tolti i link e le righe vuote, il testo è identico a quello della revisione;
  4. fence e `$` bilanciati (`$` fuori dai link invariati, fence e `$$` in numero pari).

Uso: python3 .github/scripts/verify-conversion.py REV PATH   # exit 1 se qualcosa non torna
"""
import importlib.util
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mdlinks  # noqa: E402

spec = importlib.util.spec_from_file_location("check_links", os.path.join(HERE, "check-links.py"))
check_links = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_links)


def git_show(rev, rel):
    return subprocess.run(["git", "show", f"{rev}:{rel}"], check=True, capture_output=True, text=True,
                          encoding="utf-8").stdout


def main():
    rev, path = sys.argv[1], sys.argv[2]
    root = os.path.abspath(".")
    new = mdlinks.Index(root)
    old = mdlinks.Index(root)
    sources = check_links.collect(new, [path])
    for s in sources:
        old._text[s] = git_show(rev, s)
    rows_old, broken_old = check_links.scan(old, sources)
    rows_new, broken_new = check_links.scan(new, sources)
    errors = []
    if rows_old != rows_new:
        a, b = set(rows_old), set(rows_new)
        errors.append(f"link risolti diversi: {len(rows_old)} prima, {len(rows_new)} dopo; "
                      f"solo prima {sorted(a - b)[:3]}, solo dopo {sorted(b - a)[:3]}")
    left = 0
    for s in sources:
        o, n = old._text[s], new.read(s)
        if mdlinks.strip_for_compare(o) != mdlinks.strip_for_compare(n):
            errors.append(f"testo cambiato oltre ai link: {s}")
        lines = mdlinks.split_lines(n)
        kinds, _ = mdlinks.classify(lines)
        for ln, (line, k) in enumerate(zip(lines, kinds)):
            if k == "text" and "[[" in mdlinks.mask_inline(line):
                left += 1
                print(f"  [[ rimasto {s}:{ln + 1}: {line.strip()[:100]}")
        fences = sum(1 for l in lines if mdlinks.FENCE_RE.match(l))
        ko, _ = mdlinks.classify(mdlinks.split_lines(o))
        # i `$` dentro i link spariscono (negli URL le formule dei heading sono codificate): si contano fuori dai link
        so, sn = mdlinks.strip_for_compare(o), mdlinks.strip_for_compare(n)
        if so.count("$") != sn.count("$") or sn.count("$") % 2:
            errors.append(f"`$` fuori dai link cambiati o dispari: {s}")
        if n.count("$") % 2:
            errors.append(f"`$` dispari nel file: {s}")
        dd = sum(l.count("$$") for l, k in zip(lines, kinds) if k != "code")
        if dd % 2:
            errors.append(f"`$$` dispari: {s}")
        if fences % 2:
            errors.append(f"fence dispari: {s}")
        if fences != sum(1 for l in mdlinks.split_lines(o) if mdlinks.FENCE_RE.match(l)):
            errors.append(f"fence cambiati: {s}")
    print(f"note: {len(sources)}; link risolti prima/dopo: {len(rows_old)}/{len(rows_new)}; "
          f"rotti prima/dopo: {len(broken_old)}/{len(broken_new)}; `[[` residui fuori da codice/formule: {left}")
    for e in errors:
        print("ERRORE: " + e)
    print("OK" if not errors else f"{len(errors)} errori")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
