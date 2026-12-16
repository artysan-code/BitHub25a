# Contribuire a BitHub25a
Grazie per voler contribuire! Questa repository è una raccolta di appunti universitari — ogni contributo aiuta i futuri studenti. Le regole qui sotto servono a mantenere il materiale coerente, leggibile in Obsidian, su GitHub e con qualunque programma, e utilizzabile da un (futuro) sito web.
## Prima di iniziare
1. Clona la repository e apri la cartella come **vault Obsidian** (File → Open vault → Open folder as vault).
2. Installa i **community plugin** elencati (`obsidian-latex-suite`, `pseudocode-in-obs`) da *Settings → Community plugins → Browse*.
3. La cartella `.obsidian/` **non è versionata** (è nel `.gitignore`): tema, plugin e impostazioni del vault sono personali e non vanno mai committati.
4. Imposta i due parametri che fanno scrivere a Obsidian link che funzionano anche fuori da Obsidian (*Settings → Files and links*):
   - **Use `[[Wikilinks]]`**: disattivato;
   - **New link format**: *Relative path to file*.

   Così i link che Obsidian crea quando scrivi `[[` o trascini un file sono link Markdown relativi, validi su GitHub e per gli script.
### Plugin opzionali
Per una migliore esperienza durante la stesura delle note, considera:
- **Dataview** — per generare indici e tabelle dinamiche dalle note.
- **Paste image rename** — per assegnare nomi puliti agli screenshot incollati.

Non sono obbligatori e non devono alterare le note esistenti.
## Struttura della repository
```
Corsi/<Anno>/<Materia>/
├── README.md             ← OBBLIGATORIO, unica fonte info corso (scheda con frontmatter)
├── Appunti/              ← opzionale, note .md dello studente
│   └── assets/           ← immagini usate dalle note dello stesso corso
├── Esercizi/             ← opzionale, esercizi svolti dallo studente
└── Materiale Didattico/  ← opzionale, slide PDF / esercitazioni del docente
```
Gli anni sono `Primo Anno/`, `Secondo Anno/`, `Terzo Anno/`, come nel manifesto del corso di laurea. Nella radice `indice.json` elenca per ogni corso scheda, note, esercizi, tracce e slide: è generato da `.github/scripts/build-index.py` e non si modifica a mano.
### Principi
1. **`README.md` è l'unica fonte d'informazione sul corso.** Niente `Informazioni-Corso.md`, `ARGOMENTI.md`, `GUIDA_STUDIO.md` o simili. Tutto quello che va detto sul corso — esame, docenti, libri, argomenti, metodo di studio, note organizzative — sta nel README.
2. **Contenuto libero negli appunti.** Dentro `Appunti/` ed `Esercizi/` ognuno organizza come vuole (per lezione, per argomento, per libro). Non esistono template per materia. `Materiale Didattico/` segue invece i nomi standard descritti sotto.
3. **Rispetta lo stile del corso** su cui lavori: se un corso ha già un pattern, non inventarne uno nuovo.
### Nomi cartelle canonici
| Scopo | Nome canonico | Mai usare |
|---|---|---|
| Note studente | `Appunti/` | `Lezioni`, `Appunti Corso`, `Riassunti` (a sé) |
| Esercizi | `Esercizi/` | — |
| Materiale docente | `Materiale Didattico/` | `Materiale-Didattico`, `Materiali Didattici` |
| Immagini | `assets/` lowercase dentro la cartella che le usa | `Asset`, `Assets`, `img` |
| Info corso | `README.md` alla radice materia | file separati |

Cartelle extra solo se servono: moduli o capitoli dentro `Appunti/` (`Modulo 12 CFU/`, `Sistemi Operativi/`, `1 - Meccanica Classica/`), `Progetti/` per lavori integrati.
### Dentro `Materiale Didattico/`
Si usano solo le sottocartelle seguenti, create quando arriva il primo file:

| Cartella | Contenuto |
|---|---|
| `Slide/` | slide e dispense delle lezioni |
| `Esercitazioni/` | esercizi ed esercitazioni del docente (eventuale `Problem Set/` dentro) |
| `Esami/` | tracce passate, simulazioni, regole e programma d'esame (eventualmente per anno accademico: `Esami/2024-2025/`); i nomi dei file delle tracce seguono la regola sotto |
| `Libri/` | dispense del docente; mai libri di testo protetti da diritto d'autore: si citano nel README |
| `Esempi/` | codice mostrato dal docente (corsi di programmazione) |
| `Progetto/` | specifiche, linee guida e template del progetto d'esame |
| `Risorse Studenti/` | materiale di altri studenti (appunti scansionati, foto di test) |

