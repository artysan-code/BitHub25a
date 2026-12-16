---
tags:
  - algoritmi
  - alberi-ricerca
slide: "9"
capitolo: "Demetrescu cap. 6"
---
# Alberi di Ricerca BST e AVL
Il problema del [dizionario](05%20-%20Strutture%20Dati%20Elementari%20e%20Dizionari.md) — implementare efficientemente le operazioni `search`, `insert` e `delete` — si risolve in modo elegante con strutture ad albero. L'idea di fondo è duplice: definire un **albero binario di ricerca (BST)** tale che ogni operazione costi $O(\text{altezza})$, e poi garantire che l'altezza resti sempre $O(\log n)$ tramite il meccanismo di auto-bilanciamento degli **alberi AVL**. Il risultato è un dizionario con tutte le operazioni garantite in $O(\log n)$ nel senso della [notazione asintotica](02%20-%20Notazioni%20Asintotiche.md).
## Alberi Binari di Ricerca (BST)
> [!quote] Definizione — Albero Binario di Ricerca (BST)
> Un **albero binario di ricerca** è un albero binario in cui ogni nodo $v$ contiene un elemento `elem(v)` con chiave `chiave(v)` presa da un dominio totalmente ordinato, e vale la seguente **proprietà di ricerca**:
> - le chiavi nel **sottoalbero sinistro** di $v$ sono $\le$ `chiave(v)`;
> - le chiavi nel **sottoalbero destro** di $v$ sono $>$ `chiave(v)`.

La convenzione del prof. Gualà pone le chiavi **uguali a sinistra**: un nodo con chiave $k$ ha a sinistra le chiavi $\le k$ e a destra le chiavi $> k$. Questa scelta deve essere rispettata coerentemente in tutte le operazioni.
### Proprietà chiave: visita in ordine simmetrico
La **visita in ordine simmetrico** (sinistra → radice → destra) di un BST restituisce le chiavi in ordine crescente. Si dimostra per induzione sull'altezza $h$:
- **Caso base** $h = 1$: i due figli $u$ e $v$ soddisfano `chiave(u) ≤ chiave(r) < chiave(v)` per la proprietà di ricerca.
- **Passo induttivo**: supposta la correttezza per altezza $< h$, il sottoalbero sinistro (altezza $h - 1$) produce chiavi $\le$ `chiave(r)` in ordine crescente, il sottoalbero destro (altezza $h - 1$) produce chiavi $>$ `chiave(r)` in ordine crescente; concatenando si ottiene la sequenza ordinata.

Esempio di BST con $n = 11$ nodi:

```
    ____15___
   /         \
  _6        18_
 /  \      /   \
 3  7__   17  20
/ \    \
2 4   13
     /
     9
Visita simmetrica: 2 3 4 6 7 9 13 15 17 18 20
```

> [!question] Domanda tipica d'esame
> **D:** Come si usa un BST per ottenere una sequenza ordinata? **R:** Si esegue una **visita in ordine simmetrico** (sinistra → radice → destra): la proprietà di ricerca garantisce che i nodi vengano visitati in ordine crescente di chiave, con costo $\Theta(n)$.
### Operazioni di ricerca
Tutte le operazioni del dizionario su un BST costano $O(h)$ dove $h$ è l'altezza dell'albero.
#### Search
Si traccia un cammino dalla radice verso il basso. Ad ogni nodo $v$ si confronta la chiave cercata $k$ con `chiave(v)`:
- se $k =$ `chiave(v)` si restituisce il nodo corrente (trovato);
- se $k <$ `chiave(v)` si prosegue a sinistra;
- se $k >$ `chiave(v)` si prosegue a destra;
- se il nodo corrente è `null`, la chiave non è presente.

```pseudo
\begin{algorithm}
\caption{Search($T, k$) — ricerca la chiave $k$ nel BST $T$}
\begin{algorithmic}
\State $curr \gets T.radice$
\While{$curr \neq null$ e $k \neq chiave(curr)$}
  \If{$k \leq chiave(curr)$}
    \State $curr \gets curr.sx$
  \Else
    \State $curr \gets curr.dx$
  \EndIf
\EndWhile
\State \Return $curr$
\end{algorithmic}
\end{algorithm}
```
#### Minimo e Massimo
Grazie alla proprietà di ricerca, il **minimo** si trova seguendo sempre i puntatori sinistri fino al nodo più a sinistra; il **massimo** seguendo i puntatori destri.

