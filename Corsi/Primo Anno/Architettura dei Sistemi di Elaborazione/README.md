---
tipo: corso
materia: Architettura dei Sistemi di Elaborazione
codice: AE
anno: 1
semestre: "2"
cfu: 6
ssd: INF/01
docenti:
  - Alessandro Simonetta
propedeuticita: []
aa: "2025/2026"
stato: completa
---
# Architettura dei Sistemi di Elaborazione
Corso del prof. **Alessandro Simonetta** sugli aspetti fondamentali dell'architettura dei sistemi di elaborazione, con riferimento ai principi di funzionamento dei microprocessori moderni e al rapporto tra architettura del calcolatore e software di base; richiede conoscenze sui sistemi di numerazione (binario, ottale, esadecimale).
## Modalità d'esame
Secondo DidatticaWEB (A.A. 2025/2026) la valutazione è scritta e orale, con insegnamento frontale e senza obbligo di frequenza; il ricevimento è al termine delle lezioni.
- Per l'orale il docente pubblica sul suo sito un elenco di domande teoriche, riportato con gli esercizi ARM in [Domande ed Esercizi per Orale](Esercizi/Domande%20ed%20Esercizi%20per%20Orale.md).
- Il dettaglio di svolgimento e pesi delle due prove non è indicato nella scheda.
## Programma e Appunti
Riassunti del libro con integrazioni del corso, per comprendere i capitoli in minor tempo. Non sono affidabili a causa delle interpretazioni che ciascuno può avere: da usare per infarinature o per ripasso. Le note seguono la numerazione dei capitoli del libro.
### Architettura dei calcolatori
- `Appunti/Architettura dei Calcolatori/01 - Introduzione.md`: approccio strutturale, linguaggi, livelli e macchine virtuali, generazioni di computer, tipologie di computer (nome condiviso con l'introduzione dei Sistemi Operativi, quindi non linkabile in modo univoco).
- [02 - Organizzazione dei sistemi di calcolo](Appunti/Architettura%20dei%20Calcolatori/02%20-%20Organizzazione%20dei%20sistemi%20di%20calcolo.md): processori (organizzazione della CPU, RISC e CISC, parallelismo a livello di istruzione e di processore), memoria principale, codici correttori, cache.
- [03 - Livello logico digitale](Appunti/Architettura%20dei%20Calcolatori/03%20-%20Livello%20logico%20digitale.md): porte logiche e algebra di Boole, circuiti digitali elementari, reti combinatorie, circuiti per l'aritmetica, clock, latch, flip-flop e registri.
- [04 - Livello di microarchitettura](Appunti/Architettura%20dei%20Calcolatori/04%20-%20Livello%20di%20microarchitettura.md): microarchitettura di esempio (percorso dati, microistruzioni, controllo microprogrammato Mic-1), ISA IJVM, esempi Core i7, OMAP4430, ATmega168.
- [05 - Livello di architettura dell'insieme d'istruzioni](Appunti/Architettura%20dei%20Calcolatori/05%20-%20Livello%20di%20architettura%20dell%27insieme%20d%27istruzioni.md): panoramica del livello ISA, modelli di memoria, registri, tipi di dati (Core i7, ARM OMAP4430, AVR ATmega168).
- [07 - Livello del linguaggio Assemblativo](Appunti/Architettura%20dei%20Calcolatori/07%20-%20Livello%20del%20linguaggio%20Assemblativo.md): linguaggio assemblativo, pseudoistruzioni, macroistruzioni, assemblatori a due passate.
- [08 - Architettura per il calcolo parallelo](Appunti/Architettura%20dei%20Calcolatori/08%20-%20Architettura%20per%20il%20calcolo%20parallelo.md): parallelismo nel chip, multithreading, coprocessori, multiprocessori a memoria condivisa (UMA, NUMA, COMA).
### Sistemi operativi
- `Appunti/Sistemi Operativi/01 - Introduzione.md`: il sistema operativo come macchina estesa e gestore di risorse, storia dei sistemi operativi, analisi dell'hardware.
- [02 - Processi e Thread](Appunti/Sistemi%20Operativi/02%20-%20Processi%20e%20Thread.md): scheduling dei processi.
- [03 - Gestione della Memoria](Appunti/Sistemi%20Operativi/03%20-%20Gestione%20della%20Memoria.md): astrazione della memoria e spazi degli indirizzi, swapping, memoria virtuale e paginazione, algoritmi di sostituzione delle pagine.
- [05 - Input & Output](Appunti/Sistemi%20Operativi/05%20-%20Input%20&%20Output.md): principi hardware dell'I/O (controller, DMA, interrupt), principi e livelli del software di I/O.
### Esercizi
Spiegazioni sugli esercizi (la maggior parte) da saper svolgere con il professore; potranno essere aggiunti altri esercizi con collegamenti alla teoria.
- [Domande ed Esercizi per Orale](Esercizi/Domande%20ed%20Esercizi%20per%20Orale.md): domande teoriche pubblicate dal professore ed esercizi ARM.
- [Algebra Booleana](Esercizi/Architettura%20dei%20calcolatori/Algebra%20Booleana.md), [Codice di Hamming](Esercizi/Architettura%20dei%20calcolatori/Codice%20di%20Hamming.md), [Conversioni](Esercizi/Architettura%20dei%20calcolatori/Conversioni.md), [Decodifica degli indirizzi](Esercizi/Architettura%20dei%20calcolatori/Decodifica%20degli%20indirizzi.md), [Mappa di Karnaugh](Esercizi/Architettura%20dei%20calcolatori/Mappa%20di%20Karnaugh.md) (architettura dei calcolatori).
- [Modello Statistico di Multiprogrammazione](Esercizi/Sistemi%20Operativi/Modello%20Statistico%20di%20Multiprogrammazione.md), [Scheduling](Esercizi/Sistemi%20Operativi/Scheduling.md) (sistemi operativi).
## Materiale di riferimento
Si cerca ogni anno di accomunare tutte le risorse fornite dal corso; la maggior parte dei materiali non è condivisibile per problemi di licenza d'uso. La sezione dispense è al momento sospesa perché non c'è materiale didattico ritenuto integrante per l'esame. La cartella `Materiale Didattico/` esiste solo in locale (contiene un archivio zip escluso da git).
## Note
Questa è la zona di repository dell'esame di Architettura dei Sistemi di Elaborazione. Ricordiamo che questi sono appunti presi da studenti e che non valgono come dispense affidabili dell'esame.
