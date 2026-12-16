"""Libreria condivisa da check-links.py e convert-links.py.

Legge le note come le legge Obsidian (wikilink, embed, link Markdown, immagini, PDF) senza toccare
codice, formule e frontmatter, e converte i wikilink in link Markdown relativi.
Solo libreria standard.
"""
import os
import re
from fnmatch import fnmatch
from urllib.parse import quote, unquote

# Obsidian decodifica i link con decodeURI, che NON decodifica questi caratteri:
# scritti come %3A, %2C, %24... il link in Obsidian non si apre. Restano in chiaro.
URL_SAFE = "-._~;,/:@&=+$?"

SCAN_DIRS = ("Corsi", "Hackathons")
EXCLUDE_SUBSTR = ("/.obsidian/", "/.github/", "/.trash/", "/node_modules/", "/graphify-out/")
IMG_EXT = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".bmp")
# Note personali volutamente non versionate (.gitignore): i link che le citano sono intenzionali.
PERSONAL_NOTE_GLOBS = ("piano *", "situazione universitaria")

PREFIX_RE = re.compile(r"^[ \t>]*")
FENCE_RE = re.compile(r"^[ \t>]*(`{3,}|~{3,})(.*)$")
HEADING_RE = re.compile(r"^#{1,6}[ \t]+(.*?)[ \t]*$")
BLOCK_RE = re.compile(r"(?:^|\s)\^([\w-]+)\s*$")
WIKI_RE = re.compile(r"(!?)\[\[([^\[\]]+?)\]\]")
MDLINK_RE = re.compile(r'(!?)\[([^\[\]]*)\]\(<?([^()\s<>]*(?:\([^()\s]*\)[^()\s]*)*)>?(?:\s+"[^"]*")?\)')
SIZE_RE = re.compile(r"^\d+(x\d+)?$")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
ITALIC_LINE_RE = re.compile(r"^[ \t>]*(?:\*(?!\*)([^*].*?)\*|_(?!_)([^_].*?)_)[ \t]*$")


# ---------------------------------------------------------------- classificazione righe

def split_lines(text):
    return text.split("\n")


def classify(lines):
    """Per ogni riga: 'front' (frontmatter), 'code' (fence), 'math' (blocco $$ multiriga o su una riga,
    con id di blocco), 'text'. Ritorna (kinds, blocks) con blocks = {start: (end, convertible)}."""
    kinds = ["text"] * len(lines)
    blocks = {}
    i = 0
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() in ("---", "..."):
                for k in range(0, j + 1):
                    kinds[k] = "front"
                i = j + 1
                break
    fence = None
    while i < len(lines):
        line = lines[i]
        if fence:
            kinds[i] = "code"
            m = FENCE_RE.match(line)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
                fence = None
            i += 1
            continue
        m = FENCE_RE.match(line)
        if m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
            fence = m.group(1)
            kinds[i] = "code"
            i += 1
            continue
        rest = line[PREFIX_RE.match(line).end():]
        if rest.startswith("$$"):
            if rest.count("$$") >= 2:
                end = i
                tail = rest[rest.rindex("$$") + 2:].strip()
                blocks[i] = (end, not tail)
            else:
                end = None
                for j in range(i + 1, min(len(lines), i + 400)):
                    if "$$" in lines[j]:
                        end = j
                        break
                    if FENCE_RE.match(lines[j]):
                        break
                if end is None:
                    i += 1
                    continue
                last = lines[end]
                tail = last[last.rindex("$$") + 2:].strip()
                blocks[i] = (end, not tail and last.count("$$") == 1)
            for k in range(i, end + 1):
                kinds[k] = "math"
            i = end + 1
            continue
        i += 1
    return kinds, blocks


def mask_inline(line):
    """Stessa lunghezza, con codice inline e formule inline sostituiti da \\x00."""
    out = list(line)
    n = len(line)
    i = 0
    while i < n:
        c = line[i]
        if c == "\\":
            i += 2
            continue
        if c == "`":
            j = i
            while j < n and line[j] == "`":
                j += 1
            run = j - i
            k = j
            end = None
            while k < n:
                if line[k] == "`":
                    l = k
                    while l < n and line[l] == "`":
                        l += 1
                    if l - k == run:
                        end = l
                        break
                    k = l
                else:
                    k += 1
            if end:
                for x in range(i, end):
                    out[x] = "\x00"
                i = end
            else:
                i = j
            continue
        if c == "$":
            if line.startswith("$$", i):
                k = line.find("$$", i + 2)
                if k != -1:
                    for x in range(i, k + 2):
                        out[x] = "\x00"
                    i = k + 2
                    continue
                i += 2
                continue
            if i + 1 < n and line[i + 1] not in " \t$":
                k = i + 1
                end = None
                while k < n:
                    if line[k] == "\\":
                        k += 2
                        continue
                    if line[k] == "$" and line[k - 1] not in " \t" and not (k + 1 < n and line[k + 1].isdigit()):
                        end = k
                        break
                    k += 1
                if end is not None:
                    for x in range(i, end + 1):
                        out[x] = "\x00"
                    i = end + 1
                    continue
        i += 1
    return "".join(out)