```pseudo
\begin{algorithm}
\caption{Min($u$) — nodo con chiave minima nel sottoalbero di $u$}
\begin{algorithmic}
\State $curr \gets u$
\While{$curr.sx \neq null$}
  \State $curr \gets curr.sx$
\EndWhile
\State \Return $curr$
\end{algorithmic}
\end{algorithm}
```

`max(nodo u)` è simmetrica: si segue il puntatore destro.
#### Successore e Predecessore
Il **successore** di un nodo $u$ è il nodo con la minima chiave strettamente maggiore di `chiave(u)`. Si individuano due casi:
- **Caso 1 — $u$ ha figlio destro:** il successore è `min(u.dx)` (il minimo del sottoalbero destro).
- **Caso 2 — $u$ non ha figlio destro:** si risale verso la radice finché non si incontra il primo antenato $p$ di cui $u$ è nel sottoalbero **sinistro**; $p$ è il successore.

```
    _____15___                 suc(6): caso 1, minimo del sottoalbero destro (8 → 7) = 7
   /          \               suc(8): caso 1, minimo del sottoalbero destro (13 → 9) = 9
  _6_        18_              suc(13): caso 2, 13 è figlio destro di 8, 8 è figlio destro di 6,
 /   \      /   \                      6 è figlio sinistro di 15 → suc = 15
 3   8__   17  20
/ \ /   \
2 4 7  13
      /
      9
```

```pseudo
\begin{algorithm}
\caption{Successore($u$) — restituisce il successore del nodo $u$}
\begin{algorithmic}
\If{$u.dx \neq null$}
  \State \Return \Call{Min}{$u.dx$}
\EndIf
\State $p \gets u.padre$
\While{$p \neq null$ e $u = p.dx$}
  \State $u \gets p$
  \State $p \gets p.padre$
\EndWhile
\State \Return $p$
\end{algorithmic}
\end{algorithm}
```

Il **predecessore** è simmetrico: massimo del sottoalbero sinistro se esiste, altrimenti primo antenato di cui il nodo è figlio destro.
### Operazioni di modifica
#### Insert
Il nuovo elemento viene inserito sempre come **foglia**, simulando una ricerca con la chiave da inserire per individuare la posizione corretta.

1. Creare un nuovo nodo $u$ con `elem = e`, `chiave = k`.
2. Simulare `search(k)` tenendo traccia del padre $v$ dell'ultimo nodo visitato.
3. Appendere $u$ come figlio sinistro di $v$ se $k \le$ `chiave(v)`, altrimenti come figlio destro.

```pseudo
\begin{algorithm}
\caption{Insert($T, e, k$) — inserisce l'elemento $e$ con chiave $k$ nel BST $T$}
\begin{algorithmic}
\State $u \gets$ nuovo nodo con $elem = e$, $chiave = k$
\State $padre \gets null$, $curr \gets T.radice$
\While{$curr \neq null$}
  \State $padre \gets curr$
  \If{$k \leq chiave(curr)$}
    \State $curr \gets curr.sx$
  \Else
    \State $curr \gets curr.dx$
  \EndIf
\EndWhile
\State $u.padre \gets padre$
\If{$padre = null$}
  \State $T.radice \gets u$ \Comment{albero era vuoto}
\ElsIf{$k \leq chiave(padre)$}
  \State $padre.sx \gets u$
\Else
  \State $padre.dx \gets u$
\EndIf
\end{algorithmic}
\end{algorithm}
```

> [!info] Coerenza con la convenzione sx $\le$, dx $>$
> Alle righe 5 e 9 la condizione è $k \le$ `chiave(curr)`: chiavi uguali vanno a **sinistra**. Questo è coerente con la proprietà di ricerca (sottoalbero sinistro $\le$ chiave del nodo).

