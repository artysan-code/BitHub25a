#!/usr/bin/env python3
"""Genera `indice.json` nella radice: l'elenco dei corsi con schede, note, esercizi, tracce e slide.

Il file è deterministico (ordinato, senza date) e serve a chi legge la repo con programmi
o strumenti automatici senza scorrere le cartelle. Non va modificato a mano.

Uso (dalla radice della repo):
  python3 .github/scripts/build-index.py            # riscrive indice.json
  python3 .github/scripts/build-index.py --check    # exit 1 se indice.json non è aggiornato
"""
import argparse
import json
import os
import re
import subprocess
import sys

OUT = "indice.json"
PAPER_RE = re.compile(r"^scritto-(\d{4}-\d{2}-\d{2})(?:-(mod\d))?-(testo-e-soluzione|testo|soluzione)\.pdf$")


def list_files(root):
    """Percorsi relativi sotto Corsi/: quelli tracciati da git, altrimenti la visita del disco."""
    try:
        out = subprocess.run(["git", "-C", root, "-c", "core.quotepath=off", "ls-files", "-z", "--", "Corsi"],
                             capture_output=True, text=True, check=True).stdout
        files = [f for f in out.split("\0") if f]
        if files:
            return sorted(f for f in files if os.path.isfile(os.path.join(root, f)))
    except (OSError, subprocess.CalledProcessError):
        pass
    files = []
    for dp, dns, fns in os.walk(os.path.join(root, "Corsi")):
        dns[:] = [d for d in dns if not d.startswith(".")]
        files += [os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/") for f in fns]
    return sorted(files)


def split_front(text):
    """-> (campi del frontmatter, corpo). Legge solo `chiave: valore` e liste `- voce`."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        return {}, text
    front, body = text[4:end], text[end + 4:].lstrip("\n")
    fields, key = {}, None
    for line in front.splitlines():
        m = re.match(r"^([\w-]+):\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if val == "[]":
                fields[key] = []
            elif val == "":
                fields[key] = None
            else:
                fields[key] = unquote(val)
        elif key and re.match(r"^\s+-\s+", line):
            if not isinstance(fields.get(key), list):
                fields[key] = []
            fields[key].append(unquote(re.sub(r"^\s+-\s+", "", line).strip()))
    return fields, body


def unquote(v):
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def to_int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return v


def note_entry(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        _, body = split_front(fh.read())
    m = re.search(r"^#[ \t]+(.+?)[ \t]*$", body, re.M)
    stem = os.path.basename(rel)[:-3]
    return {"path": rel, "title": m.group(1) if m else stem, "words": len(body.split())}


def build(root):
    files = list_files(root)
    courses = []
    for rel in files:
        parts = rel.split("/")
        if len(parts) != 4 or parts[3] != "README.md":
            continue
        base = "/".join(parts[:3])
        with open(os.path.join(root, rel), encoding="utf-8") as fh:
            card, _ = split_front(fh.read())
        c = {
            "path": base,
            "nome": card.get("materia") or parts[2],
            "anno": to_int(card.get("anno")),
            "docenti": card.get("docenti") or [],
            "cfu": to_int(card.get("cfu")),
            "aa": card.get("aa") or "",
            "stato": card.get("stato") or "",
            "appunti": [], "esercizi": [], "tracce": [], "slide": [],
        }
        for f in files:
            if not f.startswith(base + "/") or f == rel:
                continue
            sub = f[len(base) + 1:].split("/")
            name = sub[-1]
            if f.endswith(".md") and sub[0] == "Appunti":
                c["appunti"].append(note_entry(root, f))
            elif f.endswith(".md") and sub[0] == "Esercizi":
                c["esercizi"].append(note_entry(root, f))
            elif f.endswith(".pdf"):
                m = PAPER_RE.match(name)
                if m:
                    c["tracce"].append({"path": f, "date": m.group(1), "modulo": m.group(2) or "", "tipo": m.group(3)})
                elif "Slide" in sub[:-1]:
                    c["slide"].append({"path": f, "bytes": os.path.getsize(os.path.join(root, f))})
        c["tracce"].sort(key=lambda t: (t["date"], t["modulo"], t["tipo"], t["path"]))
        courses.append(c)
    courses.sort(key=lambda c: c["path"])
    return {"corsi": courses}


def render(data):
    return json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="exit 1 se indice.json non è aggiornato")
    ap.add_argument("--root", default=os.getcwd(), help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    text = render(build(a.root))
    path = os.path.join(a.root, OUT)
    if a.check:
        try:
            with open(path, encoding="utf-8") as fh:
                current = fh.read()
        except OSError:
            current = None
        if current != text:
            print(f"{OUT} non è aggiornato: python3 .github/scripts/build-index.py", file=sys.stderr)
            return 1
        print(f"OK: {OUT} aggiornato.")
        return 0
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"{OUT}: {len(text.splitlines())} righe.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
