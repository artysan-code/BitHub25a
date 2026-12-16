## Descrizione
<!-- Cosa cambia con questa PR? Indica corso/i e file principali toccati. -->
## Tipo di contributo
- [ ] Nuovi appunti / lezione
- [ ] Correzione errori (typo, contenuto sbagliato, link rotto)
- [ ] Aggiunta materiale didattico (slide, esercizi)
- [ ] Nuovo corso
- [ ] Modifica trasversale (CI, config Obsidian, docs)
## Checklist
- [ ] Ho rispettato lo stile del corso su cui ho lavorato (non ho imposto una struttura estranea).
- [ ] Le immagini nuove stanno in `Appunti/assets/` del corso di riferimento.
- [ ] I link sono Markdown relativi (niente wikilink) e funzionano: `python3 .github/scripts/check-links.py --strict` e `python3 .github/scripts/convert-links.py --check Corsi Hackathons` passano.
- [ ] Se ho aggiunto o rinominato note, esercizi, tracce o slide, ho rigenerato `indice.json` (`python3 .github/scripts/build-index.py`).
- [ ] I nomi seguono le convenzioni (`NN - Titolo.md`, `NN - Titolo (Esercizi).md`, `scritto-AAAA-MM-GG-testo.pdf`) e la scheda del corso ha `aa` e `stato`.
- [ ] Non ho committato file di stato Obsidian personali (`workspace.json`, `data.json`, ecc.).
- [ ] Il frontmatter YAML è coerente con le altre note del corso.
## Note per i reviewer
<!-- Opzionale: decisioni particolari, dubbi, parti da rivedere con attenzione. -->