Correttezza: per costruzione ogni antenato di $u$ lo contiene nel sottoalbero corretto.

Esempio — `insert(e, 8)` nell'albero `[15, 6, 18, 3, 9, 17, 20, 2, 4, 7, 13, 10]`: il cammino è 15, 6, 9, 7 (8 ≤ 15, 8 ≤ 6 è falso quindi destra, 8 ≤ 9, 8 > 7) e 8 diventa figlio destro di 7.
```
Prima:                Dopo:
    ______15___           _______15___
   /           \         /            \
  _6_         18_       _6__         18_
 /   \       /   \     /    \       /   \
 3   9___   17  20     3   _9___   17  20
/ \ /    \            / \ /     \
2 4 7   13            2 4 7    13
       /                   \  /
      10                   8 10
```
#### Delete
La cancellazione distingue tre casi in base al numero di figli del nodo $u$ da rimuovere:

**Caso 1 — $u$ è una foglia:** si rimuove direttamente aggiornando il puntatore del padre a `null`.

**Caso 2 — $u$ ha un solo figlio:** si "scavalca" $u$ collegando il padre direttamente all'unico figlio.

**Caso 3 — $u$ ha due figli:** non si può rimuovere $u$ direttamente. Si individua il **predecessore** (o successore) $v$ di $u$ — che ha al più un figlio — si copia il contenuto di $v$ in $u$, e si rimuove fisicamente $v$ (che ricade nei casi 1 o 2).

Esempio — `delete(3)` nell'albero `[15, 6, 18, 3, 9, 17, 20, 2, 4, 7, 13, 5, 10]`, dove il nodo 3 ha due figli (2 e 4). Successore di 3 = 4 (minimo del sottoalbero destro, che ha un figlio destro 5); predecessore di 3 = 2:
```
Prima:                 Con il successore:    Con il predecessore:
     ______15___           ______15___           ______15___
    /           \         /           \         /           \
  __6_         18_       _6_         18_      __6_         18_
 /    \       /   \     /   \       /   \    /    \       /   \
 3    9___   17  20     4   9___   17  20    2    9___   17  20
/ \  /    \            / \ /    \             \  /    \
2 4  7   13            2 5 7   13             4  7   13
   \    /                     /                \    /
   5   10                    10                5   10
```
Con il successore: la chiave 4 viene copiata in $u$ e il nodo fisico 4 sparisce, sostituito dal suo unico figlio 5. Con il predecessore: la chiave 2 viene copiata in $u$ e la foglia 2 sparisce.

```pseudo
\begin{algorithm}
\caption{Delete($T, u$) — rimuove il nodo $u$ dal BST $T$}
\begin{algorithmic}
\If{$u.sx = null$ o $u.dx = null$}
  \State $y \gets u$ \Comment{0 o 1 figlio: rimuovi $u$}
\Else
  \State $y \gets$ \Call{Successore}{$u$} \Comment{2 figli: rimuovi il successore}
\EndIf
\State \Comment{$y$ è il nodo da rimuovere fisicamente (ha al più 1 figlio)}
\If{$y.sx \neq null$}
  \State $x \gets y.sx$
\Else
  \State $x \gets y.dx$
\EndIf
\If{$x \neq null$}
  \State $x.padre \gets y.padre$
\EndIf
\If{$y.padre = null$}
  \State $T.radice \gets x$
\ElsIf{$y = y.padre.sx$}
  \State $y.padre.sx \gets x$
\Else
  \State $y.padre.dx \gets x$
\EndIf
\If{$y \neq u$}
  \State copia $elem$ e $chiave$ di $y$ in $u$ \Comment{caso 3: copia il contenuto}
\EndIf
\end{algorithmic}
\end{algorithm}
```
### Analisi del costo
> [!warning] Il problema del bilanciamento
> Tutte le operazioni sul BST costano $O(h)$, dove $h$ è l'altezza dell'albero.
> - **BST bilanciato (completo):** $h = \Theta(\log n) \Rightarrow$ operazioni in $O(\log n)$.
> - **BST degenere (lista):** $h = \Theta(n) \Rightarrow$ operazioni in $O(n)$, pessime quanto una lista.
>
> Il caso degenere si verifica ad esempio inserendo chiavi già in ordine crescente: ogni nodo diventa figlio destro del precedente, producendo un albero "linearizzato". La soluzione è garantire strutturalmente che $h = O(\log n)$ — ed è qui che entrano gli **alberi AVL**.