# ---------------------------------------------------------------- indice del vault

def norm_heading(text):
    """Come Obsidian: la punteggiatura vale uno spazio, gli spazi si riducono."""
    text = re.sub(r"""[!"#$%&()*+,.:;<=>?@^`{|}~/\[\]\\]""", " ", text)
    return re.sub(r"\s+", " ", text).strip().lower()


class Index:
    def __init__(self, root, files=None):
        self.root = root
        self.files = []
        if files is None:
            for base in SCAN_DIRS:
                for dp, dns, fns in os.walk(os.path.join(root, base)):
                    dns[:] = [d for d in dns if d not in (".obsidian", ".trash", "node_modules", "graphify-out")]
                    for fn in fns:
                        rel = os.path.relpath(os.path.join(dp, fn), root).replace(os.sep, "/")
                        self.files.append(rel)
        else:
            self.files = list(files)
        self.fileset = set(self.files)
        self.by_name = {}
        for f in self.files:
            self.by_name.setdefault(os.path.basename(f).lower(), []).append(f)
        self._info = {}
        self._text = {}

    def read(self, rel):
        if rel not in self._text:
            with open(os.path.join(self.root, rel), encoding="utf-8") as fh:
                self._text[rel] = fh.read()
        return self._text[rel]

    def info(self, rel):
        """(headings grezzi, id di blocco) di una nota, fuori da codice e frontmatter."""
        if rel not in self._info:
            hs, bs = [], set()
            if rel.endswith(".md"):
                lines = split_lines(self.read(rel))
                kinds, _ = classify(lines)
                for line, k in zip(lines, kinds):
                    if k in ("code", "front"):
                        continue
                    m = HEADING_RE.match(line) if k == "text" else None
                    if m:
                        hs.append(re.sub(r"[ \t]+#+$", "", m.group(1)))
                    b = BLOCK_RE.search(line)
                    if b:
                        bs.add(b.group(1))
            self._info[rel] = (hs, bs)
        return self._info[rel]

    def _pick(self, cands, source):
        if len(cands) == 1:
            return cands[0], "ok"
        sdir = os.path.dirname(source)
        same = [c for c in cands if os.path.dirname(c) == sdir]
        if len(same) == 1:
            return same[0], "ok"

        def common(c):
            a, b = os.path.dirname(c).split("/"), sdir.split("/")
            n = 0
            for x, y in zip(a, b):
                if x != y:
                    break
                n += 1
            return n
        best = max(common(c) for c in cands)
        top = [c for c in cands if common(c) == best]
        if len(top) == 1:
            return top[0], "ok"
        return None, "ambiguous"

    def resolve(self, source, target):
        """Come Obsidian: nome, nome senza estensione o percorso (anche parziale). -> (path, stato)."""
        t = target.strip().lower()
        if not t:
            return source, "ok"
        cands = []
        for name in (t, t + ".md"):
            if "/" in name:
                cands = [f for f in self.files if f.lower() == name or f.lower().endswith("/" + name)]
            else:
                cands = self.by_name.get(name, [])
            if cands:
                break
        if not cands:
            if any(fnmatch(t, g) for g in PERSONAL_NOTE_GLOBS):
                return None, "personal"
            return None, "missing"
        return self._pick(cands, source)

    def resolve_fragment(self, path, frag):
        """-> (frammento canonico, ok). Heading: il testo esatto scritto nel target; blocco/pagina invariati."""
        if not frag:
            return "", True
        if frag.startswith("^"):
            return frag, frag[1:] in self.info(path)[1]
        if not path.endswith(".md"):
            return frag, True
        hs = self.info(path)[0]
        out, ok = [], True
        for level in frag.split("#"):
            want = norm_heading(level)
            hit = next((h for h in hs if norm_heading(h) == want), None)
            if hit is None:
                ok = False
                hit = level
            out.append(hit)
        return "#".join(out), ok