- **Niente file sciolti** alla radice di `Materiale Didattico/`: ogni file sta in una delle cartelle sopra.
- **Moduli**: se un corso ha moduli con materiale separato su più tipi, il modulo è un livello sopra (`Modulo I/Slide/`, `Sistemi Operativi/Esempi/`). Se cambia un solo tipo, il modulo è una sottocartella di quel tipo (`Slide/Modulo 12 CFU/`).
- **Niente archivi, binari compilati o dipendenze** (`.zip`, eseguibili, `node_modules/`): si estraggono e si versionano solo i file utili.
- **Niente dati personali di altri** (esiti con matricole, nomi, voti).

**Nomi delle tracce d'esame**: `scritto-AAAA-MM-GG[-modN]-testo.pdf`, con la data dello scritto.
- `-modN` solo se l'esame ha moduli con prove separate (`scritto-2025-02-18-mod1-testo.pdf`).
- Il tipo finisce il nome: `-testo`, `-soluzione` (il file contiene solo la soluzione) o `-testo-e-soluzione` (la traccia porta anche lo schema di soluzione del docente).
- Suffissi come `-incompleta` o `-esonero` solo quando sono veri.
- Se la data non è certa (né nel nome né nel testo del PDF) non si inventa: il file tiene il nome originale e si segnala nella PR.

**Foto di test o appunti altrui** in `Risorse Studenti/`: `test-AAAA-MM-GG-NN.jpeg`, numerate nell'ordine di lettura.
## Come aggiungere contenuti
### Modificare una nota esistente
- Apri la nota in Obsidian, modifica, salva.
- Rispetta lo stile del file: stessi callout (`> [!quote]`, `> [!example]`, ecc.), stessa profondità di heading, stesso uso di grassetto/corsivo.
- Se correggi un errore tecnico, menzionalo nel commit message.
### Creare una nuova nota
**Naming**: `NN - Titolo.md` con zero-padding a due cifre (`01`, `02`, …, `10`, `11`). Serve perché l'ordinamento alfabetico mette `10` prima di `2` senza padding. Spazi e accenti italiani OK.

Gli **esercizi** di una nota di teoria stanno in `Esercizi/` e si chiamano `NN - Titolo (Esercizi).md`, con lo stesso numero e lo stesso titolo della nota di teoria a cui si riferiscono. Il frontmatter dell'esercizio può puntare alla nota con `nota: "[[NN - Titolo]]"`; se il nome non è unico nella repo si scrive il percorso.

Eccezioni ammesse:
- **Nome libero** quando non c'è una sequenza: formulari, riassunti tematici, una nota unica per il corso, esercizi non legati a una nota. Mai `Untitled`: il nome dice cosa c'è dentro.
- **`capitolo.sezione Titolo.md`** (es. `1.1 Insiemi.md`) solo se gli appunti ricalcano i paragrafi del libro di testo e stanno in cartelle-capitolo (vedi Matematica Discreta).
- Una nota inserita dopo in mezzo alla sequenza **non** usa numeri decimali (`17.5 - …`): si rinumera la sequenza e si aggiornano i link con `git mv` e gli script (sezione «Correggere un contributo»).

**Frontmatter**: lo schema delle note è **uguale per tutte le note di una materia**. Quello di riferimento (Programmazione Web, Algoritmi e Strutture Dati):

```yaml
---
tags:
  - <slug-materia>   # es. programmazione-web, algoritmi
  - <argomento>
slide: "<file.pdf>"  # oppure una lista, se la nota deriva da più slide
capitolo: <N>        # opzionale, se il corso segue un libro
---
```

