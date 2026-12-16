---
tipo: corso
materia: Algoritmi e Strutture Dati
codice: ASD
anno: 2
semestre: "1-2"
cfu: 12
ssd: INF/01
docenti:
  - Luciano Gualà
propedeuticita:
  - Programmazione dei Calcolatori con Laboratorio
aa: "2026/2027"
stato: completa
---
# Algoritmi e Strutture Dati
Corso annuale del prof. **Luciano Gualà**, in due moduli (A = Modulo I, B = Modulo II): analisi e progettazione di **algoritmi efficienti** — strumenti teorici (notazioni asintotiche, ricorrenze) e tecniche di progettazione (greedy, divide-et-impera, programmazione dinamica). Propedeuticità: Programmazione dei Calcolatori con Laboratorio; consigliata Matematica Discreta.
## Modalità d'esame
**6 appelli** all'anno (2 a giugno-luglio, 2 a settembre, 2 a febbraio). In ogni appello si può sostenere **Modulo 1, Modulo 2 o entrambi**; ogni modulo prevede una **prova scritta e un orale**. I voti parziali sono mantenuti per tutto l'anno accademico (fino a febbraio 2027 incluso). Sono previsti **1-2 Problem Set opzionali** che valgono **fino a 3 punti in più** sul voto del modulo (consegne in LaTeX, in `Materiale Didattico/Modulo I/Esercitazioni/Problem Set/`). Tracce d'esame 2021-2026 in `Materiale Didattico/Esami/`. Per le regole aggiornate fa fede **Didattica Web**.
## Programma e Appunti
Le note seguono l'ordine del corso e coprono le slide del prof; lo slide e il capitolo di riferimento di ciascuna stanno nel suo frontmatter.
### Modulo I — `Appunti/Modulo I/`
1. [01 - Il Problema di Fibonacci](Appunti/Modulo%20I/01%20-%20Il%20Problema%20di%20Fibonacci.md) — analisi di tempo/spazio, dalla ricorsione esponenziale alla potenza di matrici $O(\log n)$.
2. [02 - Notazioni Asintotiche](Appunti/Modulo%20I/02%20-%20Notazioni%20Asintotiche.md) — modello RAM, casi peggiore/medio, $O,\Omega,\Theta,o,\omega$, metodo dei limiti.
3. [03 - Equazioni di Ricorrenza](Appunti/Modulo%20I/03%20-%20Equazioni%20di%20Ricorrenza.md) — iterazione, albero di ricorsione, sostituzione, Teorema Master, cambio di variabile.
4. [04 - Algoritmi di Ordinamento](Appunti/Modulo%20I/04%20-%20Algoritmi%20di%20Ordinamento.md) — quadratici, divide-et-impera, Heap Sort, lower bound $\Omega(n\log n)$, ordinamenti lineari.
5. [05 - Strutture Dati Elementari e Dizionari](Appunti/Modulo%20I/05%20-%20Strutture%20Dati%20Elementari%20e%20Dizionari.md) — pila, coda, dizionario, rappresentazioni e visite di alberi.
6. [06 - Alberi di Ricerca BST e AVL](Appunti/Modulo%20I/06%20-%20Alberi%20di%20Ricerca%20BST%20e%20AVL.md) — BST e bilanciamento AVL con le 4 rotazioni.
7. [07 - Code con Priorità e Heap](Appunti/Modulo%20I/07%20-%20Code%20con%20Priorit%C3%A0%20e%20Heap.md) — heap d-ari, binomiali, cenni Fibonacci.
8. [08 - Grafi e Visite](Appunti/Modulo%20I/08%20-%20Grafi%20e%20Visite.md) — rappresentazioni, BFS, DFS.
9. [09 - Applicazioni della DFS](Appunti/Modulo%20I/09%20-%20Applicazioni%20della%20DFS.md) — tempi pre/post, archi, cicli, ordinamento topologico, SCC.
10. [10 - Cammini Minimi e Dijkstra](Appunti/Modulo%20I/10%20-%20Cammini%20Minimi%20e%20Dijkstra.md) — SSSP con pesi non negativi.
### Modulo II — `Appunti/Modulo II/`
1. [01 - Greedy e Interval Scheduling](Appunti/Modulo%20II/01%20-%20Greedy%20e%20Interval%20Scheduling.md) — paradigma greedy, interval scheduling e partitioning.
2. [02 - Union-Find](Appunti/Modulo%20II/02%20-%20Union-Find.md) — insiemi disgiunti, QuickFind/QuickUnion, union by rank e path compression.
3. [03 - Minimum Spanning Tree](Appunti/Modulo%20II/03%20-%20Minimum%20Spanning%20Tree.md) — cut/cycle property, algoritmi di Kruskal e Prim.
4. [04 - Programmazione Dinamica I (Weighted Independent Set)](Appunti/Modulo%20II/04%20-%20Programmazione%20Dinamica%20I%20%28Weighted%20Independent%20Set%29.md) — principi della DP, insieme indipendente di peso massimo.
5. [05 - Programmazione Dinamica II (Interval Scheduling e Knapsack)](Appunti/Modulo%20II/05%20-%20Programmazione%20Dinamica%20II%20%28Interval%20Scheduling%20e%20Knapsack%29.md) — weighted interval scheduling, segmented least squares, knapsack, LIS.
6. [06 - Programmazione Dinamica III (Sequence Alignment e Bellman-Ford)](Appunti/Modulo%20II/06%20-%20Programmazione%20Dinamica%20III%20%28Sequence%20Alignment%20e%20Bellman-Ford%29.md) — distanza di edit, Hirschberg, Bellman-Ford.
7. [07 - Flussi di Rete (Max-Flow e Min-Cut)](Appunti/Modulo%20II/07%20-%20Flussi%20di%20Rete%20%28Max-Flow%20e%20Min-Cut%29.md) — Ford-Fulkerson, teorema max-flow min-cut.
8. [08 - Applicazioni dei Flussi di Rete](Appunti/Modulo%20II/08%20-%20Applicazioni%20dei%20Flussi%20di%20Rete.md) — matching bipartito, cammini disgiunti, image segmentation, baseball elimination.
9. [09 - NP-Completezza e Riduzioni](Appunti/Modulo%20II/09%20-%20NP-Completezza%20e%20Riduzioni.md) — riduzioni polinomiali, SAT, Vertex Cover, classi P, NP, co-NP, approssimazione per Load Balancing.
10. [10 - Altre Riduzioni (Super Mario, Peg Solitaire, Tetris)](Appunti/Modulo%20II/10%20-%20Altre%20Riduzioni%20%28Super%20Mario,%20Peg%20Solitaire,%20Tetris%29.md) — riduzioni da 3-SAT, Hamiltonian Cycle e 3-Partition.
11. [11 - Approssimazione II (k-Center)](Appunti/Modulo%20II/11%20-%20Approssimazione%20II%20%28k-Center%29.md) — algoritmo greedy 2-approssimato per k-Center.
12. [12 - Tabelle Hash](Appunti/Modulo%20II/12%20-%20Tabelle%20Hash.md) — chaining, hashing universale, ridimensionamento della tabella.
## Materiale di riferimento
- **Modulo I**: C. Demetrescu, I. Finocchi, G. F. Italiano — *Algoritmi e strutture dati*, McGraw-Hill (le slide ne seguono i capitoli). Integrazione per la DFS avanzata: S. Dasgupta, C. Papadimitriou, U. Vazirani — *Algorithms*, McGraw-Hill, cap. 3.
- **Modulo II**: J. Kleinberg, É. Tardos — *Algorithm Design*, Pearson-Addison Wesley (slide del prof a partire da quelle di **Kevin Wayne**, Princeton); Union-Find anche da Demetrescu-Finocchi-Italiano.
- **Slide ufficiali** del corso (prof. Gualà) in `Materiale Didattico/Modulo I/Slide/` e `Materiale Didattico/Modulo II/Slide/`.
## Crediti e fonti integrate
La fonte primaria e autorevole sono le **slide del prof. Gualà**: in caso di conflitto su definizioni, notazioni o complessità prevalgono sempre. Le risorse seguenti sono state usate come traccia di prosa e riscontro, sempre verificate e **rielaborate** (non copiate):
- **Ionut Zbir** ([github.com/IonutZbir/University](https://github.com/IonutZbir/University)): traccia per la prosa di Modulo I e II; soluzioni delle prove d'esame del Modulo I; dispense su Limiti e Ricorrenze; (Modulo II) raccolte di esercizi di DP e una soluzione d'esercitazione discussa dal prof (tutto in `Esercizi/`).
- **Vittorio Porri** ([github.com/VittorioPorri/universita](https://github.com/VittorioPorri/universita)): codice di ordinamento e strutture dati (Modulo I) e note di teoria su greedy, DP e max-flow (Modulo II), usati come riscontro.
