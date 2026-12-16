---
tags:
  - algoritmi
  - ordinamento
slide: "5-7"
capitolo: "Demetrescu cap. 4"
---
# Algoritmi di Ordinamento
L'ordinamento è uno dei problemi fondamentali dell'informatica e costituisce la subroutine di moltissimi algoritmi. Conoscere i limiti teorici del problema — non solo le soluzioni pratiche — permette di capire quando un algoritmo è ottimo e quando è invece possibile fare meglio cambiando modello computazionale. In questa nota si presentano gli algoritmi basati su confronti (quadratici e ottimi), il lower bound $\Omega(n \log n)$ (la cui notazione è formalizzata in [02 - Notazioni Asintotiche](02%20-%20Notazioni%20Asintotiche.md)), e gli algoritmi lineari che operano al di fuori del modello a confronti.
## Il problema dell'ordinamento
> [!quote] Definizione — Problema dell'Ordinamento
> **Input:** una sequenza di $n$ numeri $\langle a_1, a_2, \dots, a_n \rangle$.
> **Output:** una permutazione $\langle a'_1, a'_2, \dots, a'_n \rangle$ della sequenza di input tale che $a'_1 \le a'_2 \le \dots \le a'_n$.

L'insieme degli elementi deve provenire da un **dominio totalmente ordinato**. Il problema ha diretta applicazione nelle ricerche: un array ordinato si può visitare in $O(\log n)$ con la ricerca binaria.
### Upper e lower bound del problema
> [!quote] Proprietà — Upper e Lower Bound dell'Ordinamento
> - **Upper bound $O(n^2)$:** Selection Sort, Insertion Sort, Bubble Sort, Quick Sort (caso peggiore).
> - **Upper bound $O(n \log n)$:** Merge Sort, Heap Sort.
> - **Lower bound banale $\Omega(n)$:** ogni algoritmo deve almeno leggere tutti gli $n$ elementi.
> - **Lower bound $\Omega(n \log n)$:** per qualsiasi algoritmo basato su confronti (dimostrato con l'albero di decisione — vedi [Lower bound per confronti: l'albero di decisione](#Lower%20bound%20per%20confronti%20l%27albero%20di%20decisione)).

Tra l'upper bound $O(n \log n)$ e il lower bound $\Omega(n \log n)$ non c'è gap: Merge Sort e Heap Sort sono **algoritmi ottimi** nella classe degli algoritmi basati su confronti.
## Ordinamento quadratico
Gli algoritmi quadratici usano un **approccio incrementale**: estendono l'ordinamento da $k$ a $k+1$ elementi, un passo alla volta. Sono semplici da implementare ma inefficienti su istanze grandi.
### Selection Sort
**Approccio incrementale:** al passo $k$, cerca il minimo tra gli elementi non ancora ordinati $A[k+1], \dots, A[n]$ e lo mette in posizione $k+1$.

```pseudo
\begin{algorithm}
\caption{SelectionSort($A$)}
\begin{algorithmic}
\For{$k \gets 0$ \To $n-2$}
  \State $m \gets k+1$
  \For{$j \gets k+2$ \To $n$}
    \If{$A[j] < A[m]$}
      \State $m \gets j$
    \EndIf
  \EndFor
  \State scambia $A[m]$ con $A[k+1]$
\EndFor
\end{algorithmic}
\end{algorithm}
```

> [!quote] Proprietà — Invariante del Selection Sort
> Dopo la fase $k$ (per $k = 0, \dots, n-2$):
> 1. i primi $k+1$ elementi sono ordinati;
> 2. sono i $k+1$ elementi più piccoli dell'array.

**Complessità:** il ciclo interno esegue esattamente $n-k-1$ confronti al passo $k$, quindi

$$T(n) = \sum_{k=0}^{n-2}(n-k-1) = \sum_{j=1}^{n-1} j = \frac{n(n-1)}{2} = \Theta(n^2).$$

La complessità è $\Theta(n^2)$ in tutti i casi (l'analisi è stretta: si contano i confronti).

> [!info] Proprietà del Selection Sort
> - **In loco:** sì — usa $O(1)$ memoria ausiliaria.
> - **Stabile:** no — uno scambio può alterare l'ordine relativo di elementi uguali.
> - **Complessità:** $\Theta(n^2)$ in ogni caso (migliore = peggiore = medio).
### Insertion Sort
**Approccio incrementale:** al passo $k$, inserisce l'elemento $(k+1)$-esimo nella posizione corretta rispetto ai primi $k$ elementi già ordinati.

```pseudo
\begin{algorithm}
\caption{InsertionSort($A$)}
\begin{algorithmic}
\For{$k \gets 1$ \To $n-1$}
  \State $x \gets A[k+1]$
  \State $j \gets k$
  \While{$j > 0$ e $A[j] > x$}
    \State $A[j+1] \gets A[j]$
    \State $j \gets j-1$
  \EndWhile
  \State $A[j+1] \gets x$
\EndFor
\end{algorithmic}
\end{algorithm}
```

> [!quote] Proprietà — Invariante del Insertion Sort
> All'inizio dell'iterazione $k$, il sottoarray $A[1 \dots k]$ contiene gli stessi $k$ elementi originali in ordine crescente.

**Complessità:**
- **Caso peggiore** (array ordinato al contrario): $T(n) = \Theta(n^2)$.
- **Caso migliore** (array già ordinato): $T(n) = \Theta(n)$ — solo $n-1$ confronti, nessuno spostamento.
- **Caso medio:** $\Theta(n^2)$.

> [!info] Proprietà del Insertion Sort
> - **In loco:** sì.
> - **Stabile:** sì — l'elemento viene inserito *dopo* tutti gli uguali già presenti.
> - **Utile in pratica** per array piccoli o quasi ordinati.
### Bubble Sort
**Approccio incrementale:** esegue $n-1$ scansioni; ad ogni scansione confronta coppie di elementi adiacenti e li scambia se sono fuori ordine. Alla $k$-esima scansione il $k$-esimo massimo "risale" in posizione.

```pseudo
\begin{algorithm}
\caption{BubbleSort($A$)}
\begin{algorithmic}
\For{$k \gets 1$ \To $n-1$}
  \For{$j \gets 1$ \To $n-k$}
    \If{$A[j] > A[j+1]$}
      \State scambia $A[j]$ con $A[j+1]$
    \EndIf
  \EndFor
\EndFor
\end{algorithmic}
\end{algorithm}
```
**Complessità:** $\Theta(n^2)$ in tutti i casi (stessa analisi del Selection Sort sul conteggio dei confronti).

> [!info] Proprietà del Bubble Sort
> - **In loco:** sì.
> - **Stabile:** sì — lo scambio avviene solo con $>$ stretto.
> - **Complessità:** $\Theta(n^2)$ sempre.
## Ordinamento ottimo: Divide et Impera
Questi algoritmi usano la tecnica [Divide et Impera](03%20-%20Equazioni%20di%20Ricorrenza.md) per ottenere $\Theta(n \log n)$ o $O(n \log n)$.
### Merge Sort
**Schema Divide et Impera:**
1. **Divide:** dividi l'array $A[i \,;\, f]$ a metà calcolando $m = \lfloor(i+f)/2\rfloor$.
2. **Risolvi** ricorsivamente i due sottoproblemi $A[i \,;\, m]$ e $A[m+1 \,;\, f]$.
3. **Impera:** fondi le due sottosequenze ordinate con la procedura Merge.

Rispetto al Quick Sort, la fase di *divide* è banale e quella di *impera* (Merge) è la parte complessa.

```pseudo
\begin{algorithm}
\caption{MergeSort($A, i, f$) — ordina $A[i;f]$}
\begin{algorithmic}
\If{$i < f$}
  \State $m \gets \lfloor (i+f)/2 \rfloor$
  \State \Call{MergeSort}{$A, i, m$}
  \State \Call{MergeSort}{$A, m+1, f$}
  \State \Call{Merge}{$A, i, m, f$}
\EndIf
\end{algorithmic}
\end{algorithm}
```
Chiamata iniziale: `MergeSort(A, 1, n)`.

> [!quote] Lemma — Complessità di Merge
> La procedura Merge fonde due sequenze ordinate di lunghezza $n_1$ e $n_2$ in tempo $\Theta(n_1 + n_2)$.
>
> **Dimostrazione:** ogni confronto "consuma" un elemento di una delle due sequenze; ogni posizione dell'array ausiliario $X$ è riempita in tempo costante; anche la copia finale di $X$ costa $\Theta(n_1+n_2)$.

```pseudo
\begin{algorithm}
\caption{Merge($A, i_1, f_1, f_2$) — fonde $A[i_1;f_1]$ e $A[f_1+1;f_2]$, output in $A[i_1;f_2]$}
\begin{algorithmic}
\State Sia $X$ un array ausiliario di lunghezza $f_2 - i_1 + 1$
\State $i \gets 1$; $k_1 \gets i_1$; $k_2 \gets f_1+1$
\While{$k_1 \leq f_1$ e $k_2 \leq f_2$}
  \If{$A[k_1] \leq A[k_2]$}
    \State $X[i] \gets A[k_1]$; incrementa $i$ e $k_1$
  \Else
    \State $X[i] \gets A[k_2]$; incrementa $i$ e $k_2$
  \EndIf
\EndWhile
\If{$k_1 \leq f_1$}
  \State copia $A[k_1;f_1]$ alla fine di $X$
\Else
  \State copia $A[k_2;f_2]$ alla fine di $X$
\EndIf
\State copia $X$ in $A[i_1;f_2]$
\end{algorithmic}
\end{algorithm}
```

> [!quote] Teorema — Complessità del Merge Sort
> La complessità temporale del Merge Sort soddisfa la ricorrenza
>
> $$T(n) = 2\,T(n/2) + \Theta(n).$$
>
> Applicando il [Teorema Master](03%20-%20Equazioni%20di%20Ricorrenza.md#4.%20Teorema%20Master) (caso 2, con $a=b=2$, $f(n)=\Theta(n)$) si ottiene $T(n) = \Theta(n \log n)$. Il caso 2 richiede $f(n)=\Theta(n^{\log_b a})=\Theta(n)$: vale perché `Merge` fonde due sequenze di lunghezze $n_1$ e $n_2$ in tempo $\Theta(n_1+n_2)=\Theta(n)$, non solo $O(n)$ (la slide scrive $O(n)$).

**Complessità spaziale:** il Merge Sort **non ordina in loco** — utilizza $\Theta(n)$ memoria ausiliaria (l'array $X$ nelle chiamate attive non è mai sovrapposto; le chiamate ricorsive attive contemporaneamente sono $O(\log n)$, ciascuna con memoria costante esclusa quella di Merge).

> [!info] Proprietà del Merge Sort
> - **In loco:** no — $\Theta(n)$ memoria ausiliaria.
> - **Stabile:** sì — il Merge usa $\le$ (non $<$) per favorire l'elemento di sinistra in caso di parità.
> - **Complessità:** $\Theta(n \log n)$ in ogni caso.
### Quick Sort
**Schema Divide et Impera:**
1. **Divide:** scegli un elemento $x$ (il **perno**) e partiziona $A[i \,;\, f]$ in elementi $\le x$ e elementi $> x$.
2. **Risolvi** ricorsivamente le due parti.
3. **Impera:** la concatenazione è implicita — l'array è già in loco.

Rispetto al Merge Sort, la fase di *divide* (Partition) è la parte complessa, mentre la fase di *impera* è banale.

```pseudo
\begin{algorithm}
\caption{QuickSort($A, i, f$) — ordina $A[i;f]$}
\begin{algorithmic}
\If{$i < f$}
  \State $m \gets$ \Call{Partition}{$A, i, f$}
  \State \Call{QuickSort}{$A, i, m-1$}
  \State \Call{QuickSort}{$A, m+1, f$}
\EndIf
\end{algorithmic}
\end{algorithm}
```
Chiamata iniziale: `QuickSort(A, 1, n)`.
#### La procedura Partition
Il perno è scelto come $x = A[i]$ (primo elemento). Due indici scorrono l'array in parallelo: `inf` da sinistra verso destra si ferma sul primo elemento $> x$; `sup` da destra verso sinistra si ferma sul primo elemento $\le x$. Quando entrambi si sono fermati si scambiano i due elementi; si continua finché i due indici non si incrociano. Alla fine, il perno viene posizionato al centro.

```pseudo
\begin{algorithm}
\caption{Partition($A, i, f$) — partiziona $A[i;f]$ rispetto ad $A[i]$}
\begin{algorithmic}
\State $x \gets A[i]$
\State $inf \gets i$
\State $sup \gets f+1$
\While{$\mathrm{true}$}
  \Repeat
    \State $inf \gets inf+1$
  \Until{$inf > f$ o $A[inf] > x$}
  \Repeat
    \State $sup \gets sup-1$
  \Until{$A[sup] \leq x$}
  \If{$inf < sup$}
    \State scambia $A[inf]$ e $A[sup]$
  \Else
    \State \textbf{break}
  \EndIf
\EndWhile
\State scambia $A[i]$ e $A[sup]$ \Comment{posiziona il perno}
\State \Return $sup$ \Comment{restituisce la posizione del perno}
\end{algorithmic}
\end{algorithm}
```

> [!quote] Proprietà — Invariante di Partition
> In ogni istante, gli elementi $A[i], \dots, A[\text{inf}-1]$ sono $\le$ del perno, mentre gli elementi $A[\text{sup}+1], \dots, A[f]$ sono $>$ del perno.

Tempo di esecuzione di Partition: $O(n)$.

**Correttezza del Quick Sort:** dopo Partition, $A[i \,;\, m-1]$ contiene elementi $\le$ del perno, $A[m]$ è il perno nella sua posizione definitiva, $A[m+1 \,;\, f]$ contiene elementi $>$ del perno. Le chiamate ricorsive completano l'ordinamento.
#### Analisi della complessità
**Caso peggiore:** il perno è sempre il minimo o il massimo degli elementi (ad esempio, array già ordinato con perno = primo elemento). La partizione è massimamente sbilanciata:

$$T(n) = T(n-1) + T(0) + O(n) = T(n-1) + O(n) \implies T(n) = O(n^2).$$

**Caso migliore:** il perno divide sempre perfettamente a metà: $T(n) = 2T(n/2) + O(n) = O(n \log n)$.

**Caso medio:** si può dimostrare che, assumendo distribuzione uniforme sulle istanze, Quick Sort ha complessità media $O(n \log n)$. Anche con partizioni sistematicamente sbilanciate (es. 9-a-1 o 99-a-1) la complessità resta $O(n \log n)$.

> [!warning] Caso peggiore del Quick Sort
> Il caso peggiore $O(n^2)$ si verifica su input specifici (es. array già ordinato con perno = primo elemento). Per evitarlo si usa la **versione randomizzata**.
#### Versione randomizzata
Anziché scegliere il perno come $A[i]$, lo si estrae a caso tra gli elementi $A[i], \dots, A[f]$.

> [!quote] Teorema — Quick Sort Randomizzato
> L'algoritmo Quick Sort randomizzato ordina in loco un array di lunghezza $n$ in tempo $O(n^2)$ nel caso peggiore e $O(n \log n)$ **con alta probabilità**, ovvero con probabilità almeno $1 - 1/n$.

I vantaggi rispetto alla versione deterministica:
- non si fa alcuna assunzione sulla distribuzione delle istanze;
- non esiste un input specifico che provochi sistematicamente il caso peggiore;
- il caso peggiore dipende solo dal generatore di numeri casuali.

> [!info] Proprietà del Quick Sort
> - **In loco:** sì.
> - **Stabile:** no — gli scambi di Partition non preservano l'ordine relativo.
> - **Complessità:** $O(n^2)$ nel caso peggiore, $O(n \log n)$ atteso/con alta probabilità (versione randomizzata).
### Heap Sort
Heap Sort adotta lo stesso **approccio incrementale** del Selection Sort — seleziona iterativamente il massimo — ma usa un **max-heap** come struttura dati ausiliaria per ridurre il costo di ogni estrazione da $O(n)$ a $O(\log n)$.

Le definizioni e le procedure che servono a Heap Sort sono quelle della slide 6; la [nota 07](07%20-%20Code%20con%20Priorit%C3%A0%20e%20Heap.md) le riprende per la coda con priorità.

**Max-heap.** Un **heap** associato a un insieme $S$ è un albero binario radicato tale che:
1. è completo fino al penultimo livello, e le foglie dell'ultimo livello sono tutte compattate a sinistra (struttura rafforzata);
2. gli elementi di $S$ sono memorizzati nei nodi (ogni nodo $v$ memorizza un solo elemento, di chiave `chiave(v)`);
3. `chiave(padre(v))` $\ge$ `chiave(v)` per ogni nodo $v$ diverso dalla radice.

Il **min-heap** si ottiene invertendo la disuguaglianza del punto 3. L'ordine vale solo lungo i cammini radice-foglia, non tra fratelli: perciò il massimo sta nella radice, ma il vettore non è ordinato.

**Altezza.** Sia $h$ l'altezza di un heap con $n$ nodi. I livelli fino al penultimo formano un albero binario completo di altezza $h-1$, con $2^h - 1$ nodi, e l'ultimo livello ne ha almeno uno: $n \ge 1 + \sum_{i=0}^{h-1} 2^i = 2^h$. Quindi $h \le \log_2 n$, cioè $h = O(\log n)$.

**Vettore posizionale.** Per la struttura rafforzata l'heap sta in un vettore $A$, numerando i nodi per livelli da sinistra a destra a partire da $1$: `sin(i)` $= 2i$, `des(i)` $= 2i+1$, `padre(i)` $= \lfloor i/2 \rfloor$. Il vettore può essere più lungo del numero di elementi dell'heap, che si indica con `heapsize[A]`. Ad esempio, l'heap con radice $16$ e figli $14$ e $10$ è il vettore $\langle 16, 14, 10, 8, 7, 9, 3, 2, 4, 1\rangle$.

**fixHeap.** Si assume che i sottoalberi radicati nei figli di $i$ siano heap, ma che la chiave in $i$ possa essere minore di quella di un figlio. La procedura scambia la chiave di $i$ con quella del figlio maggiore, se questa è più grande, e prosegue nel sottoalbero in cui è scesa la chiave.

```pseudo
\begin{algorithm}
\caption{fixHeap($i, A$)}
\begin{algorithmic}
\State $s \gets 2i$, $d \gets 2i+1$
\If{$s \leq \mathit{heapsize}[A]$ e $A[s] > A[i]$}
  \State $\mathit{massimo} \gets s$
\Else
  \State $\mathit{massimo} \gets i$
\EndIf
\If{$d \leq \mathit{heapsize}[A]$ e $A[d] > A[\mathit{massimo}]$}
  \State $\mathit{massimo} \gets d$
\EndIf
\If{$\mathit{massimo} \neq i$}
  \State scambia $A[i]$ e $A[\mathit{massimo}]$
  \State \Call{fixHeap}{$\mathit{massimo}, A$}
\EndIf
\end{algorithmic}
\end{algorithm}
```

Ogni chiamata fa un lavoro costante e poi scende di un livello, quindi `fixHeap` costa $O(h) = O(\log n)$.

**Estrazione del massimo.** Si copia nella radice la chiave della foglia più a destra dell'ultimo livello (la posizione `heapsize`), si rimuove la foglia (nel vettore basta decrementare `heapsize`) e si richiama `fixHeap` sulla radice: tempo $O(\log n)$.

**heapify.** Costruisce un heap da un vettore qualsiasi, con la tecnica del divide et impera: si rendono heap i due sottoalberi, poi si richiama `fixHeap` sulla radice.

```pseudo
\begin{algorithm}
\caption{Heapify($H$) — $H$ è l'albero, vuoto o con sottoalberi $H_{sx}$ e $H_{dx}$}
\begin{algorithmic}
\If{$H$ non è vuoto}
  \State \Call{Heapify}{$H_{sx}$}
  \State \Call{Heapify}{$H_{dx}$}
  \State \Call{fixHeap}{radice di $H$, $H$}
\EndIf
\end{algorithmic}
\end{algorithm}
```

Sul vettore posizionale corrisponde a chiamare `Heapify(1)`, con `Heapify(i)` che richiama sé stessa su $2i$ e $2i+1$ se $i \le$ `heapsize` e poi esegue `fixHeap(i, A)` *(forma per il vettore: sulla slide è lasciata come esercizio)*.

*Costo.* Sia $n'\ge n$ il numero di nodi dell'heap completo fino all'ultimo livello con la stessa altezza $h$ di quello con $n$ nodi: $n' \le 2n$ e $T(n) \le T(n')$. Con $n'$ nodi i due sottoalberi hanno $(n'-1)/2$ nodi ciascuno, perciò $T(n') = 2\,T((n'-1)/2) + O(\log n') \le 2\,T(n'/2) + O(\log n')$, che per il [Teorema Master](03%20-%20Equazioni%20di%20Ricorrenza.md#4.%20Teorema%20Master) dà $T(n') = O(n')$ (qui $\log n' = O(n'^{1-\varepsilon})$). Quindi $T(n) \le T(n') = O(n') = O(2n) = O(n)$.

**Esempio della slide**. Input $A = \langle 4, 1, 3, 2, 16, 9, 10, 14, 8, 7\rangle$, $n=10$. Le chiamate di `fixHeap` di `Heapify` avvengono nell'ordine dei nodi $8, 9, 4, 10, 5, 2, 6, 7, 3, 1$; i soli che cambiano il vettore sono:
- `fixHeap(4)`: scambia $2 \leftrightarrow 14$, vettore $\langle 4,1,3,14,16,9,10,2,8,7\rangle$;
- `fixHeap(2)`: scambia $1 \leftrightarrow 16$ e poi $1 \leftrightarrow 7$, vettore $\langle 4,16,3,14,7,9,10,2,8,1\rangle$;
- `fixHeap(3)`: scambia $3 \leftrightarrow 10$, vettore $\langle 4,16,10,14,7,9,3,2,8,1\rangle$;
- `fixHeap(1)`: la radice $4$ scende fino alla posizione $9$, e il risultato è $\langle 16,14,10,8,7,9,3,2,4,1\rangle$, un heap (coincide con la slide).

Poi le $n-1=9$ estrazioni di Heap Sort (dopo ogni scambio, il vettore e `heapsize`):

| $i$ | `heapsize` dopo lo scambio | vettore dopo `fixHeap(1, A)` |
|:-:|:-:|:--|
| 10 | 9 | $\langle 14,8,10,4,7,9,3,2,1 \mid 16\rangle$ |
| 9 | 8 | $\langle 10,8,9,4,7,1,3,2 \mid 14,16\rangle$ |
| 8 | 7 | $\langle 9,8,3,4,7,1,2 \mid 10,14,16\rangle$ |
| 7 | 6 | $\langle 8,7,3,4,2,1 \mid 9,10,14,16\rangle$ |
| 6 | 5 | $\langle 7,4,3,1,2 \mid 8,9,10,14,16\rangle$ |
| 5 | 4 | $\langle 4,2,3,1 \mid 7,8,9,10,14,16\rangle$ |
| 4 | 3 | $\langle 3,2,1 \mid 4,7,8,9,10,14,16\rangle$ |
| 3 | 2 | $\langle 2,1 \mid 3,4,7,8,9,10,14,16\rangle$ |
| 2 | 1 | $\langle 1 \mid 2,3,4,7,8,9,10,14,16\rangle$ |

La barra separa l'heap (a sinistra) dalla parte già ordinata. Alla fine $A = \langle 1,2,3,4,7,8,9,10,14,16\rangle$.

```pseudo
\begin{algorithm}
\caption{HeapSort($A$)}
\begin{algorithmic}
\State \Call{Heapify}{$A$} \Comment{costruisce il max-heap: $O(n)$}
\State $\mathit{heapsize}[A] \gets n$
\For{$i \gets n$ downto $2$} \Comment{$n-1$ estrazioni}
  \State scambia $A[1]$ e $A[i]$ \Comment{sposta il massimo nella posizione $i$}
  \State $\mathit{heapsize}[A] \gets \mathit{heapsize}[A]-1$ \Comment{riduce l'heap}
  \State \Call{fixHeap}{$1, A$} \Comment{ripristina la proprietà heap: $O(\log n)$}
\EndFor
\end{algorithmic}
\end{algorithm}
```

> [!info] Perché max-heap e non min-heap?
> L'uso del **max-heap** implementato con vettore posizionale permette di ordinare in loco usando **solo memoria ausiliaria costante**: il massimo estratto va nella posizione $A[i]$ appena liberata. Con un min-heap si otterrebbe l'ordine decrescente, non crescente, a meno di un'inversione finale.

> [!quote] Teorema — Complessità di Heap Sort
> L'algoritmo Heap Sort ordina in loco un array di lunghezza $n$ in tempo $O(n \log n)$ **nel caso peggiore**.
>
> **Dimostrazione:** `Heapify` costa $O(n)$; ogni delle $n-1$ chiamate a `fixHeap` costa $O(\log n)$; quindi $T(n) = O(n) + (n-1) \cdot O(\log n) = O(n \log n)$.

> [!info] Proprietà di Heap Sort
> - **In loco:** sì — a differenza del Merge Sort, usa solo $O(1)$ memoria ausiliaria.
> - **Stabile:** no.
> - **Complessità:** $O(n \log n)$ nel caso peggiore (garanzia più forte del Quick Sort non randomizzato).
## Lower bound per confronti: l'albero di decisione
Un **algoritmo di ordinamento per confronti** può accedere ai dati solo tramite confronti del tipo $a_i \le a_j$, $a_i < a_j$, ecc. Tutti gli algoritmi visti finora (Selection, Insertion, Bubble, Merge, Quick, Heap Sort) rientrano in questa classe.

> [!quote] Definizione — Albero di Decisione
> L'**albero di decisione** di un algoritmo di ordinamento per confronti, fissata la dimensione $n$ dell'input, è un albero binario in cui:
> - ogni **nodo interno** etichettato $i\!:\!j$ modella il confronto tra $a_i$ e $a_j$;
> - ogni **foglia** modella un possibile output (permutazione degli elementi).
>
> Un cammino radice–foglia corrisponde alla sequenza di confronti eseguiti su una particolare istanza. Il caso peggiore è il cammino più lungo, cioè l'**altezza** dell'albero.

**Osservazioni chiave:**
- L'albero di decisione dipende dall'algoritmo *e* dalla dimensione $n$ dell'input (non è associato solo al problema).
- Un algoritmo corretto deve produrre un output distinto per ciascuna delle $n!$ permutazioni possibili → l'albero deve avere **almeno $n!$ foglie**.

> [!quote] Lemma — Altezza di un albero binario
> Un albero binario $T$ con $k$ foglie ha altezza almeno $\log_2 k$.
>
> **Dimostrazione** (induzione su $k$): per $k=1$ l'altezza è $0 = \log_2 1$. Per $k > 1$, considera il nodo interno $v$ più vicino alla radice che ha due figli; il sottoalbero radicato in un figlio di $v$ ha almeno $\lceil k/2 \rceil$ foglie e meno di $k$ foglie, quindi per ipotesi induttiva ha altezza $\ge \log_2\lceil k/2 \rceil$; l'altezza di $T$ è almeno $1 + \log_2\lceil k/2 \rceil \ge \log_2 k$.

> [!quote] Teorema — Lower Bound $\Omega(n \log n)$
> Ogni algoritmo basato su confronti che ordina $n$ elementi deve effettuare nel caso peggiore $\Omega(n \log n)$ confronti.
>
> **Dimostrazione:** l'altezza $h$ dell'albero di decisione è almeno $\log_2(n!)$. Per la formula di Stirling $n! \ge (n/e)^n$, quindi
>
> $$h \ge \log_2(n!) \ge \log_2\!\left(\frac{n}{e}\right)^{\!n} = n\log_2 n - n\log_2 e = \Omega(n \log n).$$

> [!quote] Corollario
> Merge Sort e Heap Sort sono **algoritmi ottimi** all'interno della classe degli algoritmi basati su confronti.

> [!question] Domanda tipica d'esame
> D: Perché il lower bound $\Omega(n \log n)$ non contraddice la possibilità di ordinare in $O(n)$?
>
> R: Il lower bound vale **solo per gli algoritmi basati su confronti**. Algoritmi come Integer Sort o Radix Sort non usano confronti tra elementi ma sfruttano le proprietà numeriche dei valori — quindi operano fuori dalla classe a cui si applica il lower bound.
## Ordinamento lineare (senza confronti)
Uscendo dalla classe degli algoritmi basati su confronti è possibile superare il limite $\Omega(n \log n)$, a patto di avere **informazioni aggiuntive** sui dati (es. range limitato).

> [!warning] Il lower bound non si applica
> Integer Sort e Bucket Sort non sono algoritmi basati su confronti: non esaminano l'ordine relativo degli elementi tramite $\le$ o $<$, ma sfruttano i valori numerici come indici. Pertanto la dimostrazione dell'albero di decisione non li riguarda.
### Integer Sort (Counting Sort)
Ordina $n$ **interi** con valori in $[1, k]$ mantenendo un array $Y$ di $k$ contatori: $Y[x]$ = numero di occorrenze del valore $x$ in $X$.

```pseudo
\begin{algorithm}
\caption{IntegerSort($X, k$)}
\begin{algorithmic}
\State Sia $Y$ un array di dimensione $k$
\For{$i \gets 1$ \To $k$} \Comment{$O(k)$: inizializza contatori}
  \State $Y[i] \gets 0$
\EndFor
\For{$i \gets 1$ \To $n$} \Comment{$O(n)$: conta le occorrenze}
  \State incrementa $Y[X[i]]$
\EndFor
\State $j \gets 1$
\For{$i \gets 1$ \To $k$} \Comment{$O(n+k)$: ricostruisce $X$}
  \While{$Y[i] > 0$}
    \State $X[j] \gets i$
    \State incrementa $j$
    \State decrementa $Y[i]$
  \EndWhile
\EndFor
\end{algorithmic}
\end{algorithm}
```
**Analisi del ciclo riga 5–9:**

$$\sum_{i=1}^{k}(1 + Y[i]) = k + \sum_{i=1}^{k} Y[i] = k + n \implies O(n+k).$$

> [!quote] Proprietà — Complessità di Integer Sort
> $T(n) = O(n+k)$. **Lineare se $k = O(n)$.**
>
> Se $k = \Theta(n^c)$ con $c > 1$, allora $T(n) = \Theta(n^c) = \omega(n \log n)$: non conviene.

> [!info] Proprietà di Integer Sort
> - **In loco:** no — array ausiliario $Y$ di dimensione $k$.
> - **Stabile:** no nella versione base (sovrascrive $X$); diventa stabile con il Bucket Sort.
> - **Condizione di linearità:** $k = O(n)$.
### Bucket Sort
Estende Integer Sort al caso di **record** con chiave intera in $[1, k]$ e informazioni satellite. Anziché contatori, mantiene un array $Y$ di **liste**: la lista $Y[i]$ contiene tutti i record con chiave $= i$.

```pseudo
\begin{algorithm}
\caption{BucketSort($X, k$)}
\begin{algorithmic}
\State Sia $Y$ un array di dimensione $k$
\For{$i \gets 1$ \To $k$} \Comment{$O(k)$}
  \State $Y[i] \gets$ lista vuota
\EndFor
\For{$i \gets 1$ \To $n$} \Comment{$O(n)$}
  \State appendi il record $X[i]$ alla lista $Y[\mathit{chiave}(X[i])]$
\EndFor
\For{$i \gets 1$ \To $k$} \Comment{$O(n+k)$}
  \State copia ordinatamente in $X$ gli elementi della lista $Y[i]$
\EndFor
\end{algorithmic}
\end{algorithm}
```
Tempo totale: $O(n+k)$, lineare se $k = O(n)$.

> [!quote] Proprietà — Stabilità del Bucket Sort
> Il Bucket Sort è **stabile** se gli elementi vengono appesi **in coda** alla lista $Y[i]$ (non in testa): l'ordine di inserimento è preservato tra elementi con la stessa chiave.

La stabilità è fondamentale perché il Radix Sort usa Bucket Sort come subroutine stabile.
### Radix Sort
Ordina $n$ interi con valori in $[1, k]$ **rappresentandoli in base $b$** ed eseguendo una serie di passate di Bucket Sort, dalla cifra **meno significativa** alla più significativa.

**Algoritmo:**
1. Rappresenta ogni elemento con $d = \lceil \log_b k \rceil$ cifre in base $b$.
2. Per $t = 1, \dots, d$: esegui un Bucket Sort stabile usando la $t$-esima cifra come chiave (la chiave è un intero in $[0, b-1]$).

> [!quote] Proprietà — Correttezza del Radix Sort
> - Se $x$ e $y$ differiscono alla cifra $t$, la $t$-esima passata li ordina correttamente.
> - Se $x$ e $y$ coincidono alla cifra $t$, la **stabilità** del Bucket Sort garantisce che il loro ordine relativo (stabilito dalle passate precedenti) venga preservato.
>
> Invariante: dopo la $t$-esima passata, gli elementi sono correttamente ordinati rispetto alle $t$ cifre meno significative.

**Complessità:** $O(\log_b k)$ passate, ciascuna di costo $O(n + b)$, quindi

$$T(n) = O\!\left((n+b)\log_b k\right).$$

Usando la conversione di base $\log_b k = \dfrac{\log_2 k}{\log_2 b}$:

$$T(n) = O\!\left((n+b)\cdot\frac{\log k}{\log b}\right).$$

Con la scelta ottimale $b = \Theta(n)$:

$$T(n) = O\!\left(n \cdot \frac{\log k}{\log n}\right).$$

**Lineare se $k = O(n^c)$** con $c$ costante (numero di cifre $d$ costante).

> [!example] Scelta della base per 32 bit
> Si vogliono ordinare $10^6 \approx 2^{20}$ numeri da 32 bit ($k = 2^{32}$).
> Scegliendo $b = 2^{16}$: servono $\lceil 32/16 \rceil = 2$ passate, ciascuna di costo $O(n + 2^{16}) = O(n)$. Totale: $O(n)$.

> [!info] Proprietà del Radix Sort
> - **Stabile:** sì (richiede Bucket Sort stabile come subroutine).
> - **In loco:** no.
> - **Condizione di linearità:** $k = O(n^c)$, $c$ costante.
## Applicazione: Oracolo per Range Counting
> [!quote] Definizione — Problema dell'Oracolo
> Dato un vettore $X$ di $n$ interi in $[1, k]$, costruire in tempo $O(n+k)$ una struttura dati che risponda in tempo $O(1)$ a query del tipo: **"quanti interi di $X$ cadono nell'intervallo $[a, b]$?"**

**Soluzione 1 — risposta al volo:** costruzione $O(1)$, query $\Theta(n)$. Troppo lenta.

**Soluzione 2 — precalcolo di tutte le query:** costruzione $\Omega(k^2)$, query $O(1)$. Troppo pesante in costruzione.

**Soluzione ottimale — prefix sums:**

> [!quote] Proprietà — Costruzione dell'Oracolo con Somme Prefisse
> Si costruisce un array $Y$ di dimensione $k$ dove $Y[i]$ = numero di elementi di $X$ che sono $\le i$ (somma prefissa dei contatori).

```pseudo
\begin{algorithm}
\caption{CostruisciOracolo($X, k$)}
\begin{algorithmic}
\State Sia $Y$ un array di dimensione $k$
\For{$i \gets 1$ \To $k$}
  \State $Y[i] \gets 0$
\EndFor
\For{$i \gets 1$ \To $n$} \Comment{conta le occorrenze (come IntegerSort)}
  \State incrementa $Y[X[i]]$
\EndFor
\For{$i \gets 2$ \To $k$} \Comment{somme prefisse}
  \State $Y[i] \gets Y[i] + Y[i-1]$
\EndFor
\State \Return $Y$
\end{algorithmic}
\end{algorithm}
```

```pseudo
\begin{algorithm}
\caption{InterrogaOracolo($Y, k, a, b$)}
\begin{algorithmic}
\If{$b > k$}
  \State $b \gets k$
\EndIf
\If{$a > b$} \Comment{precisione oltre la slide: intervallo vuoto (ad esempio $a>k$)}
  \State \Return $0$
\EndIf
\If{$a \leq 1$}
  \State \Return $Y[b]$
\Else
  \State \Return $Y[b] - Y[a-1]$
\EndIf
\end{algorithmic}
\end{algorithm}
```

> [!quote] Proprietà — Complessità dell'Oracolo
> - **Costruzione:** $O(n+k)$.
> - **Ogni query:** $O(1)$ — una sola sottrazione.
> - **Spazio:** $O(k)$.

*(extra, non da slide)* Il controllo $a > b$ evita di leggere $Y[a-1]$ fuori dall'array quando $a > k+1$, e restituisce $0$ per un intervallo vuoto.

La correttezza si basa sul fatto che $Y[b] - Y[a-1]$ conta esattamente gli elementi in $[a, b]$: $Y[b]$ è il numero di elementi $\le b$, e $Y[a-1]$ è il numero di elementi $\le a-1$ (ovvero $< a$).

> [!question] Domanda tipica d'esame
> D: Dato un vettore $A$ di $n$ numeri reali arbitrari, è possibile costruire un oracolo per range counting con costruzione $O(n \log n)$ e query $O(\log n)$?
>
> R: Sì. Si ordina $A$ con Merge Sort o Heap Sort in $O(n \log n)$, poi si risponde a ogni query $[a, b]$ con due ricerche binarie (trovare il primo elemento $\ge a$ e l'ultimo $\le b$), ciascuna in $O(\log n)$. (Non è richiesto che i valori siano interi né che il range sia limitato.)
## Tabella riassuntiva
| Algoritmo        | Caso migliore           | Caso peggiore           | Caso medio                | In loco | Stabile |
| ---------------- | ----------------------- | ----------------------- | ------------------------- | ------- | ------- |
| Selection Sort   | $\Theta(n^2)$           | $\Theta(n^2)$           | $\Theta(n^2)$             | Sì      | No      |
| Insertion Sort   | $\Theta(n)$             | $\Theta(n^2)$           | $\Theta(n^2)$             | Sì      | Sì      |
| Bubble Sort      | $\Theta(n^2)$           | $\Theta(n^2)$           | $\Theta(n^2)$             | Sì      | Sì      |
| Merge Sort       | $\Theta(n \log n)$      | $\Theta(n \log n)$      | $\Theta(n \log n)$        | No      | Sì      |
| Quick Sort       | $\Theta(n \log n)$      | $O(n^2)$                | $\Theta(n \log n)$        | Sì      | No      |
| Quick Sort rand. | $\Theta(n \log n)$      | $O(n^2)$                | $\Theta(n \log n)$ atteso | Sì      | No      |
| Heap Sort        | $\Theta(n \log n)$      | $\Theta(n \log n)$      | $\Theta(n \log n)$        | Sì      | No      |
| Integer Sort     | $\Theta(n+k)$           | $\Theta(n+k)$           | $\Theta(n+k)$             | No      | No      |
| Bucket Sort      | $\Theta(n+k)$           | $\Theta(n+k)$           | $\Theta(n+k)$             | No      | Sì      |
| Radix Sort       | $\Theta((n+b)\log_b k)$ | $\Theta((n+b)\log_b k)$ | $\Theta((n+b)\log_b k)$   | No      | Sì      |

> [!info] Algoritmi ottimi
> Merge Sort e Heap Sort sono ottimi nella classe dei confronti: raggiungono il lower bound $\Theta(n \log n)$ nel caso peggiore. Integer Sort, Bucket Sort e Radix Sort operano fuori da tale classe e possono essere lineari sotto ipotesi sul range dei valori.