> [!question] Domanda tipica d'esame
> **D:** Qual è il costo di `search` su un BST? Quando è peggiore? **R:** Il costo è $O(h)$ dove $h$ è l'altezza. Nel **caso peggiore** — albero degenere ottenuto inserendo elementi già ordinati — $h = \Theta(n)$ e la ricerca costa $O(n)$ come in una lista. Nel caso di albero bilanciato $h = \Theta(\log n)$.
## Alberi AVL
Gli **alberi AVL** (Adel'son-Vel'skii e Landis, 1962) sono BST che si auto-bilanciano dopo ogni inserimento o cancellazione, garantendo $h = O(\log n)$ sempre.

> [!quote] Definizione — Fattore di bilanciamento
> Il **fattore di bilanciamento** $\beta(v)$ di un nodo $v$ è:
>
> $$\beta(v) = h(\text{sottoalbero sinistro di } v) - h(\text{sottoalbero destro di } v)$$
>
> dove $h(\text{albero vuoto}) = -1$ per convenzione.
>
> Un albero si dice **bilanciato in altezza** se ogni nodo $v$ ha $|\beta(v)| \le 1$.
>
> Un **albero AVL** è un BST bilanciato in altezza.

Il valore $\beta(v)$ è generalmente mantenuto come campo aggiuntivo nel record di ogni nodo (in alternativa si memorizza il campo **altezza** del sottoalbero radicato in $v$, dal quale $\beta$ si calcola in $O(1)$).
### Esempi di alberi AVL
Albero bilanciato con $\beta = 0$ per tutti i nodi:
```
                 15  (β=0)
               /    \
        (β=0) 6      20 (β=0)
             / \    /  \
       (β=0)3   8  17   27 (β=0)
            / \ / \/ \  / \
           2  4 7 13 16 19 22 30
```
Albero AVL con fattori non tutti nulli — è comunque AVL (tutti $|\beta| \le 1$):
```
    _______15___
   /            \
  _6_          18_
 /   \        /   \
 3   8__     17  20_
/ \ /   \           \
2 4 7  10_         25
      /   \
      9  13
β: 15:+1  6:-1  8:-1  18:-1  20:-1  (tutti gli altri nodi 0)
```
Albero **NON** AVL — presenta fattori $|\beta| = 2$ in più nodi:
```
        30  (β=5 → NON AVL)
       /
      27
     /
    22
   /
  20
 /
19
/
17
```
### Teorema sull'altezza degli AVL
> [!quote] Teorema — Altezza degli alberi AVL
> Un albero AVL con $n$ nodi ha altezza $h = O(\log n)$.

**Idea della dimostrazione.** Si considerano, tra tutti gli AVL di altezza $h$, quelli con il **minimo numero di nodi** $n_h$ — chiamati **alberi di Fibonacci** $T_h$. Se anche questi alberi "massimamente sbilanciati" hanno altezza $O(\log n)$, lo stesso vale per ogni AVL.

Schema ricorsivo degli alberi di Fibonacci:

```
T0       T1         T2              T3
●        ●          ●               ●
         |         / \             / \
         ●        ●   ●           ●   ●
                  |              / \ |
                  ●             ●  ●  ●
                                   |
                                   ●
```

Ogni nodo non foglia ha $|\beta| = 1$; togliendo qualsiasi nodo o l'albero si sbilancia o cambia altezza.

> [!quote] Lemma — Nodi degli alberi di Fibonacci
> Sia $n_h$ il numero di nodi di $T_h$. Allora:
>
> $$n_h = F_{h+3} - 1$$
>
> dove $F_k$ è il $k$-esimo numero di Fibonacci.
>
> **Dimostrazione per induzione su $h$:** si usa la relazione $n_h = 1 + n_{h-1} + n_{h-2}$ (radice + due sottoalberi di Fibonacci di altezze $h-1$ e $h-2$); la struttura ricorsiva richiama quella delle [equazioni di ricorrenza](03%20-%20Equazioni%20di%20Ricorrenza.md).