`tags` e il riferimento alle slide aiutano la ricerca in Obsidian e l'indicizzazione nel futuro sito. Non aggiungere chiavi fuori dallo schema della materia.
### Forma di una nota
Le note di teoria seguono questa forma (nata sugli appunti di Algoritmi e Strutture Dati, Modulo II). Un corso con uno stile già consolidato lo mantiene.
- **Fonte**: le slide e il materiale del docente sono il perimetro, con la notazione e l'ordine del corso, non quelli di un libro generico. Ciò che va oltre si marca `*(extra, non da slide)*`. Non si toglie mai contenuto da una nota: si rende più chiaro, verificando numeri e affermazioni sulle slide.
- **Sezioni numerate** (`## 1.`, `### 1.1`), al massimo tre livelli di titolo; niente titoli di quarto livello: un paragrafo che inizia in grassetto.
- **Ogni sezione si apre con l'idea in parole semplici e un esempio**, come primo paragrafo e senza riquadro; poi la forma del docente.
- **Testo arioso**: paragrafi corti, elenchi per i passi, formule solo dove servono.
- **Riquadri** solo per gli enunciati delle slide (`> [!quote]`: definizione, teorema, lemma, proprietà), per le dimostrazioni lunghe (`> [!check]-`, chiuso) e al massimo una o due trappole (`> [!warning]`); tutto il resto è testo.
- **Figure** fuori dai riquadri, subito dopo il paragrafo che le introduce, con una didascalia in corsivo di una riga; in italiano, ridisegnando quelle delle slide.
- **Riferimenti alle slide** come link alla pagina del PDF (`[p. 12](../../Materiale%20Didattico/Slide/01.pdf#page=12)`), a fine frase.
- **Controesempi e numeri**: costruiti con i numeri e verificati con un programma che simula davvero l'algoritmo, prima di metterli nella nota. Codice compilato ed eseguito prima di scriverlo.
- **Ogni sigla o concetto** si definisce o si linka al primo uso.
- **Lingua**: italiano, con la terminologia del docente.

### Come si porta all'esame
In fondo a ogni nota di teoria c'è una sezione **«Come si porta all'esame»**, adattata al tipo d'esame del README del corso (all'orale: come lo racconti). Contiene:
- cosa chiede l'esame su quell'argomento;
- la forma della risposta, con un esercizio intero scritto come sul foglio;
- gli errori che costano punti;
- dove è uscito (data e traccia, con link al PDF in `Materiale Didattico/Esami/`).

