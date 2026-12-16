# BitHub25a - Appunti Universitari
[![Licenza: CC BY-NC-SA 4.0](https://img.shields.io/badge/Licenza-CC%20BY--NC--SA%204.0-lightgrey.svg)](LICENSE)
Repository di condivisione appunti del Corso di Laurea in Informatica - Università degli Studi di Roma Tor Vergata.

Mantenuta da [Artysan](https://github.com/artysan-code) (Samuel Tagliacozzo), [Cromocon](https://github.com/Cromocon) (Marius Craciun). Contiene appunti personali e contributi di altri studenti.
## Disclaimer
Gli appunti sono forniti "così come sono" senza garanzie di correttezza o completezza. Non mi assumo responsabilità per eventuali errori o imprecisioni. L'affidabilità del materiale è soggettiva e varia tra i diversi contributori.

---
## Indice Corsi
### Primo Anno
- [Analisi Matematica](Corsi/Primo%20Anno/Analisi%20Matematica/README.md)
- [Architettura dei Sistemi di Elaborazione](Corsi/Primo%20Anno/Architettura%20dei%20Sistemi%20di%20Elaborazione/README.md)
- [Geometria ed Algebra](Corsi/Primo%20Anno/Geometria%20ed%20Algebra/README.md)
- [Logica e Reti Logiche](Corsi/Primo%20Anno/Logica%20e%20Reti%20Logiche/README.md)
- [Matematica Discreta](Corsi/Primo%20Anno/Matematica%20Discreta/README.md)
- [Programmazione dei Calcolatori con Laboratorio](Corsi/Primo%20Anno/Programmazione%20dei%20Calcolatori%20con%20Laboratorio/README.md)
### Secondo Anno
- [Algoritmi e Strutture Dati](Corsi/Secondo%20Anno/Algoritmi%20e%20Strutture%20Dati/README.md)
- [Basi di Dati e di Conoscenza](Corsi/Secondo%20Anno/Basi%20di%20Dati%20e%20di%20Conoscenza/README.md)
- [Calcolo delle Probabilità e Statistica](Corsi/Secondo%20Anno/Calcolo%20delle%20Probabilità%20e%20Statistica/README.md)
- [Fondamenti di Informatica](Corsi/Secondo%20Anno/Fondamenti%20di%20Informatica/README.md)
- [Linguaggi e Metodologie di Programmazione](Corsi/Secondo%20Anno/Linguaggi%20e%20Metodologie%20di%20Programmazione/README.md)
- [Ricerca Operativa](Corsi/Secondo%20Anno/Ricerca%20Operativa/README.md)
- [Sistemi Operativi e Reti](Corsi/Secondo%20Anno/Sistemi%20Operativi%20e%20Reti/README.md)
### Terzo Anno
- [Algoritmi per i Big Data](Corsi/Terzo%20Anno/Algoritmi%20per%20i%20Big%20Data/README.md)
- [Calcolo Numerico](Corsi/Terzo%20Anno/Calcolo%20Numerico/README.md)
- [Fisica](Corsi/Terzo%20Anno/Fisica/README.md)
- [Ingegneria del Software](Corsi/Terzo%20Anno/Ingegneria%20del%20Software/README.md)
- [Intelligenza Artificiale](Corsi/Terzo%20Anno/Intelligenza%20Artificiale/README.md)
- [Programmazione Java per Dispositivi Mobili](Corsi/Terzo%20Anno/Programmazione%20Java%20per%20Dispositivi%20Mobili/README.md)
- [Programmazione Web](Corsi/Terzo%20Anno/Programmazione%20Web/README.md)

---
## Come usare questa repository
La repo è un **vault [Obsidian](https://obsidian.md/)**: Markdown con link relativi, formule LaTeX, callout e pseudocodici. Le note sono file di testo normali: si leggono anche senza Obsidian.

**Senza Obsidian.** Sfoglia i `.md` direttamente su GitHub, a partire dall'indice qui sopra: i link tra note, le immagini e i PDF funzionano perché sono Markdown relativo. Le formule si vedono anche su GitHub; i callout più particolari e gli pseudocodici (blocchi ` ```pseudo `) restano testo leggibile ma senza la resa grafica di Obsidian. Con qualunque editor basta aprire la cartella `Corsi/`. Un elenco leggibile da programmi di tutti i corsi, note, esercizi, tracce e slide è in [`indice.json`](indice.json).

**Con Obsidian**, per leggerla al meglio:
1. Clona la repo e aprila come vault: *File → Open vault → Open folder as vault*.
2. In *Settings → Files and links* disattiva **Use `[[Wikilinks]]`** e imposta **New link format** su *Relative path to file*.
3. Installa i **community plugin** necessari (*Settings → Community plugins → Browse*). La configurazione di Obsidian (`.obsidian/`) non è versionata: tema e impostazioni restano personali.

La repo pesa circa 730 MB, quasi tutti PDF dei docenti: per leggere solo qualche corso si può fare un clone parziale (vedi [CONTRIBUTING.md](CONTRIBUTING.md#lavorare-sulla-repo-con-strumenti-automatici)).
### Plugin necessari
- **LaTeX Suite** (`obsidian-latex-suite`) — scrittura e resa di formule LaTeX.
- **Pseudocode** (`pseudocode-in-obs`) — resa degli pseudocodici in blocchi ` ```pseudo ` (stile LaTeX *algorithmic*); usato ad es. negli appunti di *Algoritmi e Strutture Dati*.

---
## Contribuire
Pull request e segnalazioni tramite Issues sono benvenute; ogni contributo è revisionato prima dell'accettazione. Leggi **[CONTRIBUTING.md](CONTRIBUTING.md)** per setup, struttura, nomi dei file, scheda dei corsi, controlli automatici e convenzioni di commit.

---
## Licenza
Gli **appunti** (testi, note ed esercizi rielaborati) sono distribuiti sotto **[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](LICENSE)**: puoi condividerli e rielaborarli **citando gli autori** e **senza scopi commerciali** — la rivendita è vietata — e le opere derivate vanno rilasciate con la **stessa licenza**.

Il **materiale didattico dei docenti** (slide, esercitazioni e PDF in `Materiale Didattico/`) resta dei rispettivi proprietari e **non** è coperto da questa licenza.