> [!quote] Corollario — $h = O(\log n)$
> Poiché $F_k = \Theta(\phi^k)$ con $\phi = 1{,}618\ldots$ (sezione aurea; si veda [01 - Il Problema di Fibonacci](01%20-%20Il%20Problema%20di%20Fibonacci.md) per la sequenza di Fibonacci), si ha:
>
> $$n_h = F_{h+3} - 1 = \Theta(\phi^h)$$
>
> Quindi $h = \Theta(\log_\phi n_h) = O(\log n)$. Siccome ogni AVL con $n$ nodi ha $n \ge n_h$, vale $h = O(\log n)$.

> [!question] Domanda tipica d'esame
> **D:** Perché un albero AVL ha altezza $O(\log n)$? **R:** Si considera l'albero di Fibonacci $T_h$ — l'AVL di altezza $h$ con il **minimo numero di nodi** $n_h$. Vale $n_h = F_{h+3} - 1 = \Theta(\phi^h)$, quindi $h = O(\log n)$. Ogni AVL con $n \ge n_h$ nodi ha altezza al più $h$, dunque $h = O(\log n)$.
### Implementazione delle operazioni
`search` si esegue identica al BST, con costo $O(\log n)$ garantito dall'altezza.

Inserimenti e cancellazioni possono però alterare i fattori di bilanciamento. Dopo ogni operazione si aggiornano i $\beta$ lungo il cammino radice-nodo modificato (i fattori cambiano di $\pm 1$ solo lungo quel cammino) e si ripristina il bilanciamento con **rotazioni**.

> [!info] Quanto cambiano i fattori di bilanciamento?
> A fronte di un inserimento o cancellazione cambiano solo i fattori di bilanciamento dei nodi lungo il **cammino radice → nodo inserito/cancellato**, e di al più $\pm 1$ per nodo.
### Rotazioni di base
> [!quote] Proprietà — Rotazioni
> Una rotazione semplice (destra o sinistra) su un nodo:
> - mantiene la **proprietà di ricerca** del BST;
> - richiede tempo $O(1)$ (solo aggiornamenti di puntatori locali).

**Rotazione verso destra sul nodo $v$** (il figlio sinistro $u$ sale al posto di $v$):
```
     v                u
    / \              / \
   u   T3    →     T1   v
  / \                  / \
 T1  T2               T2  T3
```

**Rotazione verso sinistra sul nodo $v$** (simmetrica): il figlio destro sale al posto di $v$.
### I 4 casi di ribilanciamento
Sia $v$ il **nodo critico**: il nodo di profondità massima con $|\beta(v)| = 2$. Esistono 4 casi (simmetrici a coppie) in base alla posizione del sottoalbero che ha provocato lo sbilanciamento.

Sia $h$ l'altezza del sottoalbero **destro** di $v$.
#### Caso SS — $\beta(v) = +2$, sbilanciamento a sinistra-sinistra
Il sottoalbero sinistro del figlio sinistro $u$ di $v$ ha altezza $h + 1$.

```
Prima (sbilanciato):           Dopo rotazione destra su v:
        v (β=+2)                       u
       / \                            / \
      u   T3(h)                     T1   v
     / \                                / \
  T1(h+1) T2(h o h+1)               T2   T3
```

Si applica una **rotazione semplice verso destra** su $v$. L'altezza dell'albero:
- **sottocaso (i)** $h(T_2) = h$: l'altezza passa da $h + 3$ a $h + 2$ (diminuisce di 1).
- **sottocaso (ii)** $h(T_2) = h + 1$: l'altezza rimane $h + 3$.

> [!info] Inserimento vs cancellazione nel caso SS
> - **Insert** può provocare solo il sottocaso (i) (l'albero era bilanciato prima dell'inserimento).
> - **Delete** può provocare entrambi i sottocasi.
#### Caso DD — $\beta(v) = -2$, sbilanciamento a destra-destra
Simmetrico al caso SS. Il sottoalbero destro del figlio destro $u$ di $v$ ha altezza $h + 1$.

