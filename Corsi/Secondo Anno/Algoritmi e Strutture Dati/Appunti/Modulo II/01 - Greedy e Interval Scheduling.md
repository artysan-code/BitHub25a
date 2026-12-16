---
tags:
  - algoritmi
  - greedy
slide: ["01"]
capitolo: "Kleinberg-Tardos cap. 4"
---
# Greedy e Interval Scheduling
Questa nota introduce il paradigma **greedy** e lo applica a due problemi:

- **Interval Scheduling**: con una sola risorsa, eseguire il maggior numero possibile di attività;
- **Interval Partitioning**: eseguire tutte le attività usando il minor numero possibile di risorse.

La fonte sono le [slide 01](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf): ogni «slide p. N» è un link che apre il PDF a quella pagina. Come si scrive la risposta allo scritto è in fondo, in [5. Come si porta all'esame](#5.%20Come%20si%20porta%20all%27esame). Gli esercizi svolti sono nella palestra [Esercizi 01 - Greedy e Interval Scheduling](../../Esercizi/Modulo%20II/01%20-%20Greedy%20e%20Interval%20Scheduling%20%28Esercizi%29.md).

Collegamenti: l'ordinamento è in [04 - Algoritmi di Ordinamento](../Modulo%20I/04%20-%20Algoritmi%20di%20Ordinamento.md), la coda con priorità in [07 - Code con Priorità e Heap](../Modulo%20I/07%20-%20Code%20con%20Priorit%C3%A0%20e%20Heap.md).
## 1. Il paradigma greedy
Immagina una sala e tante richieste di riunione, ognuna con un'ora di inizio e una di fine. Vuoi farcene stare il più possibile. Un algoritmo greedy («goloso») decide **una richiesta alla volta**, seguendo un ordine fissato all'inizio, e **non torna mai indietro** su una scelta fatta.

Le slide lo riassumono in una riga: si considerano i job in un ordine naturale, e si prende ogni job se è compatibile con quelli già presi (slide [p. 4](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=4)).

Lo schema è quasi sempre lo stesso:

1. si fissa un **criterio d'ordine** con cui esaminare gli elementi;
2. si scorrono gli elementi in quell'ordine, e si **aggiunge** alla soluzione quello corrente se è compatibile con le scelte già fatte;
3. non si ripensa **mai** a una scelta passata.

Per questo un greedy è **semplice e veloce**: quasi sempre è un ordinamento seguito da una sola passata. Il prezzo è che a ogni passo fa la scelta che sembra migliore *in quel momento*, e la somma di tante scelte locali **non è detto** dia l'ottimo. *(extra, non da slide)*

**Il criterio è tutto.** Lo stesso problema ammette molti ordini plausibili, e in generale solo alcuni portano all'ottimo. Per Interval Scheduling se ne provano quattro e ne funziona uno solo. Quindi un greedy non è mai «ovviamente» corretto: l'ottimalità va **dimostrata**. Se non ci si riesce, spesso è il segnale che il problema chiede la [programmazione dinamica](04%20-%20Programmazione%20Dinamica%20I%20%28Weighted%20Independent%20Set%29.md). *(extra, non da slide)*
## 2. Interval Scheduling
Una sola risorsa (una sala, una macchina) e tanti **job**, ognuno con un orario di inizio e di fine che non si può spostare. Due job sono **compatibili** se non si sovrappongono. Si vuole eseguire il **maggior numero** di job. Il greedy giusto, come si vedrà, prende sempre il job che finisce prima.
### 2.1 Il problema

> [!quote] Definizione — Interval Scheduling (slide p. 3)
> **Input:** un insieme di $n$ intervalli $I_1, \ldots, I_n$; l'intervallo $I_i$ ha tempo di inizio $s_i$ e tempo di fine $f_i$.
>
> **Soluzione ammissibile:** un sottoinsieme $S$ di intervalli mutualmente compatibili, cioè tale che per ogni $I_i, I_j \in S$ i due intervalli non si sovrappongono: $f_i \leq s_j$ oppure $f_j \leq s_i$.
>
> **Misura (da massimizzare):** la cardinalità $|S|$, cioè il numero di intervalli schedulati.

La slide ([p. 3](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=3)) dice «non si sovrappongono» a parole; la formula $f_i \leq s_j$ oppure $f_j \leq s_i$ è nostra, ma conviene scriverla all'esame perché rende la definizione verificabile.

![L'esempio della slide p. 2: D e G si sovrappongono, quindi sono incompatibili; B, E, H sono a due a due compatibili.](assets/is_istanza_compatibili.png)
*L'esempio della slide p. 2: D e G si sovrappongono, quindi sono incompatibili; B, E, H sono a due a due compatibili.*

Il problema è anche detto **job scheduling su una singola risorsa**: la risorsa (macchina, aula, processore) può gestire un solo job alla volta.

**Notazione.** $J$ è l'insieme dei job e $j$ il singolo job. Le slide scrivono inizio e fine come $s_j$ e $f_j$; nella dimostrazione ([p. 27](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=27)) usano anche la forma con le parentesi, $f(i_r)$. Qui si usa $s(j)$ e $f(j)$ anche altrove, perché compare $f(j^*)$, che a pedici diventerebbe un pedice dentro un pedice.
### 2.2 Quale ordine? Tre ordini sbagliati
Lo schema è: considera i job in un certo ordine, e aggiungili a $S$ se sono compatibili con quelli già scelti. Le slide provano quattro ordini (slide [p. 4](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=4)):

| Ordine | Si considerano i job… | Funziona? |
|---|---|---|
| Earliest start time | per inizio crescente | no |
| Earliest finish time | per fine crescente | **sì** |
| Shortest interval | per durata crescente | no |
| Fewest conflicts | per numero di conflitti crescente | no |

Per dire che un ordine è sbagliato basta **un controesempio**: un'istanza concreta in cui il greedy con quell'ordine prende meno job dell'ottimo. Le slide disegnano i controesempi senza numeri (slide [p. 5](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=5)); qui ci sono con i numeri, come vanno scritti all'esame.

**Ordine per inizio.** Un job lungo L = [0, 9] e quattro job corti: a = [1, 2], b = [3, 4], c = [5, 6], d = [7, 8].

- Il greedy prende L, che inizia per primo. Tutti gli altri si sovrappongono a L e vengono scartati: **1 job**.
- L'ottimo prende a, b, c, d, compatibili tra loro: **4 job**.

![is ce inizio](assets/is_ce_inizio.png)

**Ordine per durata.** x = [0, 3], c = [2, 4], y = [3, 6].

- Il greedy prende c, il più corto. Si sovrappone sia a x sia a y, che vengono scartati: **1 job**.
- L'ottimo prende x e y. Sono compatibili: x finisce a 3 e y inizia a 3, e toccarsi non è sovrapporsi. **2 job**.

![is ce durata](assets/is_ce_durata.png)

**Ordine per numero di conflitti.** Serve un'istanza in cui il job con meno conflitti è proprio quello che rovina l'ottimo. È la figura della slide p. 5, con i numeri.

- L'istanza: una fila di quattro job disgiunti, B1 = [0, 2], B2 = [3, 5], B3 = [6, 8], B4 = [9, 11]; sopra, tre copie di [1, 4], una sola di m = [4, 7] e tre copie di [7, 10].
- I conflitti: m ne ha 2 (B2 e B3), B1 e B4 ne hanno 3, tutti gli altri 4.
- Il greedy prende m, che elimina B2 e B3; poi B1 e B4: **3 job**.
- L'ottimo prende B1, B2, B3, B4: **4 job**.

![p1, p2, p3 sono le tre copie di 1, 4; q1, q2, q3 le tre copie di 7, 10. B1 e B4 sono presi sia dal greedy sia dall'ottimo.](assets/is_ce_conflitti.png)
*p1, p2, p3 sono le tre copie di [1, 4]; q1, q2, q3 le tre copie di [7, 10]. B1 e B4 sono presi sia dal greedy sia dall'ottimo.*

Questo terzo controesempio è il più difficile da ricostruire. All'esame sono usciti i primi due; del terzo basta saper spiegare perché fallisce: il job con meno conflitti può stare proprio in mezzo a due job dell'ottimo.

**Perché funziona l'ordine per fine.** Ordinare per fine libera la risorsa il prima possibile, e così lascia il massimo spazio ai job che restano. *(extra, non da slide: la ragione intuitiva; la prova è in 2.4)*
### 2.3 L'algoritmo earliest-finish-time-first
Si scorrono i job in ordine crescente di fine, e si prende ogni job compatibile con l'**ultimo** job preso (slide [p. 6](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=6)).

```pseudo
\begin{algorithm}
\caption{Earliest-Finish-Time-First($J$) — insieme massimo di job compatibili}
\begin{algorithmic}
\State Ordina $J$ in ordine crescente di $f(j)$
\State $S \gets \emptyset$
\State $j^* \gets \text{nessuno}$ \Comment{ultimo job inserito in $S$}
\ForAll{$j \in J$ nell'ordine}
  \If{$j^* = \text{nessuno}$ o $s(j) \geq f(j^*)$}
    \State $S \gets S \cup \{j\}$
    \State $j^* \gets j$
  \EndIf
\EndFor
\State \Return $S$
\end{algorithmic}
\end{algorithm}
```

**Perché basta confrontarsi con l'ultimo job preso.** I job arrivano in ordine di fine, quindi l'ultimo preso, $j^*$, è quello che finisce più tardi fra quelli in $S$. Se il nuovo job inizia dopo la fine di $j^*$, inizia anche dopo la fine di tutti gli altri. Il controllo è un solo confronto, $s(j) \geq f(j^*)$, che costa $O(1)$ invece di $O(|S|)$ (slide [p. 26](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=26)).

**Complessità.** L'ordinamento costa $O(n \log n)$ (MergeSort o HeapSort, vedi [04 - Algoritmi di Ordinamento](../Modulo%20I/04%20-%20Algoritmi%20di%20Ordinamento.md)); la passata costa $O(n)$, un confronto per job. In tutto $O(n \log n)$, dominato dall'ordinamento.

**Esempio.** Gli otto job della slide p. 2, che sono anche quelli della demo (slide [pp. 7-25](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=7)). Ordinati per fine, l'ordine di lettura è B, C, A, E, D, F, G, H. Poi si scorre la lista una volta sola, tenendo $j^*$ = ultimo job preso.

| Passo | Job | Inizio | Fine | Confronto $s(j) \geq f(j^*)$ | Esito |
|---|---|---|---|---|---|
| 1 | B | 1 | 4 | è il primo | **preso**, $j^* = B$ |
| 2 | C | 3 | 5 | 3 ≥ 4? no | scartato |
| 3 | A | 0 | 6 | 0 ≥ 4? no | scartato |
| 4 | E | 4 | 7 | 4 ≥ 4? sì | **preso**, $j^* = E$ |
| 5 | D | 3 | 8 | 3 ≥ 7? no | scartato |
| 6 | F | 5 | 9 | 5 ≥ 7? no | scartato |
| 7 | G | 6 | 10 | 6 ≥ 7? no | scartato |
| 8 | H | 8 | 11 | 8 ≥ 7? sì | **preso**, $j^* = H$ |

![Le linee rosse segnano la fine dell'ultimo job preso; a destra il confronto di ogni passo.](assets/is_eft_esecuzione.png)
*Le linee rosse segnano la fine dell'ultimo job preso; a destra il confronto di ogni passo.*

Risultato: {B, E, H}, 3 job. È ottimo: in questa istanza non esistono 4 job a due a due compatibili. È la stessa soluzione della slide p. 25.
### 2.4 Perché è ottimo
L'idea: si mettono in fila, in ordine di fine, i job del greedy e quelli di una soluzione ottima. Il greedy **non resta mai indietro**: il suo 1° job finisce non più tardi del 1° dell'ottimo, il 2° non più tardi del 2°, e così via. Se l'ottimo avesse un job in più, quel job inizierebbe dopo la fine dell'ultimo job del greedy: il greedy l'avrebbe trovato libero e l'avrebbe preso.

La prova ha due pezzi: un lemma per induzione (slide [p. 27](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=27)) e un teorema per assurdo (slide [p. 28](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=28)). Notazione: $i_1, \ldots, i_k$ sono i job del greedy e $j_1, \ldots, j_m$ quelli di una soluzione ottima, entrambi in ordine di fine.

> [!quote] Lemma (slide p. 27)
> Per ogni $r = 1, \ldots, k$ vale $f(i_r) \leq f(j_r)$: il $r$-esimo job del greedy finisce non più tardi del $r$-esimo job dell'ottimo.

> [!check]- Dimostrazione del lemma, per induzione su $r$ — prova a scriverla prima di aprire
> **Caso base, $r = 1$.** Il greedy prende come primo job quello che finisce prima di tutti; $j_1$ è un job qualunque, quindi $f(i_1) \leq f(j_1)$.
>
> **Passo induttivo, $r > 1$.** Ipotesi: $f(i_{r-1}) \leq f(j_{r-1})$.
> 1. Nell'ottimo $j_r$ è compatibile con $j_{r-1}$, quindi $s(j_r) \geq f(j_{r-1})$.
> 2. Per l'ipotesi, $f(j_{r-1}) \geq f(i_{r-1})$; quindi $s(j_r) \geq f(i_{r-1})$.
> 3. Allora $j_r$ inizia dopo la fine di $i_{r-1}$, che fra i job già presi dal greedy è quello che finisce più tardi: $j_r$ è compatibile con tutti.
> 4. Quando il greedy sceglieva il suo $r$-esimo job, $j_r$ era quindi tra i candidati disponibili.
> 5. Il greedy prende sempre il candidato che finisce prima, perciò $f(i_r) \leq f(j_r)$. $\square$

![Il passo induttivo: j_r inizia dopo la fine di i{r-1} (linea tratteggiata), quindi era libero anche per il greedy.](assets/is_lemma_schema.png)
*Il passo induttivo: $j_r$ inizia dopo la fine di $i_{r-1}$ (linea tratteggiata), quindi era libero anche per il greedy.*

> [!quote] Teorema (slide p. 28)
> L'algoritmo earliest-finish-time-first è ottimo.

> [!check]- Dimostrazione del teorema, per assurdo — prova a scriverla prima di aprire
> 1. Supponiamo che il greedy non sia ottimo: $m > k$.
> 2. Il lemma con $r = k$ dà $f(i_k) \leq f(j_k)$.
> 3. Poiché $m > k$, l'ottimo ha un job in più, $j_{k+1}$, compatibile con $j_k$: $s(j_{k+1}) \geq f(j_k) \geq f(i_k)$.
> 4. Dunque $j_{k+1}$ è compatibile con tutti i job del greedy, che continuando a scorrere la lista l'avrebbe preso.
> 5. Contraddizione: il greedy non si sarebbe fermato a $k$ job. Quindi $m = k$. $\square$

![Se l'ottimo avesse un job in più, j{k+1} inizierebbe dopo la fine di i_k e sarebbe libero per il greedy.](assets/is_teorema_schema.png)
*Se l'ottimo avesse un job in più, $j_{k+1}$ inizierebbe dopo la fine di $i_k$ e sarebbe libero per il greedy.*
### 2.5 Le due tecniche di dimostrazione
*(extra, non da slide: le slide fanno «lemma + teorema per assurdo» senza dare un nome alla tecnica; i nomi vengono da Kleinberg-Tardos §4.1)* I nomi però compaiono nelle tracce: nella traccia del [12/09/2023](../../Materiale%20Didattico/Modulo%20II/Esami/2022-2023/scritto-2023-09-12-mod2-testo.pdf) un'affermazione parla di *Exchange Argument*. Conviene riconoscerli.

**Greedy stays ahead, «il greedy non resta mai indietro».** Si sceglie una misura dei progressi passo per passo e si dimostra per induzione che il greedy è sempre almeno avanti quanto l'ottimo; all'ultimo passo se ne ricava che è ottimo. È esattamente la prova di 2.4: la misura è «quando finisce il $r$-esimo job». Si usa quando la soluzione cresce un pezzo alla volta.

**Exchange argument, «scambio dopo scambio».** Si prende una soluzione ottima qualunque e la si trasforma, un piccolo scambio alla volta, nella soluzione del greedy, senza mai peggiorarla. Alla fine il greedy vale quanto l'ottimo.

Un esempio sullo stesso problema. Prendi una soluzione ottima. Il suo primo job $j_1$ non finisce prima di $i_1$, perché il greedy ha preso il job che finisce prima di tutti. Sostituisci $j_1$ con $i_1$: finisce prima, quindi resta compatibile con $j_2, j_3, \ldots$, e il numero di job non cambia. Hai di nuovo una soluzione ottima, che ora comincia come quella del greedy. Ripetendo lo scambio sul secondo job, poi sul terzo, l'ottimo diventa la soluzione del greedy.

Lo ritroverai nella dimostrazione della proprietà del taglio per i [minimi alberi ricoprenti](03%20-%20Minimum%20Spanning%20Tree.md), e nei problemi di scheduling con penalità (minimize lateness).
## 3. Interval Partitioning
Ora le lezioni vanno fatte **tutte**, e ognuna ha un orario fisso. La domanda è quante **aule** servono, al minimo. La risposta sta in un numero solo: il momento più affollato della giornata. Se alle 9:30 ci sono 3 lezioni in corso insieme, servono almeno 3 aule. Il greedy giusto prende le lezioni in ordine di inizio e apre un'aula nuova solo quando tutte quelle aperte sono occupate.
### 3.1 Il problema

> [!quote] Definizione — Interval Partitioning (slide p. 32)
> **Input:** un insieme di $n$ intervalli $I_1, \ldots, I_n$; l'intervallo $I_i$ ha tempo di inizio $s_i$ e tempo di fine $f_i$.
>
> **Soluzione ammissibile:** una partizione degli intervalli in sottoinsiemi $C_1, \ldots, C_d$, detti **classi** o **aule**, tali che ogni $C_i$ contiene solo intervalli mutualmente compatibili.
>
> **Misura (da minimizzare):** il numero di classi $d$.

Il problema modella l'assegnazione delle lezioni alle aule: gli orari sono fissi, e si vuole usare il minor numero di aule (slide [p. 32](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=32)).

![L'esempio delle slide: 10 lezioni dalle 9:00 alle 16:30 sistemate in 4 aule. È valido, ma non ottimo: la stessa istanza si serve con 3 aule (slide 01_Interval_scheduling_2025.pdf#page=30|pp. 30-31).](assets/ip_istanza_4_aule_it.png)
*L'esempio delle slide: 10 lezioni dalle 9:00 alle 16:30 sistemate in 4 aule. È valido, ma non ottimo: la stessa istanza si serve con 3 aule (slide [pp. 30-31](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=30)).*
### 3.2 La profondità: quante aule servono almeno
In ogni istante, quante lezioni sono **in corso insieme**? Il massimo di questo conteggio si chiama **profondità**, e si scoprirà che è esattamente il numero di aule che servono.

![A sinistra il picco: nell'istante 3,5 le tre lezioni sono in corso insieme, profondità 3. A destra due lezioni che si toccano senza sovrapporsi: profondità 1.](assets/ip_depth_esempi.png)
*A sinistra il picco: nell'istante 3,5 le tre lezioni sono in corso insieme, profondità 3. A destra due lezioni che si toccano senza sovrapporsi: profondità 1.*

> [!quote] Definizione — Profondità (slide p. 49)
> La **profondità** (*depth*) di un insieme di intervalli **aperti** è il massimo numero di intervalli che contengono uno stesso punto.

In formula *(nostra: la slide lo dice a parole)*: $\text{depth} = \max_{t} |\{I_i : s_i < t < f_i\}|$.

**Perché intervalli aperti.** [1, 3] e [3, 5] si toccano nell'istante 3, ma una finisce quando l'altra comincia: possono stare nella stessa aula. Con gli intervalli aperti nessun istante sta dentro entrambe, e il conteggio torna con la compatibilità. La convenzione semiaperta $[s_i, f_i)$ dà lo stesso valore. La slide p. 31 lo dice in una riga: gli intervalli sono aperti, quindi alle 14:00 bastano 3 aule.

> [!quote] Proprietà — Limite inferiore (slide p. 49)
> Qualunque soluzione usa almeno $\text{depth}$ aule.

Il motivo: nell'istante più affollato quelle lezioni sono tutte in corso insieme, e due lezioni contemporanee non possono stare nella stessa aula. Il limite non dipende dall'algoritmo: vale per ogni soluzione possibile.

**La profondità non è il numero di conflitti.** Guarda un solo istante e conta quante lezioni sono in corso lì; non conta quante coppie si sovrappongono in tutta la giornata. Per esempio [1, 4], [2, 5] e [3, 6] sono in corso tutte e tre nell'istante 3,5: profondità 3.
### 3.3 Quale ordine? E quale aula?
Lo schema delle slide è: si considerano le lezioni in un ordine naturale; si assegna ogni lezione a un'aula libera («quale?»); se non ce n'è nessuna, si apre un'aula nuova (slide [p. 33](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=33)).

L'ordine giusto è **per tempo di inizio**. Gli altri tre (per fine, per durata, per numero di conflitti) hanno controesempi: la slide [p. 34](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=34) ne disegna uno per ciascuno, senza numeri, con il greedy che apre 3 aule dove ne bastano 2.

> [!warning] Il «quale?» della slide conta
> Quando più aule sono libere, lo schema non dice quale usare. Con l'ordine **per inizio** la scelta non conta: la prova in 3.5 vale per qualunque aula. Con l'ordine **per fine** la scelta conta: il controesempio qui sotto funziona solo se la lezione va nell'aula «sbagliata». Nella risposta va quindi detta la regola di scelta.

*(I numeri dei controesempi sono nostri e sono verificati con un programma che prova tutte le scelte possibili. La regola «l'aula che si è liberata prima» viene dall'implementazione della slide p. 48, pensata per l'ordine per inizio: applicarla all'ordine per fine è una nostra estensione.)*

**Ordine per fine.** A = [0, 4], B = [1, 2], C = [3, 7], D = [5, 6]. Profondità 2, quindi bastano 2 aule. Ordine per fine: B, A, D, C.

1. B apre l'aula 1.
2. A inizia a 0 e si sovrappone a B: apre l'aula 2.
3. D inizia a 5 e sta in tutte e due le aule. Con la regola «l'aula che si è liberata prima» va nell'aula 1.
4. C inizia a 3: si sovrappone a D nell'aula 1 e ad A nell'aula 2. Apre l'**aula 3**.

Il greedy usa 3 aule, l'ottimo 2: {B, C} e {A, D}. Se al passo 3 D andasse nell'aula 2, C entrerebbe nell'aula 1 e il greedy userebbe 2 aule.

![ip ce fine](assets/ip_ce_fine.png)

**Ordine per durata.** A = [0, 1], B = [3, 5], C = [0, 3], D = [1, 5]. Profondità 2. Ordine per durata: A (1), B (2), C (3), D (4).

1. A apre l'aula 1; B non si sovrappone ad A e va nell'aula 1.
2. C si sovrappone ad A: apre l'aula 2.
3. D si sovrappone a B nell'aula 1 e a C nell'aula 2: apre l'**aula 3**.

Il greedy usa 3 aule, l'ottimo 2: {A, D} e {C, B}. Qui la scelta dell'aula non conta: a ogni passo c'è al massimo un'aula libera.

![ip ce durata](assets/ip_ce_durata.png)

**Ordine per numero di conflitti.** A = [0, 1], B = [2, 3], C = [0, 2], D = [1, 3]. Profondità 2. A e B hanno 1 conflitto ciascuno, C e D ne hanno 2: ci sono pareggi, e lo schema non dice come risolverli. L'ordine A, B, C, D è ammesso.

1. A apre l'aula 1; B non si sovrappone ad A e va nell'aula 1.
2. C si sovrappone ad A: apre l'aula 2.
3. D si sovrappone a B nell'aula 1 e a C nell'aula 2: apre l'**aula 3**.

Il greedy usa 3 aule, l'ottimo 2: {A, D} e {C, B}.

![ip ce conflitti](assets/ip_ce_conflitti.png)
### 3.4 L'algoritmo earliest-start-time-first
Si scorrono le lezioni in ordine di inizio. Ogni lezione va in un'aula libera qualunque; se non ce n'è, si apre un'aula nuova (slide [p. 35](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=35)).

```pseudo
\begin{algorithm}
\caption{Earliest-Start-Time-First($J$) — partiziona $J$ nel minimo numero di classi}
\begin{algorithmic}
\State Ordina $J$ in ordine crescente di $s(j)$
\State $d \gets 0$ \Comment{numero di classi allocate}
\ForAll{$j \in J$ nell'ordine}
  \If{esiste una classe $k$ compatibile con la lezione $j$}
    \State Schedula la lezione $j$ nella classe $k$
  \Else
    \State $d \gets d + 1$
    \State Schedula la lezione $j$ nella nuova classe $d$
  \EndIf
\EndFor
\State \Return $\text{schedule}$
\end{algorithmic}
\end{algorithm}
```

**Implementazione e complessità** (slide [p. 48](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=48)). Le aule stanno in una [coda con priorità (min-heap)](../Modulo%20I/07%20-%20Code%20con%20Priorit%C3%A0%20e%20Heap.md), con chiave = l'ora in cui finisce l'ultima lezione dell'aula.

- **FIND-MIN** trova l'aula che si libera prima: se si libera entro l'inizio della lezione, la lezione va lì; altrimenti tutte le aule sono occupate.
- **INSERT** apre un'aula nuova.
- **INCREASE-KEY** aggiorna l'aula appena usata con la fine della nuova lezione.

Sono $O(n)$ operazioni sulla coda, ognuna $O(\log n)$: in tutto $O(n \log n)$, più $O(n \log n)$ per l'ordinamento. Questa implementazione sceglie sempre l'aula che si è liberata prima; la slide lo annota come osservazione, e la scelta non cambia la correttezza.

**Esempio.** Le 10 lezioni delle slide, prese in ordine di inizio (demo, slide [pp. 36-47](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=36)). Risultato: aula 1 = a, e, h; aula 2 = b, g, i; aula 3 = c, d, f, j.

![Alle 9:30 a, b e c sono in corso insieme: profondità 3, e l'algoritmo usa proprio 3 aule (la stessa figura è a p. 49).](assets/ip_depth_3_aule_it.png)
*Alle 9:30 a, b e c sono in corso insieme: profondità 3, e l'algoritmo usa proprio 3 aule (la stessa figura è a p. 49).*

Che usi esattamente tante aule quanta è la profondità non è un caso di questa istanza: è l'uguaglianza dimostrata qui sotto.
### 3.5 Perché è ottimo
L'idea, in due disuguaglianze:

- **Nessuno fa meglio della profondità**: nel momento più affollato ogni lezione in corso vuole un'aula sua.
- **Il greedy non fa peggio della profondità**: quando apre l'aula numero $d$, tutte le $d-1$ aule aperte hanno una lezione in corso; con la nuova lezione sono $d$ lezioni insieme, quindi la profondità è almeno $d$.

Prima un'osservazione (slide [p. 50](../../Materiale%20Didattico/Modulo%20II/Slide/01_Interval_scheduling_2025.pdf#page=50)): l'algoritmo non mette mai due lezioni incompatibili nella stessa aula, perché una lezione entra in un'aula solo se è compatibile con quelle già dentro.

> [!quote] Teorema (slide p. 50)
> L'algoritmo earliest-start-time-first è ottimo: usa esattamente $\text{depth}$ aule.

> [!check]- Dimostrazione — prova a scriverla prima di aprire
> Sia $d$ il numero di aule usate dall'algoritmo. Per l'osservazione, la soluzione è valida.
>
> **Parte A, $d \geq \text{depth}$.** Per il limite inferiore ogni soluzione valida usa almeno $\text{depth}$ aule; quella dell'algoritmo è valida, quindi $d \geq \text{depth}$.
>
> **Parte B, $\text{depth} \geq d$.**
> 1. Sia $j$ la lezione che fa aprire l'aula $d$, l'ultima.
> 2. L'algoritmo apre un'aula nuova solo se $j$ è incompatibile con una lezione in ognuna delle altre $d-1$ aule: ognuna di quelle lezioni finisce dopo $s(j)$.
> 3. Le lezioni arrivano in ordine di inizio, quindi ognuna di quelle lezioni è iniziata non dopo $s(j)$.
> 4. Nell'istante $s(j) + \epsilon$ ci sono quindi $d$ lezioni in corso insieme: le $d-1$ e $j$. L'$\epsilon$ serve perché gli intervalli sono aperti.
> 5. Per definizione di profondità, $\text{depth} \geq d$. $\square$
>
> **Conclusione.** $d = \text{depth}$: l'algoritmo usa il minimo numero di aule possibile. $\square$

![La Parte B: quando j fa aprire l'aula d, in ognuna delle d-1 aule c'è una lezione iniziata prima di s(j) che finisce dopo.](assets/ip_dimostrazione_parte_b.png)
*La Parte B: quando $j$ fa aprire l'aula $d$, in ognuna delle $d-1$ aule c'è una lezione iniziata prima di $s(j)$ che finisce dopo.*
## 4. Riepilogo
| Problema | Obiettivo | Ordine giusto | Struttura di supporto | Costo |
|---|---|---|---|---|
| Interval Scheduling | massimo numero di job | per **fine** | nessuna, solo $j^*$ | $O(n \log n)$ |
| Interval Partitioning | minimo numero di aule | per **inizio** | min-heap delle aule | $O(n \log n)$ |

**Perché i due problemi ordinano in modo diverso** *(extra, non da slide)*. In Interval Scheduling la risorsa è una sola e si vogliono accettare più job possibile: conviene liberarla il prima possibile, quindi si guarda chi finisce prima. In Interval Partitioning le lezioni si fanno tutte e si vogliono usare meno aule: si procede in ordine di inizio e si conta quante lezioni devono stare insieme. Il picco, la profondità, è il numero minimo di aule, e il greedy lo raggiunge esattamente.
## 5. Come si porta all'esame
Allo scritto questi due problemi escono nell'Es. 2: in 9 tracce su 27, più una volta nell'Es. 1. La forma è quasi sempre la stessa: definizione, poi controesempio a un ordine sbagliato (o l'ordine giusto), poi dimostrazione. Le domande una per una, con le risposte modello, sono nella palestra [Esercizi 01 - Greedy e Interval Scheduling](../../Esercizi/Modulo%20II/01%20-%20Greedy%20e%20Interval%20Scheduling%20%28Esercizi%29.md).

Le risposte qui sotto sono nostre: il professore non pubblica soluzioni, e non sappiamo con certezza cosa premia in correzione. Sono costruite sulle slide.
### 5.1 Lo schema di ogni risposta
| Cosa chiede | Righe | Cosa ci va, in quest'ordine |
|---|---|---|
| Definizione | 5 | input; soluzione ammissibile, con la compatibilità scritta come formula; misura, dicendo se si massimizza o si minimizza |
| Ordine giusto | 1-2 | il criterio in una frase |
| Controesempio | 3-5 | istanza con i numeri; cosa fa il greedy; cosa fa l'ottimo; i due conteggi a confronto. Per IP anche la profondità e la regola di scelta dell'aula |
| Dimostrazione | 10 | i passi chiave in ordine, una riga ciascuno, e la conclusione |
| Algoritmo e complessità | 5 | ordine, passata, struttura di supporto, costo di ogni fase, costo totale |
### 5.2 Due esercizi interi, scritti come sul foglio
**Interval Scheduling**, Es. 2 della traccia del [21/01/2025](../../Materiale%20Didattico/Modulo%20II/Esami/2023-2024/scritto-2025-01-21-mod2-testo.pdf).

*A. «Si definisca formalmente IS.» (Max 5 righe)*

Input: $n$ intervalli $I_1, \ldots, I_n$; $I_i$ ha inizio $s_i$ e fine $f_i$.
Soluzione ammissibile: un sottoinsieme $S$ di intervalli a due a due compatibili, cioè per ogni $I_i, I_j \in S$ vale $f_i \leq s_j$ oppure $f_j \leq s_i$.
Misura: $|S|$, da massimizzare.

*B. «Si definisca il criterio di ordinamento degli intervalli che porta all'algoritmo greedy corretto.» (Max 2 righe)*

Si considerano gli intervalli in ordine crescente di tempo di fine, e si prende ogni intervallo compatibile con quelli già presi.

*C. «Si dimostri a grandi linee perché l'algoritmo del punto (B) trova sempre una soluzione ottima del problema.» (Max 10 righe)*

Siano $i_1, \ldots, i_k$ gli intervalli del greedy e $j_1, \ldots, j_m$ quelli di una soluzione ottima, in ordine di fine.
Lemma: per ogni $r \leq k$, $f(i_r) \leq f(j_r)$. Per $r = 1$ vale perché il greedy prende l'intervallo che finisce prima.
Per $r > 1$: $s(j_r) \geq f(j_{r-1}) \geq f(i_{r-1})$ per ipotesi induttiva, quindi $j_r$ era disponibile per il greedy, che ha preso quello che finisce prima: $f(i_r) \leq f(j_r)$.
Teorema: se fosse $m > k$, per il lemma $s(j_{k+1}) \geq f(j_k) \geq f(i_k)$, quindi $j_{k+1}$ sarebbe compatibile con tutto il greedy, che l'avrebbe preso. Contraddizione: $m = k$.

**Interval Partitioning**, Es. 2 della traccia del [22/09/2026](../../Materiale%20Didattico/Modulo%20II/Esami/2025-2026/scritto-2026-09-22-mod2-testo.pdf), identico a quello del [30/06/2026](../../Materiale%20Didattico/Modulo%20II/Esami/2025-2026/scritto-2026-06-30-mod2-testo.pdf).

*1. «Si definisca formalmente il problema.» (Max 5 righe)*

Input: $n$ intervalli $I_1, \ldots, I_n$; $I_i$ ha inizio $s_i$ e fine $f_i$.
Soluzione ammissibile: una partizione degli intervalli in classi $C_1, \ldots, C_d$ tale che gli intervalli di ogni classe siano a due a due compatibili: per $I_i, I_j$ nella stessa classe, $f_i \leq s_j$ oppure $f_j \leq s_i$.
Misura: il numero di classi $d$, da minimizzare.

*2. «Si mostri che l'algoritmo greedy che ordina gli intervalli per tempo di fine non trova sempre la soluzione ottima.» (Max 5 righe)*

Istanza: $A = [0,4]$, $B = [1,2]$, $C = [3,7]$, $D = [5,6]$; profondità 2, l'ottimo usa 2 classi: $\{B, C\}$ e $\{A, D\}$.
Ordine per fine: $B, A, D, C$. $B$ apre la classe 1; $A$ si sovrappone a $B$ e apre la classe 2.
$D$ sta in entrambe; scegliendo la classe che si è liberata prima va nella classe 1.
$C$ si sovrappone a $D$ nella classe 1 e ad $A$ nella classe 2: apre una terza classe.
Il greedy usa 3 classi contro le 2 ottime: non è sempre ottimo.

*3. «Si argomenti sulla correttezza dell'algoritmo greedy che ordina gli intervalli per tempo di inizio.» (Max 10 righe)*

Sia $d$ il numero di classi aperte dal greedy e $\text{depth}$ il massimo numero di intervalli aperti che contengono uno stesso punto.
Il greedy mette un intervallo in una classe solo se è compatibile con quelli già dentro: la soluzione è ammissibile.
($d \geq \text{depth}$) Nel punto di massima sovrapposizione ci sono $\text{depth}$ intervalli in corso, che devono stare in classi diverse: ogni soluzione, anche quella del greedy, usa almeno $\text{depth}$ classi.
($\text{depth} \geq d$) Sia $j$ l'intervallo che fa aprire la classe $d$: è incompatibile con un intervallo in ognuna delle altre $d-1$ classi, e ognuno di questi finisce dopo $s_j$.
Gli intervalli sono ordinati per inizio, quindi ognuno di essi è iniziato non dopo $s_j$.
Nell'istante $s_j + \epsilon$ sono quindi in corso $d$ intervalli, e $\text{depth} \geq d$.
Allora $d = \text{depth}$, il minimo possibile: il greedy è ottimo.
### 5.3 Gli errori che costano punti
**Nelle definizioni.** Scrivere «non si sovrappongono» senza la formula $f_i \leq s_j$ oppure $f_j \leq s_i$; dimenticare se la misura si massimizza (IS) o si minimizza (IP).

**Nei controesempi.**
- Descrivere l'idea a parole («un job lungo blocca tutto») senza un'istanza con i numeri: non è un controesempio.
- Non chiudere con il confronto: quanti job o aule usa il greedy, quanti l'ottimo.
- In IP con l'ordine per fine, non dire in quale aula va la lezione quando ce n'è più di una libera: con l'altra scelta il greedy trova l'ottimo, e il controesempio cade.
- Contare come sovrapposti due intervalli che si toccano, come [0, 1] e [1, 3]: possono stare nella stessa aula.

**Sulla profondità.** Usare intervalli chiusi, e contare la profondità sbagliata; confonderla con il numero di conflitti.

**Nelle dimostrazioni.**
- In IS, dire che il greedy è ottimo «perché sceglie sempre il migliore»: serve il lemma $f(i_r) \leq f(j_r)$, con il caso base.
- In IP, fare solo $d \geq \text{depth}$: dice solo che nessuno fa meglio della profondità. Quella che prova l'ottimalità del greedy è $\text{depth} \geq d$.
- Scambiare gli ordini: IS si ordina per **fine**, IP per **inizio**.

**In generale.** Sforare il limite di righe. Prima si scrivono i passi chiave, poi, se resta spazio, i dettagli.
### 5.4 Dove è uscito
**Interval Scheduling**
- [22/06/2022](../../Materiale%20Didattico/Modulo%20II/Esami/2021-2022/scritto-2022-06-22-mod2-testo.pdf): ordine giusto, controesempio per durata, proprietà chiave (il lemma).
- [12/09/2023](../../Materiale%20Didattico/Modulo%20II/Esami/2022-2023/scritto-2023-09-12-mod2-testo.pdf): Es. 1, affermazioni; una cita l'*Exchange Argument*.
- [19/02/2024](../../Materiale%20Didattico/Modulo%20II/Esami/2022-2023/scritto-2024-02-19-mod2-testo.pdf): definizione, controesempio per durata, ordine giusto, idea della dimostrazione.
- [21/01/2025](../../Materiale%20Didattico/Modulo%20II/Esami/2023-2024/scritto-2025-01-21-mod2-testo.pdf): definizione, ordine giusto, idea della dimostrazione.
- [20/07/2026](../../Materiale%20Didattico/Modulo%20II/Esami/2025-2026/scritto-2026-07-20-mod2-testo.pdf): definizione, controesempio per inizio, idea della dimostrazione.

**Interval Partitioning**
- [28/09/2022](../../Materiale%20Didattico/Modulo%20II/Esami/2021-2022/scritto-2022-09-28-mod2-testo.pdf) e [18/02/2025](../../Materiale%20Didattico/Modulo%20II/Esami/2023-2024/scritto-2025-02-18-mod2-testo.pdf): definizione, profondità e il suo ruolo.
- [09/09/2025](../../Materiale%20Didattico/Modulo%20II/Esami/2024-2025/scritto-2025-09-09-mod2-testo.pdf): definizione, controesempio per fine, descrizione dell'algoritmo e complessità.
- [30/06/2026](../../Materiale%20Didattico/Modulo%20II/Esami/2025-2026/scritto-2026-06-30-mod2-testo.pdf) e [22/09/2026](../../Materiale%20Didattico/Modulo%20II/Esami/2025-2026/scritto-2026-09-22-mod2-testo.pdf): definizione, controesempio per fine, correttezza dell'ordine per inizio.
