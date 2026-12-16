"""Test di mdlinks (conversione e verifica dei link). Esecuzione:
  python3 -m unittest discover -s .github/scripts -p 'test_*.py'
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mdlinks  # noqa: E402

SRC = "Corsi/A/Appunti/Modulo I/01 - Fonte.md"
FILES = {
    SRC: "",
    "Corsi/A/Appunti/Modulo I/02 - Notazioni (Asintotiche).md":
        "# 1. Introduzione\n\n## Perché è così: sì\n\n### L'ordine $O(n)$ e *forza*\n\nUn blocco. ^b1\n\n$$x$$ ^b2\n\n## Teorema (Master)\n",
    "Corsi/A/Appunti/Modulo I/assets/uf_esempio_uno.png": "",
    "Corsi/A/Materiale/slide.pdf": "",
    "Corsi/A/Esercizi/Esercizi 02.md": "# Primo esercizio\n",
}


def make_index(src_text="", extra=None):
    files = dict(FILES)
    files[SRC] = src_text
    files.update(extra or {})
    idx = mdlinks.Index("/nonexistent", files=list(files))
    idx._text = dict(files)
    return idx


def conv(text, **kw):
    idx = make_index(text)
    return mdlinks.convert_text(idx, SRC, text, **kw)[0]


NOTE2 = "../Modulo%20I/02%20-%20Notazioni%20%28Asintotiche%29.md"
N2 = "02%20-%20Notazioni%20%28Asintotiche%29.md"


class LinkConversion(unittest.TestCase):
    def test_plain_and_alias(self):
        self.assertEqual(conv("[[02 - Notazioni (Asintotiche)]]"), f"[02 - Notazioni (Asintotiche)]({N2})")
        self.assertEqual(conv("[[02 - Notazioni (Asintotiche)|le notazioni]]"), f"[le notazioni]({N2})")

    def test_heading_accents_colon_parentheses(self):
        self.assertEqual(conv("[[02 - Notazioni (Asintotiche)#Perché è così sì|x]]"),
                         f"[x]({N2}#Perch%C3%A9%20%C3%A8%20cos%C3%AC%20s%C3%AC)")
        self.assertEqual(conv("[[02 - Notazioni (Asintotiche)#Teorema (Master)|T]]"), f"[T]({N2}#Teorema%20%28Master%29)")

    def test_heading_with_math_and_emphasis(self):
        out = conv("[[02 - Notazioni (Asintotiche)#L'ordine O(n) e forza|ord]]")
        self.assertEqual(out, f"[ord]({N2}#L%27ordine%20O%28n%29%20e%20%2Aforza%2A)")

    def test_alias_with_math_and_emphasis(self):
        out = conv("[[02 - Notazioni (Asintotiche)#Teorema (Master)|il bound $O(m+n\\log n)$ e *forza*]]")
        self.assertEqual(out, f"[il bound $O(m+n\\log n)$ e *forza*]({N2}#Teorema%20%28Master%29)")

    def test_math_with_pipe_in_alias(self):
        out = conv("[[02 - Notazioni (Asintotiche)|$|x|$ ok]]")
        self.assertEqual(out, f"[$|x|$ ok]({N2})")

    def test_block_ref_and_same_note_heading(self):
        self.assertEqual(conv("[[02 - Notazioni (Asintotiche)#^b1|blocco]]"), f"[blocco]({N2}#^b1)")
        idx = make_index("# Titolo uno\n\n[[#Titolo uno]] e [[#Titolo uno|qui]]\n")
        out = mdlinks.convert_text(idx, SRC, idx._text[SRC])[0]
        self.assertIn("[Titolo uno](#Titolo%20uno) e [qui](#Titolo%20uno)", out)

    def test_pdf_with_page_and_other_folder(self):
        self.assertEqual(conv("[[slide.pdf#page=7|pp. 7-25]]"), "[pp. 7-25](../../Materiale/slide.pdf#page=7)")
        self.assertEqual(conv("[[slide.pdf|slide]]"), "[slide](../../Materiale/slide.pdf)")

    def test_table_escaped_pipe(self):
        out = conv("| a | b |\n|---|---|\n| [[02 - Notazioni (Asintotiche)#Teorema (Master)\\|T]] | x |")
        self.assertIn(f"| [T]({N2}#Teorema%20%28Master%29) | x |", out)

    def test_callout_and_nested_list_keep_prefix(self):
        text = "> [!quote] Def\n> vedi [[02 - Notazioni (Asintotiche)|nota]]\n\n- uno\n  - due [[Esercizi 02#Primo esercizio|es]]\n"
        out = conv(text)
        self.assertIn(f"> vedi [nota]({N2})", out)
        self.assertIn("  - due [es](../../Esercizi/Esercizi%2002.md#Primo%20esercizio)", out)
        self.assertTrue(out.startswith("> [!quote] Def\n"))

    def test_code_fence_inline_code_and_math_untouched(self):
        text = ("```pseudo\n\\State $M \\gets [[1,1],\n  [1,0]]$ [[Esercizi 02]]\n```\n"
                "Codice `[[Esercizi 02]]` e formula $A=[[1,0],[0,1]]$ e $$[[1,2]]$$ poi [[Esercizi 02]]\n"
                "$$\nM=[[1,1],[1,0]]\n$$\n")
        out = conv(text)
        self.assertIn("```pseudo\n\\State $M \\gets [[1,1],\n  [1,0]]$ [[Esercizi 02]]\n```", out)
        self.assertIn("`[[Esercizi 02]]`", out)
        self.assertIn("$A=[[1,0],[0,1]]$", out)
        self.assertIn("$$[[1,2]]$$", out)
        self.assertIn("poi [Esercizi 02](../../Esercizi/Esercizi%2002.md)", out)
        self.assertIn("M=[[1,1],[1,0]]", out)

    def test_unresolvable_left_alone(self):
        text = "[[Non esiste]] e [[02 - Notazioni (Asintotiche)#Heading inventato]] e [[Piano Sessione]]"
        idx = make_index(text)
        out, notes = mdlinks.convert_text(idx, SRC, text)
        self.assertEqual(out, text)
        self.assertEqual(sorted(n[2] for n in notes), ["bad-fragment", "missing", "personal"])

    def test_default_text_with_heading(self):
        out = conv("[[02 - Notazioni (Asintotiche)#Teorema (Master)]]")
        self.assertEqual(out, f"[02 - Notazioni (Asintotiche) > Teorema (Master)]({N2}#Teorema%20%28Master%29)")

    def test_idempotent(self):
        text = ("[[02 - Notazioni (Asintotiche)#Teorema (Master)|T]]\n![[uf_esempio_uno.png|300]]\n"
                "$$a$$\ntesto\n> $$b$$\n> testo\n")
        once = conv(text)
        self.assertEqual(conv(once), once)
        self.assertNotIn("[[", once)


class Images(unittest.TestCase):
    def test_image_name_description(self):
        self.assertEqual(conv("![[uf_esempio_uno.png]]"), "![uf esempio uno](assets/uf_esempio_uno.png)")

    def test_image_width_kept(self):
        self.assertEqual(conv("![[uf_esempio_uno.png|400]]"), "![uf esempio uno|400](assets/uf_esempio_uno.png)")
        self.assertEqual(conv("| ![[uf_esempio_uno.png\\|400]] |"), "| ![uf esempio uno\\|400](assets/uf_esempio_uno.png) |")

    def test_image_caption_from_italic_line(self):
        out = conv("![[uf_esempio_uno.png]]\n*Stato finale con $x$ e `y`.*\n")
        self.assertTrue(out.startswith("![Stato finale con x e y.](assets/uf_esempio_uno.png)\n*Stato"))

    def test_image_not_italic_next_line_uses_name(self):
        out = conv("![[uf_esempio_uno.png]]\nTesto normale.\n")
        self.assertTrue(out.startswith("![uf esempio uno]("))

    def test_non_image_embed_left_alone(self):
        self.assertEqual(conv("![[slide.pdf#page=2]]"), "![[slide.pdf#page=2]]")


class DisplayMath(unittest.TestCase):
    def test_single_line_gets_blank_lines(self):
        self.assertEqual(conv("testo\n$$x^2$$\ndopo\n"), "testo\n\n$$x^2$$\n\ndopo\n")

    def test_multiline_block(self):
        self.assertEqual(conv("testo\n$$\na\nb\n$$\ndopo"), "testo\n\n$$\na\nb\n$$\n\ndopo")

    def test_already_fine_unchanged(self):
        text = "testo\n\n$$x$$\n\ndopo\n"
        self.assertEqual(conv(text), text)

    def test_inside_callout_uses_quote_blank(self):
        self.assertEqual(conv("> [!quote] T\n> testo\n> $$x$$\n> dopo\n"),
                         "> [!quote] T\n> testo\n>\n> $$x$$\n>\n> dopo\n")

    def test_nested_list_indent_kept(self):
        out = conv("- voce\n  $$x$$\n  - altra\n")
        self.assertEqual(out, "- voce\n\n  $$x$$\n\n  - altra\n")

    def test_inline_display_and_block_id_not_split(self):
        text = "Vale $$x$$ davvero\n$$y$$ ^id\nfine\n"
        self.assertEqual(conv(text), text)

    def test_callout_followed_by_plain_line_not_closed(self):
        text = "> $$x$$\nlazy\n"
        self.assertEqual(conv(text), text)

    def test_start_of_file_and_frontmatter(self):
        self.assertEqual(conv("$$x$$\nfine"), "$$x$$\n\nfine")
        self.assertEqual(conv("---\na: 1\n---\n$$x$$\n"), "---\na: 1\n---\n$$x$$\n")

    def test_consecutive_blocks(self):
        self.assertEqual(conv("a\n$$x$$\n$$y$$\nb"), "a\n\n$$x$$\n\n$$y$$\n\nb")


class Checker(unittest.TestCase):
    def test_markdown_links_and_images_resolve(self):
        text = (f"[a]({N2}#Teorema%20%28Master%29) ![i](assets/uf_esempio_uno.png) [s](../../Materiale/slide.pdf#page=3) "
                "[rotto](nulla.md) [ext](https://x.org/a(b)) [h](#Titolo%20uno)\n# Titolo uno\n")
        idx = make_index(text)
        lines = mdlinks.split_lines(text)
        kinds, _ = mdlinks.classify(lines)
        res = [(t.url, mdlinks.resolve_token(idx, SRC, t)[2]) for t in mdlinks.iter_tokens(lines, kinds)]
        states = {u.split("#")[0][-12:]: s for u, s in res}
        self.assertEqual([s for _, s in res], ["ok", "ok", "ok", "missing", "external", "ok"])

    def test_wikilink_and_markdown_give_same_resolution(self):
        t1 = "[[02 - Notazioni (Asintotiche)#Perché è così sì|x]]"
        t2 = conv(t1)
        idx1, idx2 = make_index(t1), make_index(t2)
        def res(idx, text):
            lines = mdlinks.split_lines(text)
            kinds, _ = mdlinks.classify(lines)
            return [mdlinks.resolve_token(idx, SRC, t)[:2] for t in mdlinks.iter_tokens(lines, kinds)]
        self.assertEqual(res(idx1, t1), res(idx2, t2))
        self.assertEqual(len(res(idx1, t1)), 1)

    def test_strip_for_compare(self):
        a = "testo [[02 - Notazioni (Asintotiche)|x]] fine\n$$x$$\ndopo"
        b = conv(a)
        self.assertNotEqual(a, b)
        self.assertEqual(mdlinks.strip_for_compare(a), mdlinks.strip_for_compare(b))


class ObsidianEncodingTest(unittest.TestCase):
    """Obsidian usa decodeURI: i caratteri riservati percent-encoded non si aprono."""

    def test_reserved_characters_stay_plain(self):
        url = mdlinks.quote("Tempo: O(n), 0/1 + $x$ = a?", safe=mdlinks.URL_SAFE)
        for code in ("%3A", "%2C", "%2F", "%2B", "%24", "%3D", "%3F"):
            self.assertNotIn(code, url)
        self.assertIn("%28n%29", url)

    def test_no_dollar_in_heading_url(self):
        self.assertEqual(mdlinks.heading_for_url("Uniforme: $+1$ su ogni"), "Uniforme 1 su ogni")
        self.assertEqual(mdlinks.norm_heading("Uniforme: $+1$ su ogni"),
                         mdlinks.norm_heading("Uniforme 1 su ogni"))


if __name__ == "__main__":
    unittest.main()
