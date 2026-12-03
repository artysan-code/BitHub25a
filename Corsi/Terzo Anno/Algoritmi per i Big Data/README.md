---
tipo: corso
materia: Algoritmi per i Big Data
codice: ABD
anno: 3
semestre: "1"
cfu: 6
ssd: INF/01
docenti:
  - Andrea Clementi
propedeuticita:
  - Algoritmi e Strutture Dati
  - Matematica Discreta
  - Calcolo delle Probabilità e Statistica
---
# Algoritmi per i Big Data
Corso del terzo anno che estende Algoritmi e Strutture Dati ai grandi insiemi di dati: modelli e algoritmi per risolvere problemi su input massivi e complessi.
## Modalità d'esame
Regole dell'a.a. 2026-27 come le ha spiegate il docente a lezione (06/10/2026).
- **Solo orale**, di circa 35-40 minuti, senza supporto di IA. Si porta un **argomento a piacere**, ma non basta saperlo a memoria: partono domande di base (vettori, strutture dati, inserimento di un elemento in una struttura, in qualunque linguaggio) a cui si risponde **per iscritto sul foglio**, con codice e passaggi matematici formalizzati.
- **Data Science**: il corso vale 9 CFU, con un progetto e un'integrazione del programma concordata con il docente, verificata in sede d'esame. Per Informatica restano 6 CFU.
- Secondo DidatticaWEB (A.A. 2025/2026) la valutazione è scritta e orale, senza obbligo di frequenza; ricevimento per appuntamento via email.
## Programma e Appunti
Programma del corso ancora da completare. Gli appunti sono organizzati per argomento: ogni nota raccoglie tutte le lezioni su quell'argomento, una sezione per lezione. Le lezioni 5 (20/10/2026), 10 (05/11/2026), 12 (12/11/2026), 13 (17/11/2026) e 14 (19/11/2026) non hanno registrazione: le loro sezioni sono ricostruite dalle sole slide (lo dice un riquadro in testa a ciascuna) e l'assegnazione degli argomenti alle date è una deduzione, da verificare.
1. [[01 - Introduzione al corso e al data mining]]
	- Lezione 1 (06/10/2026): organizzazione e prerequisiti, i due step del data mining, esempio del phishing (sketch, pesi, soglia, falsi positivi e negativi), anomalie statistiche e grafo delle "gang" (clique attese), data stream e query tipiche, page ranking.