# ---------------------------------------------------------------- estrazione link

class Token:
    __slots__ = ("line", "start", "end", "kind", "embed", "target", "frag", "alias", "esc", "raw", "url")


def split_wiki(inner, masked_inner):
    """-> (target, frag, alias|None, pipe_escaped)."""
    p = masked_inner.find("|")
    esc = False
    if p == -1:
        head, alias = inner, None
    else:
        esc = p > 0 and inner[p - 1] == "\\"
        head = inner[:p - 1] if esc else inner[:p]
        alias = inner[p + 1:]
    if "#" in head:
        target, frag = head.split("#", 1)
    else:
        target, frag = head, ""
    return target.strip(), frag.strip(), alias, esc


def iter_tokens(lines, kinds):
    for ln, (line, k) in enumerate(zip(lines, kinds)):
        if k != "text":
            continue
        masked = mask_inline(line)
        for m in WIKI_RE.finditer(masked):
            t = Token()
            t.line, t.start, t.end = ln, m.start(), m.end()
            t.kind, t.embed = "wiki", bool(m.group(1))
            inner = line[m.start(2):m.end(2)]
            t.target, t.frag, t.alias, t.esc = split_wiki(inner, masked[m.start(2):m.end(2)])
            t.raw, t.url = line[m.start():m.end()], None
            yield t
        for m in MDLINK_RE.finditer(masked):
            t = Token()
            t.line, t.start, t.end = ln, m.start(), m.end()
            t.kind, t.embed = "md", bool(m.group(1))
            t.alias, t.esc = line[m.start(2):m.end(2)], False
            t.url = line[m.start(3):m.end(3)]
            t.target = t.frag = None
            t.raw = line[m.start():m.end()]
            yield t


def md_target(source, url):
    """URL di un link Markdown -> (percorso nel vault | None se esterno, frammento)."""
    if SCHEME_RE.match(url):
        return None, ""
    path, _, frag = url.partition("#")
    path = unquote(path)
    frag = "#".join(unquote(p) for p in frag.split("#")) if frag else ""
    if not path:
        return source, frag
    base = path.lstrip("/") if path.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(source), path))
    return base.replace(os.sep, "/"), frag


def resolve_token(index, source, t):
    """-> (path|None, frag canonico, stato) con stato in ok, missing, ambiguous, personal, bad-fragment."""
    if t.kind == "wiki":
        path, st = index.resolve(source, t.target)
        if path is None:
            return None, t.frag, st
        frag, ok = index.resolve_fragment(path, t.frag)
        return path, frag, ("ok" if ok else "bad-fragment")
    path, frag = md_target(source, t.url)
    if path is None:
        return None, "", "external"
    if path not in index.fileset and not os.path.isdir(os.path.join(index.root, path)):
        return None, frag, "missing"
    cf, ok = index.resolve_fragment(path, frag) if path in index.fileset else (frag, True)
    return path, cf, ("ok" if ok else "bad-fragment")


# ---------------------------------------------------------------- conversione

def enc_path(rel):
    return quote(rel, safe=URL_SAFE)


def enc_frag(frag):
    if not frag:
        return ""
    if frag.startswith("^") or frag.startswith("page="):
        return "#" + frag
    return "#" + "#".join(quote(heading_for_url(h), safe=URL_SAFE) for h in frag.split("#"))


def heading_for_url(text):
    """Toglie dal titolo i caratteri che nei link creano problemi in Obsidian.

    `$` fa leggere il link come formula, `:` come indirizzo web, e gli altri
    non vengono decodificati se scritti in percentuale. Nel confronto dei titoli
    Obsidian tratta la punteggiatura come spazio, quindi il link resta esatto."""
    return re.sub(r"\s+", " ", re.sub(r"[$:;,/?@&=+]", " ", text)).strip()


def readable(name):
    stem = os.path.splitext(os.path.basename(name))[0]
    return re.sub(r"\s+", " ", re.sub(r"[_-]+", " ", stem)).strip()


def clean_alt(text):
    text = re.sub(r"[*`$\[\]]", "", text)
    text = re.sub(r"(?<!\w)_|_(?!\w)", "", text)
    return re.sub(r"\s+", " ", text).strip()