Le domande d'esame una per una, con le risposte modello, non stanno nella nota: vanno nella nota di esercizi (`Esercizi/`, «palestra»). Niente callout `[!question]` sparsi nel testo né file separati di domande. Le **tracce ufficiali** (scritti passati, simulazioni, regole d'esame) vanno in `Materiale Didattico/Esami/`; le **simulazioni svolte** dallo studente (es. orali simulati) in `Esercizi/`.
### Aggiungere un nuovo corso
1. Crea `Corsi/<Anno>/<Nome Materia>/` con almeno il `README.md`.
2. Scheletro del `README.md`: frontmatter globale (uguale per tutte le materie; GitHub lo mostra come tabella, Obsidian come properties) e tre sezioni obbligatorie:

   ```markdown
   ---
   tipo: corso
   materia: <Nome Materia>
   codice: XX         # scope dei commit in maiuscolo (es. ASD, BDC, PW)
   anno: 1            # 1 | 2 | 3
   semestre: "1-2"    # 1 | 2 | 1-2
   cfu: N
   ssd: <settore>
   docenti:
     - <nome>
   propedeuticita: [] # oppure la lista delle materie
   aa: "2025/2026"    # anno accademico a cui si riferiscono gli appunti; "" se non è certo
   stato: in corso    # completa | in corso | solo scheda
   ---
   # <Nome Materia>
   Frase descrittiva del corso.
   ## Modalità d'esame
   ...
   ## Programma e Appunti
   1. [01 - Prima nota](Appunti/01%20-%20Prima%20nota.md): argomenti trattati.
   2. [02 - Seconda nota](Appunti/02%20-%20Seconda%20nota.md): argomenti trattati.
   ## Materiale di riferimento
   ...
   ```

   - **Programma e Appunti** è l'indice del corso: un elenco numerato di link a tutte le note, nell'ordine del corso, ciascuno con una riga sugli argomenti. Si aggiorna insieme alla nota nuova.
   - **`aa` e `stato`**: `aa` è l'anno accademico a cui si riferiscono gli appunti (non quello di iscrizione di chi scrive); `stato` è `completa` (ogni voce del programma ha la sua nota), `in corso` (alcune voci mancano) o `solo scheda` (nessun appunto). La data dell'ultimo aggiornamento non si scrive: la ricava il sito da git.
   - **Link ufficiali** (sezione opzionale, dopo le tre obbligatorie): elenco di link con etichetta, indirizzo e, se serve, una nota (scheda dell'ateneo, sito del docente, Teams…). Solo link che esistono davvero: non se ne inventano.
   - Sezioni opzionali (note organizzative, metodo di studio, crediti delle fonti) vanno dopo le tre obbligatorie.
3. Aggiorna l'indice nel `README.md` della repository alla root.
4. Le cartelle `Appunti/`, `Esercizi/`, `Materiale Didattico/` si creano quando arriva il primo contenuto, non prima.
### Formato Markdown
- **Markdown con callout** di Obsidian (`> [!info]`). Link e immagini sono **Markdown standard con percorso relativo**, mai wikilink (`[[Nota]]`) né embed (`![[foto.png]]`): così si leggono anche su GitHub.
- **Callout** usati nella repo: `quote` (definizioni e teoremi), `check` (dimostrazioni), `example`, `info`, `warning`. Non introdurne altri senza motivo. Riga vuota prima e dopo ogni callout, ma nessuna riga vuota tra un callout e l'heading che lo segue: due callout attaccati si fondono e il testo subito dopo viene assorbito.
- **Heading stretti**: nessuna riga vuota né sopra né sotto un heading, in tutti i file `.md`.
  ```text
  # Titolo
  Testo
  ## Sottotitolo
  Altro testo
  ```
- **LaTeX**: inline `$...$`; le formule in blocco usano `$$` **su righe proprie**, con una riga vuota prima e dopo, mai sulla stessa riga del testo. Serve il plugin Latex Suite.
- **Pseudocodice**: blocchi ` ```pseudo ` (plugin Pseudocode), sintassi LaTeX *algorithmic* (nome nel `\caption`, niente `\Procedure`); vedi gli appunti di Algoritmi e Strutture Dati per il modello.
- Evita HTML grezzo quando esiste l'equivalente Markdown/Obsidian.
- **Link interni**: Markdown relativo, con lo spazio scritto `%20` e il percorso rispetto alla nota che contiene il link: `[Union-Find](02%20-%20Union-Find.md)`, `[definizione](02%20-%20Union-Find.md#Definizione)`. Collega generosamente: un termine che può generare un dubbio va linkato alla nota o alla sezione che lo spiega. Il link a un titolo usa il testo del titolo senza i caratteri `$ : ; , / ? @ & = +` (Obsidian li tratta come spazio).
- **Immagini**: `![descrizione](assets/foto.png)`. Il **testo alternativo** (tra parentesi quadre) descrive l'immagine in una frase, non il nome del file; una dimensione si scrive nel testo, `![descrizione|400](assets/foto.png)`. Le immagini stanno in `assets/` accanto alle note che le usano.
- **PDF** con pagina: `[p. 12](../Materiale%20Didattico/Slide/01.pdf#page=12)`.
- **Frontmatter**: l'unico posto dove resta un wikilink tra virgolette (`nota: "[[Nome]]"`), perché i metadati non sono Markdown; se il nome non è unico si usa il percorso.
## Correggere un contributo con gli script
Dalla radice della repo (servono solo Python 3 e `git`):

```
python3 .github/scripts/check-links.py --strict                 # tutti i link interni: nota, heading, blocco, immagine, pagina PDF
python3 .github/scripts/check-links.py "Corsi/Terzo Anno/Fisica"  # solo una cartella
python3 .github/scripts/convert-links.py "Corsi/Terzo Anno/Fisica"   # converte wikilink e immagini in Markdown relativo, sistema i $$
python3 .github/scripts/convert-links.py --check Corsi Hackathons  # solo verifica (exit 1 se cambierebbe qualcosa)
python3 .github/scripts/build-index.py                          # riscrive indice.json
python3 -m unittest discover -s .github/scripts -p 'test_*.py'  # test degli script
```

- Una nota scritta con wikilink: `convert-links.py` sulla sua cartella, poi `check-links.py --strict`.
- Un file rinominato o spostato: usa `git mv`, poi correggi a mano i link che puntano al vecchio nome (`check-links.py` li elenca con file e riga), poi `build-index.py`.
- Si è aggiunta o rinominata una nota, un esercizio, una traccia o una slide: `build-index.py` e committa `indice.json`.

## Git e Pull Request
## Git e Pull Request
### Branch
- Branch principale: `release`.
- Per contributi significativi, crea un branch tematico: `appunti/<materia-breve>`, `fix/<note>`, `docs/<scope>`.
### Commit
Commit **atomici** (un cambiamento logico ciascuno), messaggio breve in italiano nel formato `tipo(scope): descrizione`:

```
tipo(scope): descrizione breve

corpo opzionale (il "perché", se non ovvio)
```

**Tipi**: `note` (appunti), `fix` (correzioni di contenuto), `docs` (meta-doc: README, CONTRIBUTING), `chore` (manutenzione/normalizzazioni), `assets` (immagini/PDF), `struct` (riorganizzazioni di cartelle), `ci` (workflow). **Scope** = codice del corso (es. `asd`, `bdc`, `ro`) oppure `repo` / `obsidian` / `hackathon`.

Esempi:

```
note(bdc): aggiunta lezione 6 Algebra Relazionale
fix(fis): correzione formula cinetica in lezione 3
chore(asd): normalizzazione pseudocodici a blocchi pseudo
docs(repo): aggiornamento indice corsi
```

**Non committare mai**: file `.zip` di materiali pesanti, file binari personali, la cartella `.obsidian/` — già gestiti dal `.gitignore`.
### Pull Request
- Apri la PR verso `release`.
- Compila il template: descrivi cosa hai aggiunto/modificato e su quale corso.
- Due workflow controllano la PR: `link-check` (link esterni, con lychee) e `wikilink-check`, che su tutta la repo esegue `check-links.py --strict`, `convert-links.py --check`, `build-index.py --check` e i test degli script. Se falliscono, si rimedia con i comandi della sezione «Correggere un contributo con gli script».
- Un maintainer (vedi `CODEOWNERS`) farà review prima del merge.
## Segnalare un problema
Usa **Issues** con il template appropriato:
- **Bug / errore** — un'informazione sbagliata, un link rotto, un file mancante.
- **Richiesta materiale** — manca un corso o una lezione.
- **Proposta** — modifiche strutturali, nuovi contenuti trasversali.
## Cosa non fare
- Non riorganizzare cartelle o rinominare file esistenti senza discuterne prima — rompe i link interni ed esterni.
- Non aggiungere indici o file di metadata oltre al `README.md` della materia e all'`indice.json` generato.
- Non modificare le note altrui per ragioni puramente stilistiche (grassetti/corsivi diversi).
- Non committare la cartella `.obsidian/`: è la configurazione personale del tuo vault.
## Lavorare sulla repo con strumenti automatici
Valgono per chi usa agenti, script o assistenti per leggere o scrivere note; le regole sul contenuto sono le stesse di qualunque altro contributo.

**Dove sono le cose.** `indice.json` nella radice elenca i corsi con percorso, anno, docenti, CFU, `aa`, `stato`, note (percorso, titolo, parole), esercizi, tracce d'esame (data, modulo, tipo) e slide (percorso, byte): si parte da lì, senza scorrere le cartelle. La scheda di un corso è il suo `README.md`. Gli script sono in `.github/scripts/`.

**Il testo pesa l'1%.** La repo pesa circa 730 MB, quasi tutti PDF; le note Markdown sono pochi MB. Non serve clonarla intera: si usa un clone parziale, che scarica solo i file delle cartelle richieste.

```
git clone --filter=blob:none --sparse https://github.com/artysan-code/BitHub25a.git
cd BitHub25a
git sparse-checkout set --cone .github/scripts "Corsi/Terzo Anno/Calcolo Numerico"
git sparse-checkout add "Corsi/Secondo Anno/Fondamenti di Informatica"   # per aggiungere un'altra cartella
```

Un singolo file fuori dalle cartelle richieste si legge senza estrarlo: `git show origin/release:"Corsi/Terzo Anno/Fisica/README.md"`. In un clone parziale `check-links.py` con una cartella come argomento controlla solo quei file, e `build-index.py --check` non è affidabile (mancano i PDF sul disco): per quello serve un clone completo o la CI.

**Regole di sostanza.**
- Il materiale dei docenti (slide, registrazioni, tracce, README del corso) è la fonte: notazione, nomi e ordine sono quelli del corso.
- Niente contenuto inventato: né fatti, né citazioni, né link, né date delle tracce. Se una cosa non è nel materiale del corso, lo si dice, e se va oltre si marca `*(extra, non da slide)*`.
- Un conto, un controesempio o un codice si verificano eseguendoli prima di scriverli.
- Non si rinominano né si spostano file senza richiesta; non si riscrive una nota per ragioni di stile.
- Prima di aprire la PR: `check-links.py --strict`, `convert-links.py --check`, `build-index.py --check` e i test, come sopra.

## Licenza dei contributi
Contribuendo, accetti che il tuo contributo agli **appunti** sia rilasciato sotto la stessa licenza **[CC BY-NC-SA 4.0](LICENSE)** della repository. Non caricare materiale protetto da copyright altrui (es. slide o testi dei docenti) se non ne hai il diritto.
## Dubbi?
Apri una Issue con label `question` o contatta i maintainer:
- [@artysan-code](https://github.com/artysan-code) (Samuel Tagliacozzo)
- [@Cromocon](https://github.com/Cromocon) (Marius Craciun)