```
Prima (sbilanciato):           Dopo rotazione sinistra su v:
   v (β=-2)                           u
  / \                                / \
 T3(h) u                            v   T1(h+1)
       / \                         / \
  T2(h o h+1) T1(h+1)            T3  T2
```

Si applica una **rotazione semplice verso sinistra** su $v$.
#### Caso SD — $\beta(v) = +2$, sbilanciamento a sinistra-destra
$\beta(v) = +2$, ma lo sbilanciamento è provocato dal **sottoalbero destro** del figlio sinistro $z$ di $v$ (altezza $T_1 = h$, altezza $T(w) = h + 1$).

```
Prima:                         Dopo rot. sinistra su z:    Dopo rot. destra su v:
     v (β=+2)                        v (β=+2)                     w
    / \                             / \                           / \
   z(β=-1) T4(h)                  w   T4                        z   v
  / \                            / \                           / \ / \
 T1(h) w                        z   T3                       T1 T2 T3 T4
       / \                     / \
      T2  T3                  T1  T2
```

Si applicano **due rotazioni**:
1. Rotazione semplice verso **sinistra** su $z$ (figlio sinistro di $v$).
2. Rotazione semplice verso **destra** su $v$.

L'altezza dell'albero passa da $h + 3$ a $h + 2$. Il caso SD può essere provocato sia da inserimenti (in $T_2$ o $T_3$) sia da cancellazioni.
#### Caso DS — $\beta(v) = -2$, sbilanciamento a destra-sinistra
Simmetrico al caso SD. Si applicano:
1. Rotazione semplice verso **destra** sul figlio destro di $v$.
2. Rotazione semplice verso **sinistra** su $v$.

| Caso | $\beta(v)$ | Causa | Rotazioni |
|:--|:-:|:--|:--|
| **SS** | $+2$ | sottoalbero sinistro del figlio sx | 1 destra su $v$ |
| **DD** | $-2$ | sottoalbero destro del figlio dx | 1 sinistra su $v$ |
| **SD** | $+2$ | sottoalbero destro del figlio sx | 1 sinistra su figlio, 1 destra su $v$ |
| **DS** | $-2$ | sottoalbero sinistro del figlio dx | 1 destra su figlio, 1 sinistra su $v$ |

> [!question] Domanda tipica d'esame
> **D:** Quali sono i 4 casi di rotazione negli AVL e quando si applicano? **R:** I casi dipendono dal segno di $\beta(v)$ (nodo critico) e dalla posizione del sottoalbero che sbilancia. **SS** ($\beta = +2$, sottoalbero sx-sx): rotazione semplice destra. **DD** ($\beta = -2$, sottoalbero dx-dx): rotazione semplice sinistra. **SD** ($\beta = +2$, sottoalbero sx-dx): doppia rotazione (sinistra sul figlio, destra su $v$). **DS** ($\beta = -2$, sottoalbero dx-sx): doppia rotazione (destra sul figlio, sinistra su $v$). I 4 casi sono simmetrici a coppie: SS↔DD, SD↔DS.
### Insert nell'AVL
```pseudo
\begin{algorithm}
\caption{Insert($T, e, k$) — inserimento AVL con ribilanciamento}
\begin{algorithmic}
\State crea un nuovo nodo $u$ con $elem = e$, $chiave = k$
\State inserisci $u$ come in un BST
\State ricalcola i fattori di bilanciamento nel cammino da $u$ alla radice
\State sia $v$ il nodo critico più profondo (il primo con $|\beta(v)| = 2$)
\If{$v$ esiste}
  \State determina il caso (SS / DD / SD / DS)
  \State esegui la rotazione opportuna su $v$
\EndIf
\end{algorithmic}
\end{algorithm}
```

> [!info] Perché basta una sola rotazione per insert
> Dopo la rotazione, l'altezza del sottoalbero ruotato **torna uguale** a quella che aveva prima dell'inserimento (si ricade sempre nel sottocaso (i) del caso SS o DD, o nei casi SD/DS). Pertanto nessun altro nodo verso la radice si sbilancia: **una sola rotazione (semplice o doppia) è sempre sufficiente**.