2. [[02 - Algoritmi randomizzati e probabilità]]
	- Lezione 2 (08/10/2026), [[02 - Algoritmi randomizzati e probabilità#Algoritmi randomizzati|algoritmi randomizzati]]: Monte Carlo e Las Vegas, identità tra polinomi, richiami di probabilità (union bound, probabilità condizionata e totale), verifica del prodotto tra matrici (Freivalds), taglio minimo (Karger) e amplificazione per ripetizione.
	- Lezione 3 (13/10/2026), [[02 - Algoritmi randomizzati e probabilità#Variabili aleatorie e valore atteso|variabili aleatorie e valore atteso]]: spazio di probabilità generato da un algoritmo randomizzato (Karger rivisto, lemma sulla contrazione, alta probabilità), variabili aleatorie e indipendenza, valore atteso e mediana, linearità del valore atteso, Bernoulliana e binomiale, analisi del randomized quicksort.
	- Lezione 4 (15/10/2026), [[02 - Algoritmi randomizzati e probabilità#Analisi del caso medio e disuguaglianze di concentrazione|analisi del caso medio e concentrazione]]: algoritmi randomizzati e analisi del caso medio (quicksort deterministico su permutazioni uniformi), errore bilaterale, unilaterale e Las Vegas, distribuzione geometrica e assenza di memoria, coupon collector, varianza, disuguaglianze di Markov e di Chebyshev.
	- Lezione 5 (20/10/2026), [[02 - Algoritmi randomizzati e probabilità#Mediana randomizzata con il campionamento|mediana randomizzata]]: algoritmo lineare per la mediana con un campione di $n^{3/4}$ elementi, costruzione del campione, eventi cattivi $E_1,E_2,E_3$, analisi con Chebyshev e union bound (errore $\le n^{-1/4}$), forse ripresa di geometrica, coupon collector e legge dei grandi numeri (ricostruita dalle slide).
	- Lezione 6 (22/10/2026), prima parte, [[02 - Algoritmi randomizzati e probabilità#Bound di Chernoff e bilanciamento del carico|bound di Chernoff e bilanciamento del carico]]: ripresa della mediana con il campionamento, bound di Chernoff (forme superiori e inferiori, confronto con Chebyshev, scostamenti $\sqrt{n\log n}$), bilanciamento del carico con assegnazione casuale: carico massimo $\Theta(\log n/\log\log n)$ con $n$ job, carico uniforme con $\Theta(n\log n)$ job.
3. [[03 - Ricerca di oggetti simili]]
	- Lezione 6 (22/10/2026), seconda parte, [[03 - Ricerca di oggetti simili#Trovare oggetti simili|trovare oggetti simili]]: rappresentazione e similarità, nearest neighbor e all similar pairs, barriera quadratica, distanza di Jaccard, la pipeline shingling, min-hashing e locality-sensitive hashing.
	- Lezione 7 (27/10/2026), [[03 - Ricerca di oggetti simili#Shingling e min-hashing|shingling e min-hashing]]: il problema della similarità tra documenti, similarità di Jaccard, $k$-shingle di un documento e matrice shingle × documenti, sketch e firme, min-hashing e matrice delle firme, teorema $\Pr[h_\pi(C_1)=h_\pi(C_2)]=\mathrm{Sim}(C_1,C_2)$, stima della similarità con più permutazioni indipendenti.
	- Lezione 8 (29/10/2026), [[03 - Ricerca di oggetti simili#Locality-sensitive hashing|locality-sensitive hashing]]: dimostrazione del teorema del min-hashing, stima con $t$ permutazioni e spazio della firma, costo delle permutazioni casuali e funzioni hash al loro posto, algoritmo per la matrice delle firme, perché serve l'LSH, tecnica delle bande, esempio con $b=20$ e $r=5$, curva a S e scelta di $b$ e $r$.
4. [[04 - Funzioni hash universali]]
	- Lezione 9 (03/11/2026), [[04 - Funzioni hash universali#Hashing universale|hashing universale]]: problema del dizionario, perché una funzione deterministica non basta, la funzione perfettamente casuale e il suo costo, famiglie universali e lunghezza attesa delle liste di trabocco, costruzione $h_a(x)=\sum_ia_ix_i\bmod m$ e dimostrazione dell'universalità, retta casuale $((ax+b)\bmod p)\bmod m$ e indipendenza a coppie, raddoppio e dimezzamento.
	- Lezione 10 (05/11/2026), [[04 - Funzioni hash universali#Hashing perfetto|hashing perfetto]]: dizionario statico, hashing a due livelli con tabelle di secondo livello di $\Theta(n_j^2)$ celle, costruzione (Step 1, 1.5, 2, 2.5), ricerca $O(1)$ nel caso peggiore e spazio $O(n)$, assenza di collisioni al secondo livello con probabilità $\geq1/2$ per tentativo, $\mathbb E[\sum_jn_j^2]\leq2n$ con Markov (ricostruita dalle slide).
5. [[05 - Data stream]]
	- Lezione 11 (10/11/2026), [[05 - Data stream#Il modello stream, pattern matching e campionamento|modello stream, pattern matching e campionamento]]: il modello stream e la memoria a due livelli, query tipiche, data sketch (dimensione, aggiornamento, proprietà preservata), impronta di Karp-Rabin come polinomio in $\mathbb{Z}_q$ valutato in un punto casuale, aggiornamento in $O(1)$ e concatenazione con l'esponenziazione veloce, probabilità di collisione $\leq n/q$ e scelta di $q$ polinomiale in $n$, algoritmo di Karp-Rabin sullo stream (spazio $\Theta(n)$, tempo $O(1)$), Porat-Porat, campione uniforme di dimensione fissa e reservoir sampling (enunciato).
	- Lezione 12 (12/11/2026), [[05 - Data stream#Analisi del reservoir sampling|analisi del reservoir sampling]] e [[05 - Data stream#Conteggio dei triangoli in uno stream di archi (TRIÈST-BASE)|TRIÈST-BASE]]: dimostrazione del reservoir sampling (probabilità $s/n$ e sottoinsieme uniforme), stima dei triangoli in uno stream di archi con stimatori non distorti (ricostruita dalle slide).
	- Lezione 13 (17/11/2026), [[05 - Data stream#Permutazioni casuali e campionamento distribuito|permutazioni casuali e campionamento distribuito]]: Fisher-Yates, PRSA, fusione di campioni in una rete a stella con l'ipergeometrica (ricostruita dalle slide, data molto incerta).
	- Lezione 14 (19/11/2026), [[05 - Data stream#Finestre scorrevoli e algoritmo DGIM|finestre scorrevoli e DGIM]]: limite inferiore di $N$ bit, algoritmo DGIM ed errore al più 50%, introduzione del filtraggio (ricostruita dalle slide).
	- Lezione 15 (24/11/2026), [[05 - Data stream#Bloom filter e stima delle frequenze|Bloom filter e frequenze]]: digressione su Lean e dimostrazioni verificabili, filtraggio di uno stream, Bloom filter con una e con $k$ funzioni hash, falsi positivi e $k$ ottimo, stima della frequenza per campionamento con rimpiazzo, Chernoff additivo, reservoir sampling, Count-Min sketch (definizione).
	- Lezione 16 (26/11/2026), [[05 - Data stream#Count-Min sketch, elementi distinti e momenti di frequenza|Count-Min, Flajolet-Martin, AMS]]: ripresa del campionamento per le frequenze, Count-Min sketch e analisi, elementi distinti, algoritmo di Flajolet-Martin e analisi, momenti di frequenza, surprise number, algoritmo AMS.
	- Lezione 17 (01/12/2026), [[05 - Data stream#Il secondo momento: AMS e la tecnica mean+median|AMS e mean+median]]: ripresa dei momenti di frequenza e del surprise number, prima variante dell'algoritmo AMS e dimostrazione che è non distorto, garanzia $(\varepsilon,\delta)$, mean trick (Chebyshev, $s=O(\varepsilon^{-2})$), median trick (Chernoff-Hoeffding, $r=O(\log(1/\delta))$), principio mean+median, famiglie hash $k$-wise indipendenti a valori $\pm1$.
## Materiale di riferimento
- **Slide** in `Materiale Didattico/Slide/`: quelle effettivamente usate a lezione, scaricate dal canale Teams (aggiornato settimanalmente; alcune sono versioni dell'a.a. 2025-26). Che le slide del Mitzenmacher-Upfal siano state proiettate risulta dalle registrazioni delle lezioni 2, 4 e 6; il docente consiglia comunque di studiare sul libro. Ogni nota indica nel frontmatter (`slide`) i PDF usati e, nella riga di ogni lezione, l'intervallo di pagine:
	- `Ch01_Algo4BigData_Andy_10_2025.pdf`: lezione 1 ([[01 - Introduzione al corso e al data mining]]);
	- `MITZ_UPFAL_Chapter-1.pdf` … `Chapter-4.pdf` (slide di E. Upfal sul libro di Mitzenmacher e Upfal, *Probability and Computing*): lezioni 2-6 ([[02 - Algoritmi randomizzati e probabilità]]);
	- `MEDIAN-andy-10-2025.pdf` (versione annotata dal docente del capitolo 3, mediana randomizzata pp. 13-27): lezione 5 ([[02 - Algoritmi randomizzati e probabilità]]);
	- `Ch03-ABD-Andy_SLIDES 3.pdf` (capitolo 3, *Finding Similar Items*, pp. 10-69): lezioni 6-8 ([[03 - Ricerca di oggetti simili]]);
	- `HASH_FUNCTIONS_LUCIO_ANDY_11-25.pdf` (L. Gualà e A. Clementi, pp. 1-18 lezione 9, pp. 19-26 sul *perfect hashing* lezione 10): lezioni 9-10 ([[04 - Funzioni hash universali]]);
	- `ch04-streams1_Andy_14-11-23.pdf` (stream, adattamento delle slide di mmds.org; pp. 3-21 e 34-38 del PDF, saltate le pp. 22-33 sul campione di proporzione fissa): lezione 11 ([[05 - Data stream]]);
	- `ch04-streams1_Andy_11_26.pdf` (versione 2026: reservoir pp. 35-38, finestre scorrevoli e DGIM pp. 39-64), `slides_PER_RND_SAMPLING_11_2026.pdf` (campionamento: reservoir pp. 12-21, Fisher-Yates, PRSA e campionamento distribuito pp. 3-11 e 22-38) e `count-triangles-slides-andy-11-11-26.pdf` (TRIÈST-BASE, con le annotazioni a mano del docente): lezioni 12-14 ([[05 - Data stream]]);
	- `ch04-streams2_Andy_8_12_25.pdf` (il deck proiettato: frequenze e Count-Min pp. 3-11, filtri di Bloom pp. 12-24, Flajolet-Martin pp. 25-35, momenti e AMS pp. 36-47): lezioni 15-17 ([[05 - Data stream]]); `ch04_2_ABD_Andy_SLIDES.pdf` è la versione precedente, sottoinsieme di questa (pagina $k$ del vecchio = pagina $k+9$ del nuovo), e `Flaj_Martin_Algo_Analysis.pdf` (C. Seshadhri) contiene le dimostrazioni di Flajolet-Martin; per le dimostrazioni sulle frequenze le note di Prezza, §5.3;
	- `AMS_F2_estimator_slides_11_2026.pdf` (sketch AMS per $F_2$, pp. 1-12; si riprende da p. 13): lezione 17 ([[05 - Data stream]]);
	- non ancora usati, e quindi non nel repo: `SLIDES_LSH_PREZZA_11_2026.pdf` (MinHash e LSH), le slide di Kleinberg-Tardos cap. 13 annotate dal docente (`Kleinberg-Tardos_RND-HASH-andy.pdf`, `Cont-Resolution+loadbalanc-andy-2025.pdf`: contention resolution, hashing universale, load balancing), `MITZ_UPFAL_Chapter-7.pdf` (catene di Markov) e, per argomenti futuri, `ch05-linkanalysis` (PageRank) e `ch10-graphs1` (comunità); come dispense di riferimento, come dispense di riferimento, le note di N. Prezza (*Algorithms for Massive Data*), di J. Nelson (*Sketching Algorithms*) e di C. Seshadhri su Flajolet-Martin.
- **Teams**: canale «Algoritmi per i Big Data», riferimento per tutte le comunicazioni e il materiale (a senso unico: i docenti non lo leggono ogni giorno). Per appuntamenti e chiarimenti si scrive al docente via **mail** (clementi@mat.uniroma2.it).
- **Docenti**: Andrea Clementi; dalla seconda settimana interviene anche Luca Pepe (nome come trascritto, da verificare) per la parte su probabilità e algoritmi randomizzati.
- I libri di testo sono disponibili online (indicazioni precise ancora da raccogliere).
## Propedeuticità
Per affrontare il corso sono considerate necessarie le seguenti *propedeuticità*:
- Algoritmi e Strutture di Dati (Il corso dopotutto è un estensione di questo)
- Matematica Discreta (Base anche per Algoritmi)
- Calcolo delle Probabilità e Statistica (Necessario per comprendere molti algoritmi statistici)