def caption_after(lines, kinds, ln, token):
    """Didascalia: riga in corsivo subito dopo l'immagine (al più una riga vuota in mezzo)."""
    if lines[ln].strip() != token.raw.strip():
        return None
    j = ln + 1
    while j < len(lines) and j <= ln + 2:
        if kinds[j] != "text":
            return None
        if lines[j].strip(" \t>") == "":
            j += 1
            continue
        m = ITALIC_LINE_RE.match(lines[j])
        return clean_alt(m.group(1) or m.group(2)) if m else None
    return None


def convert_token(index, source, lines, kinds, t, notes):
    path, frag, st = resolve_token(index, source, t)
    if st != "ok":
        notes.append((source, t.raw, st))
        return None
    is_img = path.lower().endswith(IMG_EXT)
    if t.embed and not is_img:
        notes.append((source, t.raw, "embed non immagine"))
        return None
    rel = os.path.relpath(path, os.path.dirname(source) or ".").replace(os.sep, "/")
    url = ("" if path == source and frag else enc_path(rel)) + enc_frag(frag)
    bar = "\\|" if t.esc else "|"
    if t.embed:
        alias = t.alias
        size = None
        if alias is not None:
            if SIZE_RE.match(alias.strip()):
                size, alias = alias.strip(), None
        alt = clean_alt(alias) if alias else None
        if not alt:
            alt = caption_after(lines, kinds, t.line, t) or readable(path)
        if size:
            alt = alt + bar + size
        return "![" + alt + "](" + url + ")"
    if t.alias is not None and t.alias.strip():
        text = t.alias.strip()
    elif not t.target and t.frag:
        text = t.frag
    elif t.frag and not t.frag.startswith(("^", "page=")):
        text = t.target + " > " + t.frag.replace("#", " > ")
    else:
        text = t.target
    return "[" + text + "](" + url + ")"


def blank_for(line):
    q = PREFIX_RE.match(line).group(0).count(">")
    return " ".join([">"] * q)


def quote_depth(line):
    return PREFIX_RE.match(line).group(0).count(">")


def is_blank(line):
    return line.strip(" \t>") == ""


def fix_display_math(lines, kinds, blocks):
    """Riga vuota prima e dopo ogni $$...$$ che sta da solo sulle sue righe (nei callout: riga `>`)."""
    out, nk = [], []
    need_after = None
    i = 0
    added = 0
    while i < len(lines):
        line = lines[i]
        if need_after is not None and not is_blank(line) and quote_depth(line) == need_after[0]:
            out.append(need_after[1])
            nk.append("text")
            added += 1
        need_after = None
        if i in blocks:
            end, ok = blocks[i]
            if ok and out and not is_blank(out[-1]) and kinds[i - 1] != "front" \
                    and quote_depth(out[-1]) == quote_depth(line):
                out.append(blank_for(line))
                nk.append("text")
                added += 1
            out.extend(lines[i:end + 1])
            nk.extend(kinds[i:end + 1])
            if ok:
                need_after = (quote_depth(line), blank_for(line))
            i = end + 1
            continue
        out.append(line)
        nk.append(kinds[i])
        i += 1
    return out, added


def convert_text(index, source, text, links=True, math=True):
    """-> (nuovo testo, note) dove note elenca i link lasciati com'erano e il motivo."""
    notes = []
    lines = split_lines(text)
    kinds, blocks = classify(lines)
    if links:
        by_line = {}
        for t in iter_tokens(lines, kinds):
            if t.kind == "wiki":
                by_line.setdefault(t.line, []).append(t)
        for ln, toks in by_line.items():
            line = lines[ln]
            for t in sorted(toks, key=lambda x: -x.start):
                rep = convert_token(index, source, lines, kinds, t, notes)
                if rep is not None:
                    line = line[:t.start] + rep + line[t.end:]
            lines[ln] = line
    if math:
        lines, _ = fix_display_math(lines, kinds, blocks)
    return "\n".join(lines), notes


def strip_for_compare(text):
    """Testo senza link (wikilink, embed, link e immagini Markdown) e senza righe vuote o `>`."""
    lines = split_lines(text)
    kinds, _ = classify(lines)
    out = []
    for ln, (line, k) in enumerate(zip(lines, kinds)):
        if k == "text":
            toks = sorted(iter_tokens([line], ["text"]), key=lambda x: -x.start)
            for t in toks:
                line = line[:t.start] + "\x01" + line[t.end:]
        if line.strip(" \t>") == "" and k == "text":
            continue
        out.append(line)
    return "\n".join(out)