**Esempio — `insert(e, 10)` nell'AVL** (albero delle slide). L'albero iniziale ha tutti i fattori in $\{-1,0,+1\}$; dopo l'inserimento BST di 10 (maggiore di 9, quindi figlio destro di 9) i fattori cambiano lungo il cammino:
```
Prima dell'insert:     Dopo l'insert BST di 10:
    _____15___             _______15___
   /          \           /            \
  _6_        18_         _6_          18_
 /   \      /   \       /   \        /   \
 3   8__   17  20_      3   8____   17  20_
/ \ /   \         \    / \ /     \         \
2 4 7  13        25    2 4 7  __13        25
      /                      /
      9                      9_
                               \
                              10
β non nulli, prima: 6:-1 8:-1 13:+1 15:+1 18:-1 20:-1
β non nulli, dopo:  6:-2 8:-2 9:-1 13:+2 15:+2 18:-1 20:-1
```
Il nodo critico più profondo è 13 ($\beta = +2$) e il suo figlio sinistro 9 ha $\beta = -1$: **caso SD**. Si ruota a sinistra su 9 e a destra su 13, e 10 diventa la radice del sottoalbero:
```
Dopo la rotazione SD su 13:
    _______15___
   /            \
  _6_          18_
 /   \        /   \
 3   8__     17  20_
/ \ /   \           \
2 4 7  10_         25
      /   \
      9  13
β non nulli: 6:-1 8:-1 15:+1 18:-1 20:-1
```
L'altezza del sottoalbero ruotato è tornata a quella di prima dell'inserimento (2), quindi 8, 6 e 15 hanno di nuovo fattori in $\{-1,0,+1\}$ e non servono altre rotazioni.
### Delete nell'AVL
```pseudo
\begin{algorithm}
\caption{Delete($T, e$) — cancellazione da AVL con ribilanciamento}
\begin{algorithmic}
\State cancella il nodo contenente $e$ come in un BST (3 casi)
\State $curr \gets$ padre del nodo eliminato fisicamente
\While{$curr \neq null$}
  \State ricalcola $\beta(curr)$
  \If{$|\beta(curr)| = 2$}
    \State determina il caso e applica la rotazione opportuna su $curr$
    \If{altezza del sottoalbero di $curr$ uguale a prima della cancellazione}
      \State \textbf{break} \Comment{sbilanciamento non si propaga, termina}
    \EndIf
  \EndIf
  \State $curr \gets curr.padre$
\EndWhile
\end{algorithmic}
\end{algorithm}
```

> [!warning] Delete richiede fino a $O(\log n)$ rotazioni
> Diversamente dall'insert, nella cancellazione la rotazione può **abbassare l'altezza** del sottoalbero ribilanciato di 1 rispetto a prima della cancellazione, propagando lo sbilanciamento verso la radice. Occorre quindi risalire l'intero cammino fino alla radice, applicando una rotazione per ogni livello sbilanciato: nel caso peggiore $O(\log n)$ rotazioni.

**Esempio — `delete(18)` con rotazioni a cascata** (albero delle slide, con il predecessore al posto del successore). Sotto ogni albero sono elencati i fattori di bilanciamento diversi da zero:
```
Prima:                 Dopo la cancellazione BST di 18:
    _____15___             _____15_
   /          \           /        \
  _6_        18_         _6_      17_
 /   \      /   \       /   \        \
 3   8__   17  20_      3   8__     20_
/ \ /   \         \    / \ /   \       \
2 4 7  13        25    2 4 7  13      25
      /                      /
      9                      9
β non nulli, prima: 6:-1 8:-1 13:+1 15:+1 18:-1 20:-1
β non nulli, dopo:  6:-1 8:-1 13:+1 15:+1 17:-2 20:-1
```
Il nodo che ha preso il posto di 18 ha $\beta = -2$ e il figlio destro 20 ha $\beta = -1$: è il **caso DD**, una rotazione a sinistra porta 20 al suo posto, con figli 17 e 25. L'altezza di quel sottoalbero è scesa da 2 a 1, quindi lo sbilanciamento sale: la radice 15 ha $\beta = +2$ e il figlio sinistro 6 ha $\beta = -1$, cioè **caso SD**. Si ruota a sinistra su 6 e a destra su 15, e 8 diventa la nuova radice:
```
Dopo il ribilanciamento (due rotazioni):
    _8____
   /      \
  _6     15___
 /  \   /     \
 3  7  13    20_
/ \   /     /   \
2 4   9    17  25
β non nulli: 6:+1 13:+1
```
Continuando a risalire, se il padre della radice del sottoalbero appena ribilanciato risulta a sua volta sbilanciato, si applica un'ulteriore rotazione.
### Campo altezza nei nodi
Per garantire $O(1)$ per il calcolo di $\beta(v)$ e $O(\log n)$ per l'aggiornamento dei fattori lungo il cammino, ogni nodo $v$ memorizza il campo **`altezza(v)`** (altezza del sottoalbero radicato in $v$).

```pseudo
\begin{algorithm}
\caption{AggiornaAltezza($v$) — aggiorna altezza e fattore di bilanciamento di $v$}
\begin{algorithmic}
\State $h_{sx} \gets altezza(v.sx)$ \Comment{$-1$ se $v.sx = null$}
\State $h_{dx} \gets altezza(v.dx)$ \Comment{$-1$ se $v.dx = null$}
\State $v.altezza \gets 1 + \max(h_{sx}, h_{dx})$
\State $\beta(v) \gets h_{sx} - h_{dx}$
\end{algorithmic}
\end{algorithm}
```

Dopo ogni rotazione si aggiornano i campi altezza dei nodi coinvolti in $O(1)$.

Le tre proprietà richieste per la correttezza dell'implementazione:
1. Dato un nodo $v$, calcolare $\beta(v)$ in $O(1)$ — garantito dal campo `altezza`.
2. Dopo insert/delete, ricalcolare i $\beta$ lungo il cammino radice-nodo in $O(\log n)$ — il cammino ha lunghezza $O(\log n)$ e ogni aggiornamento costa $O(1)$.
3. Durante le rotazioni, aggiornare i $\beta$ dei nodi coinvolti in $O(\log n)$ complessivo — al più $O(\log n)$ rotazioni, ognuna $O(1)$.
### Riepilogo complessità AVL
| Operazione | Complessità | Note |
|:--|:-:|:--|
| `search` | $O(\log n)$ | identica al BST; garantita da $h = O(\log n)$ |
| `insert` | $O(\log n)$ | inserimento BST + al più **1 rotazione** |
| `delete` | $O(\log n)$ | cancellazione BST + fino a $O(\log n)$ rotazioni |
| `min` / `max` | $O(\log n)$ | cammino più a sinistra/destra |
| `successore` / `predecessore` | $O(\log n)$ | cammino di lunghezza $O(h)$ |

> [!question] Domanda tipica d'esame
> **D:** Perché insert in un AVL richiede al più 1 rotazione mentre delete può richiederne $O(\log n)$? **R:** Nell'**insert** la rotazione riporta l'altezza del sottoalbero ruotato uguale a quella precedente l'inserimento, quindi nessun antenato si sbilancia ulteriormente. Nella **delete**, invece, la rotazione può abbassare l'altezza di 1, propagando lo sbilanciamento verso l'alto: nel caso peggiore occorre ribilanciare ad ogni livello fino alla radice, per un totale di $O(\log n)$ rotazioni.

> [!info] Confronto BST vs AVL
> Il BST semplice ha operazioni $O(h)$: ottimo in media (albero casuale ha $h = O(\log n)$) ma degradante in $O(n)$ in caso patologico. L'AVL garantisce $h = O(\log n)$ sempre, a fronte di un overhead di $O(\log n)$ rotazioni per mantenere il bilanciamento. Per l'implementazione di un [dizionario](05%20-%20Strutture%20Dati%20Elementari%20e%20Dizionari.md) in cui non si ha controllo sull'ordine degli inserimenti, l'AVL è la scelta corretta.
