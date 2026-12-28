---
tags:
  - algoritmi-big-data
  - algoritmi-randomizzati
  - probabilita
  - variabili-aleatorie
  - analisi-del-caso-medio
  - concentrazione
slide:
  - "MITZ_UPFAL_Chapter-1.pdf"
  - "MITZ_UPFAL_Chapter-2.pdf"
  - "MITZ_UPFAL_Chapter-3.pdf"
  - "MEDIAN-andy-10-2025.pdf"
  - "Cont-Resolution-Slides-Andy.pdf"
  - "MITZ_UPFAL_Chapter-4.pdf"
---
# Algoritmi randomizzati e probabilità
## Algoritmi randomizzati
Lezione 2 (08/10/2026), prima lezione sulla parte di probabilità e algoritmi randomizzati annunciata nella [01 - Introduzione al corso e al data mining](01%20-%20Introduzione%20al%20corso%20e%20al%20data%20mining.md). Si introducono le due famiglie di algoritmi randomizzati (Monte Carlo e Las Vegas) e si lavora su tre problemi: l'identità tra polinomi, la verifica del prodotto tra matrici e il taglio minimo di un grafo. Su tutti vale lo stesso schema: un algoritmo semplice che può sbagliare, una **probabilità di errore** da maggiorare, e la **ripetizione indipendente** per renderla piccola quanto si vuole. Slide: MITZ_UPFAL_Chapter-1, pp. 9-44 e 57-66 (le pp. 45-56, legge di Bayes, non sono state viste a lezione).
### Monte Carlo e Las Vegas
Si lavora in un modello RAM esteso: memoria, scrittura e lettura costano tempo costante e in più si può **generare un valore casuale in tempo costante**. Generare valori davvero casuali non è banale, ma si assume di poterlo fare.

> [!quote] Algoritmo Monte Carlo
> Algoritmo randomizzato con **tempo di esecuzione deterministico** ma con una certa **probabilità di errore** nella risposta. Per un problema decisionale (risposta vero/falso) può restituire la risposta sbagliata con probabilità limitata.

> [!quote] Algoritmo Las Vegas
> Algoritmo randomizzato che restituisce **sempre la risposta corretta**, ma il cui **tempo di esecuzione è una variabile aleatoria**.

> [!example] Quicksort con pivot casuale
> Il quicksort sceglie un pivot, partiziona l'array in elementi minori e maggiori e ricorre sulle due parti. Nel caso peggiore (pivot sempre minimo o massimo) la ricorsione perde un solo elemento per volta e il costo è $O(n^2)$. Scegliendo il pivot **a caso**, e assumendo che l'**avversario** (chi sceglie l'input, vedi [Algoritmi randomizzati e analisi del caso medio](#Algoritmi%20randomizzati%20e%20analisi%20del%20caso%20medio)) non conosca le nostre scelte random, il numero **atteso** di confronti è $O(n\log n)$ per ogni input (dalle slide, Chapter-2 p. 24: l'analisi vale per qualunque input e lo spazio campionario è quello delle scelte random dell'algoritmo). È quindi un algoritmo Las Vegas: sempre corretto, tempo aleatorio.

Il caso peggiore sull'input è spesso troppo pessimistico per gli algoritmi randomizzati, per questo si analizza il **valore atteso rispetto alle scelte random**, valido per ogni input (da non confondere con l'analisi del caso medio, che media sugli input: vedi [Algoritmi randomizzati e analisi del caso medio](#Algoritmi%20randomizzati%20e%20analisi%20del%20caso%20medio)). Oggi si vedono solo algoritmi Monte Carlo, e il tema ricorrente è **rendere la probabilità di errore piccola a piacere**.
### Identity testing tra polinomi
> [!quote] Problema
> Dati due polinomi $f(x)$ e $g(x)$ (le slide li chiamano $P(x)$ e $Q(x)$, poi $G(x)$ e $H(x)$), stabilire se $f\equiv g$, cioè se $f(r)=g(r)$ per ogni valore $r$.

Esempio visto a lezione: due polinomi scritti in forma diversa (uno con termini $x^6, \dots$) di cui si vuole sapere se coincidono. Nelle slide (p. 9) sono $(x+1)(x-2)(x+3)(x-4)(x+5)(x-6)$ e $x^6-7x^3+25$, quindi $d=6$ e il campione è $\{1,\dots,600\}$. Le slide usano $\equiv$ per l'identità tra polinomi e $=$ per l'uguaglianza numerica.
#### Soluzione deterministica
Si portano entrambi in **forma canonica** $\sum_i c_i x^i$ e si confrontano i coefficienti di ogni potenza. Con $d$ grado massimo il costo è $O(d^2)$ nel caso peggiore.
#### Soluzione randomizzata
Due polinomi sono diversi se **esiste** un valore $r$ in cui $f(r)\neq g(r)$. Valutare un polinomio di grado $d$ in un punto costa $O(d)$ operazioni (somme e prodotti a costo costante). L'idea è quindi confrontare i polinomi in un punto scelto a caso.
```pseudo
\begin{algorithm}
\caption{IdentityTestingPolinomi($f$, $g$)}
\begin{algorithmic}
\State $d \gets$ grado massimo tra $f$ e $g$
\State $S \gets \{1, 2, \dots, 100d\}$
\State scegli $r \in S$ uniformemente a caso
\If{$f(r) = g(r)$}
  \State \Return "uguali"
\Else
  \State \Return "diversi"
\EndIf
\end{algorithmic}
\end{algorithm}
```

Si sceglie un insieme finito di interi, e non tutto $\mathbb{R}$, perché un calcolatore non può rappresentare tutti i reali. Il tempo è $O(d)$, contro $O(d^2)$ del metodo deterministico.

> [!info] Errore a un lato (one-sided error)
> Se l'algoritmo risponde "diversi" è **certo** che i polinomi sono diversi (si è trovato un $r$ che li distingue). Può sbagliare solo rispondendo "uguali" quando in realtà sono diversi: un solo valore può essere una **coincidenza**.

(Dalle slide, pp. 13-15) Con $r=2$ il primo polinomio dà $3\cdot0\cdot5\cdot(-2)\cdot7\cdot(-4)=0$ e il secondo $64-56+25=33$: sono diversi. Se invece i polinomi sono identici, come $(x+1)(x-1)$ e $x^2-1$, qualunque $r$ dà uguaglianza e l'algoritmo risponde bene. Una scelta sfortunata può ingannare: per $x^2+7x+1$ e $(x+2)^2$ (diversi) $r=2$ dà $19\neq16$, ma $r=1$ dà $9=9$.
#### Probabilità di errore
Se $f\not\equiv g$, il polinomio $h=f-g$ (le slide: $F=G-H$) è non nullo di grado al più $d$, dove $d$ è un limite al grado di $h$ (le slide lo definiscono come limite alla somma dei gradi dei due polinomi; qui basta il massimo dei due). Per il teorema fondamentale dell'algebra ha **al più $d$ radici**. L'algoritmo sbaglia solo se $r$ è una radice di $h$, quindi per $r$ uniforme su $S$ con $|S|=100d$:

$$\Pr[\text{errore}]\le \frac{\#\text{casi favorevoli}}{\#\text{casi possibili}}\le\frac{d}{100d}=\frac{1}{100}$$

Le radici di $h$ possono essere negative o non intere: in quel caso cadono fuori da $S$ e l'errore è anche minore, quindi $d/|S|$ resta una maggiorazione valida. Con un approccio deterministico basterebbe invece valutare i polinomi in $d+1$ punti distinti *(extra, non da slide)*.
#### Ridurre l'errore: ripetizione indipendente
Un errore dell'1% può essere troppo se l'algoritmo viene usato un miliardo di volte. Si **ripete l'algoritmo $k$ volte** con scelte indipendenti $r_1,\dots,r_k$ e si risponde "diversi" se almeno una prova lo dice. L'algoritmo sbaglia solo se sbagliano **tutte** le $k$ prove, cioè se tutti gli eventi di errore accadono insieme (intersezione). Essendo le scelte indipendenti si moltiplicano le probabilità:

$$\Pr[\text{errore su } k \text{ prove}]=\prod_{i=1}^{k}\Pr[\text{errore alla prova } i]\le\left(\frac{1}{100}\right)^{k}$$

Ogni prova in più moltiplica la fiducia nella risposta. Per avere un errore piccolo come $1/n$ basta $k=O(\log n)$ ripetizioni. (Dalle slide, pp. 18, 25-27) Nello spazio delle sequenze $(r_1,\dots,r_k)$ ci sono $(100d)^k$ esiti equiprobabili e quelli "cattivi" (tutte radici) sono al più $d^k$, da cui lo stesso $(1/100)^k$. Con $k=10$ l'errore è minore di $10^{-20}<2^{-64}$.

> [!question] Domanda tipica d'esame
> Dai un algoritmo randomizzato per l'identità tra polinomi, spiega perché l'errore è a un lato e perché $\Pr[\text{errore}]\le\frac1{100}$; come si riduce a $(1/100)^k$?
### Richiami di probabilità
> [!quote] Spazio di probabilità
> Terna $(\Omega,\mathcal{F},\Pr)$, dove $\Omega$ è lo **spazio campionario** (l'insieme di tutti i possibili esiti dell'esperimento), $\mathcal{F}$ è l'insieme degli **eventi** (nel caso discreto, tutti i sottoinsiemi di $\Omega$, cioè $\mathcal{F}=2^\Omega$) e $\Pr$ è una **funzione di probabilità** che soddisfa:
> 1. $0\le\Pr[E]\le 1$ per ogni evento $E$;
> 2. $\Pr[\Omega]=1$;
> 3. per eventi $E_1,E_2$ **disgiunti** ($E_1\cap E_2=\emptyset$): $\Pr[E_1\cup E_2]=\Pr[E_1]+\Pr[E_2]$ (additività, estesa a successioni di eventi disgiunti).

La probabilità di un evento è la somma delle probabilità dei suoi eventi elementari. Esempio (dalle slide, pp. 20-23): con due dadi, $\Pr[\text{somma}\le6]=\frac{15}{36}$, $\Pr[\text{entrambi dispari}]=\frac14$ e $\Pr[\text{somma}\le6\cap\text{entrambi dispari}]=\frac6{36}=\frac16$.

> [!quote] Union bound
> Per **qualsiasi** famiglia di eventi $E_1,\dots,E_n$, senza ipotesi sulle relazioni tra di loro:
>
> $$\Pr\left[\bigcup_{i=1}^{n}E_i\right]\le\sum_{i=1}^{n}\Pr[E_i]$$
>
> Con eventi disgiunti vale l'uguaglianza; in generale è una **maggiorazione**.

Spesso è una maggiorazione grossolana (anche inutile, se la somma supera 1), ma permette di trattare i singoli eventi **senza studiare le loro dipendenze**.

> [!quote] Eventi indipendenti
> (Dalle slide, pp. 26 e 34) Due eventi $E$ e $F$ sono **indipendenti** se e solo se $\Pr[E\cap F]=\Pr[E]\Pr[F]$, cioè $\Pr[E\mid F]=\Pr[E]$. Gli eventi $E_1,\dots,E_k$ sono **mutuamente indipendenti** se per ogni sottoinsieme $I\subseteq[1,k]$ vale $\Pr\big[\bigcap_{i\in I}E_i\big]=\prod_{i\in I}\Pr[E_i]$.

Servono anche la **probabilità condizionata** $\Pr[E\mid F]=\Pr[E\cap F]/\Pr[F]$, la **probabilità totale** (si somma sui casi di una partizione dello spazio) e la **regola della catena**

$$\Pr[E_1\cap\dots\cap E_n]=\Pr[E_1]\cdot\Pr[E_2\mid E_1]\cdots\Pr[E_n\mid E_1\cap\dots\cap E_{n-1}]$$

> [!example] Indipendenza e condizionamento (dalle slide, pp. 29-37)
> - Due dadi: $\Pr[\text{somma}=8\mid\text{somma pari}]=\frac{5/36}{1/2}=\frac5{18}$.
> - L'indipendenza è una proprietà matematica, non fisica: nel lancio di un dado "esito pari" ($\frac36$) ed "esito $\le4$" ($\frac46$) sono indipendenti, perché $\Pr[\text{pari e}\le4]=\frac26=\frac36\cdot\frac46$.
> - Due figli: se il primo è femmina, la probabilità che lo sia anche il secondo è $\frac12$; se si sa solo che **almeno uno** è femmina, la probabilità che lo siano entrambi è $\frac{1/4}{3/4}=\frac13$.
> - Due monete, una equa $A$ e una $B$ con testa su entrambe le facce, scelta a caso: lo spazio è $\{(A,t),(A,c),(B,t)\}$ con probabilità $\frac14,\frac14,\frac12$. Dato "testa", la probabilità di aver scelto $A$ è $\frac{1/4}{1/4+1/2}=\frac13$ (slide, pp. 31-32).
#### Probabilità totale e legge di Bayes
(Dalle slide, pp. 44-56: la probabilità totale è a p. 44, la legge di Bayes e le sue applicazioni non risultano dalla registrazione, ma il diario delle lezioni le elenca tra gli argomenti dell'08/10: aumento della confidenza sull'esito di un algoritmo.) Se $E_1,\dots,E_n$ sono eventi disgiunti la cui unione è $\Omega$, la **probabilità totale** è $\Pr[B]=\sum_i\Pr[B\mid E_i]\Pr[E_i]$ e la **legge di Bayes** inverte il condizionamento:

$$\Pr[E_j\mid B]=\frac{\Pr[B\mid E_j]\Pr[E_j]}{\sum_{i=1}^{n}\Pr[B\mid E_i]\Pr[E_i]}$$

> [!example] Fiducia crescente nel test del prodotto tra matrici
> Sia $E$ l'evento "l'identità $AB=C$ è vera" e $B$ "il test dice che è vera". Con a priori $\Pr[E]=\frac12$, $\Pr[B\mid E]=1$ e $\Pr[B\mid\bar E]\le\frac12$ (errore a un lato), dopo un test positivo $\Pr[E\mid B]\ge\frac{1/2}{1/2+1/4}=\frac23$, dopo il secondo $\ge\frac45$ e in generale dopo $i$ test positivi $\ge1-\frac1{2^i+1}$. Dopo 100 test la confidenza è almeno $1-\frac1{2^{100}+1}$.

> [!example] Altri esempi di Bayes
> - Tre monete, due eque e una che dà testa con probabilità $\frac23$: si lancia ciascuna una volta e si ottiene testa, testa, croce: la probabilità che la prima sia quella truccata passa da $\frac13$ a $\frac25$.
> - Un virus colpisce 1 turista su 1000 e il test ha il 5% di falsi positivi e nessun falso negativo: un test positivo porta solo a $\frac{20}{1019}\approx2\%$ di probabilità di avere il virus (su 1000 persone, 1 è malata e circa 50 sono falsi positivi).
> - Un test su una macchina ha tasso di errore del 10%; $A$ = "test positivo", $B$ = "la macchina funziona". Senza informazioni a priori $\Pr[B]=\frac12$ e $\Pr[B\mid A]=\frac{\frac12\cdot\frac9{10}}{\frac12\cdot\frac9{10}+\frac12\cdot\frac1{10}}=\frac9{10}$, dominato dall'affidabilità del test. Sapendo che la macchina si guasta solo 1 volta su 5, $\Pr[B]=\frac45$ e $\Pr[B\mid A]=\frac{36}{37}\approx0{,}97$ (le slide, p. 51, scrivono "0.97%" per errore). È il passaggio dal modello *a priori* al modello *a posteriori* (slide, pp. 49-51).
### Verifica del prodotto tra matrici (Freivalds)
> [!quote] Problema
> Date tre matrici $A,B,C\in\mathbb{R}^{n\times n}$, stabilire se $A\cdot B=C$.

- Metodo classico: calcolare $A\cdot B$ in $O(n^3)$ e confrontare con $C$ ($O(n^2)$).
- Il miglior algoritmo noto per la moltiplicazione ha costo $O(n^{\omega})$ con $\omega\approx 2.37$ (il miglior esponente noto, che scende ogni tanto con nuove ricerche), ma gli algoritmi sono molto particolari e poco pratici.
- Con la randomizzazione si verifica l'uguaglianza in $O(n^2)$.

> [!warning] Precisazioni rispetto alle slide
> - $2{,}37$ circa è il **miglior esponente noto** (limite superiore) per la moltiplicazione, non un limite inferiore. Le slide (p. 38) riportano $\Theta(n^3)$ per il metodo classico e $\Theta(n^{2.37})$ per i migliori.
> - Le slide parlano di matrici $n\times n$ "in a Boolean field", gli appunti di matrici reali. L'analisi sotto vale in entrambi i casi: usa solo che $d_{11}\neq0$ e che $r_1$ è un bit uniforme.

L'idea generalizza il caso dei polinomi: invece di sostituire un numero a caso si sostituisce un **vettore a caso**. Se $AB=C$ allora $ABr=Cr$ per ogni vettore $r$; si sceglie un $r\in\{0,1\}^n$ e si controlla l'uguaglianza solo per quello.
```pseudo
\begin{algorithm}
\caption{VerificaProdotto($A$, $B$, $C$)}
\begin{algorithmic}
\State scegli $r \in \{0,1\}^n$ a caso (ogni componente uniforme e indipendente)
\State $x \gets B\,r$
\State $y \gets A\,x$
\State $z \gets C\,r$
\If{$y = z$}
  \State \Return "$AB = C$"
\Else
  \State \Return "$AB \neq C$"
\EndIf
\end{algorithmic}
\end{algorithm}
```

**Costo**: tre prodotti matrice-vettore da $O(n^2)$ ciascuno. Il prodotto $A(Br)$ va calcolato **da destra** (prima $Br$, poi $A$ per il risultato) per non calcolare mai $AB$.

> [!info] Scegliere $n$ bit a caso = scegliere un vettore uniforme di $\{0,1\}^n$
> Scegliere ogni componente come un lancio di moneta indipendente equivale a scegliere un vettore uniformemente tra tutti i $2^n$ vettori: ogni vettore specifico (ad es. quello tutto 0) esce con probabilità $1/2^n$ in entrambi i modi.

L'errore è ancora a un lato: se $AB=C$ risponde sempre correttamente; se $AB\neq C$ può sbagliare.
#### Analisi dell'errore
Sia $D=AB-C\neq 0$. L'algoritmo sbaglia se $Dr=0$ pur essendo $D\neq 0$. Si mostra che

$$\Pr[Dr=0]\le\frac{1}{2}$$

Si usa il **principio delle decisioni differite** (deferred decisions), qui presentato in modo informale: le componenti $r_1,\dots,r_n$ si possono scegliere in qualunque ordine, ad esempio da $r_n$ fino a $r_1$. Si **fissano** per prima cosa $r_2,\dots,r_n$ e si studia l'unica componente ancora casuale, $r_1$.
1. Poiché $D\neq 0$ esiste una entry non nulla; senza perdita di generalità sia $d_{11}\neq 0$.
2. Se $Dr=0$, in particolare è nulla la **prima componente** del vettore $Dr$, cioè $\sum_{j=1}^{n}d_{1j}r_j=0$. L'evento "$Dr=0$" è contenuto in questo evento, quindi la sua probabilità è maggiorata da quella di questo.
3. Isolando il primo termine: $r_1=-\dfrac{1}{d_{11}}\sum_{j=2}^{n}d_{1j}r_j$. Con $r_2,\dots,r_n$ fissati, il membro destro è un **valore determinato** $k$.
4. $r_1$ è un bit uniforme in $\{0,1\}$, quindi $\Pr[r_1=k\mid r_2,\dots,r_n]\le 1/2$ (vale al più $1/2$: è $0$ se $k\notin\{0,1\}$).
5. Per la **probabilità totale**, sommando su tutte le scelte di $r_2,\dots,r_n$, si ottiene $\Pr[Dr=0]\le 1/2$.

In formula (dalle slide, p. 43), sommando su $x=(x_2,\dots,x_n)\in\{0,1\}^{n-1}$: $\Pr[ABr=Cr]\le\sum_x\Pr\big[r_1=-\tfrac{1}{d_{11}}\sum_{j\ge2}d_{1j}x_j\big]\Pr[(r_2,\dots,r_n)=x]\le\frac12\sum_x\Pr[(r_2,\dots,r_n)=x]=\frac12$.

Ripetendo $k$ volte con vettori indipendenti la probabilità di errore scende a $(1/2)^k=2^{-k}$.

> [!question] Domanda tipica d'esame
> Descrivi l'algoritmo di verifica di $AB=C$ e dimostra che sbaglia con probabilità al più $\frac12$. Perché si calcola $A(Br)$ e non $(AB)r$? Quante ripetizioni servono per scendere a $2^{-k}$?
### Taglio minimo di un grafo (algoritmo di Karger)
> [!quote] Multigrafo, taglio, taglio minimo
> Un **multigrafo** non diretto $G=(V,E)$ ammette **archi paralleli** (più archi tra la stessa coppia di vertici, distinti tra loro) e **self loop** (archi da un vertice a sé stesso); gli archi non hanno direzione. Un **taglio** è una partizione di $V$ in due insiemi non vuoti $S$ e $V\setminus S$; la sua **dimensione** è il numero di archi con un estremo per parte (la cardinalità dell'insieme di archi che attraversano il taglio). Il **taglio minimo** è quello di dimensione minima.

> [!quote] Contrazione di un arco
> Contrarre $e=\{u,v\}$ significa creare un nuovo **super nodo** $w$ al posto di $u$ e $v$, che eredita tutti gli archi incidenti a $u$ e a $v$. Gli archi paralleli si mantengono (il multigrafo li ammette), mentre i **self loop** (archi che collegano il nuovo vertice a sé stesso) si eliminano: eliminarli non cambia nessun taglio, perché un self loop non attraversa mai un taglio. Il numero di vertici scende di uno e il numero di archi scende di almeno uno.

L'algoritmo è dovuto a Karger (ricercatore del MIT, specializzato in algoritmi randomizzati). Il problema potrebbe anche essere risolto con tecniche di flusso massimo fissando una sorgente e una destinazione, ma qui si vede un approccio randomizzato molto più semplice.

Contrazioni ripetute riducono il grafo a **due soli vertici**, e gli archi rimasti tra i due sono un taglio.
```pseudo
\begin{algorithm}
\caption{TaglioMinimoRandomizzato($G$)}
\begin{algorithmic}
\While{$G$ ha più di 2 vertici}
  \State scegli un arco $e \in E$ uniformemente a caso
  \State contrai $e$ in $G$ ed elimina i self loop
\EndWhile
\State \Return gli archi tra i due vertici rimasti
\end{algorithmic}
\end{algorithm}
```

L'algoritmo è un Monte Carlo (esegue sempre $n-2$ contrazioni) e può restituire un taglio non minimo.
#### Perché funziona
- **Ogni taglio del grafo contratto è un taglio del grafo originale**, con la stessa dimensione: la contrazione conserva i tagli (se $S$ non separa gli estremi dell'arco contratto).
- Sia $C$ un taglio minimo (fissato). Se l'arco contratto **non** appartiene a $C$, allora $C$ resta un taglio (ancora minimo) del grafo contratto $G'$.
- L'algoritmo restituisce proprio il taglio $C$ **se non contrae mai un arco di $C$**: contrarre un arco di $C$ lo fa sparire dal grafo e il taglio finale non può più essere $C$ (potrebbe comunque essere un altro taglio minimo, ipotesi che l'analisi trascura: vedi [Lo schema dell'analisi](#Lo%20schema%20dell%27analisi)). Perciò $\Pr[\text{successo}]\ge\Pr[F_{n-2}]$, dove $F_{n-2}$ è l'evento definito sotto.
- La probabilità di pescare un arco del taglio è piccola all'inizio e **cresce** man mano che gli archi diminuiscono.
#### Probabilità di successo
> [!quote] Teorema
> L'algoritmo restituisce un taglio minimo con probabilità almeno
>
> $$\frac{2}{n(n-1)}=\Omega\!\left(\frac{1}{n^2}\right)$$
>
> dove $n=|V|$.

*Dimostrazione.* Sia $k$ la dimensione del taglio minimo.
1. Ogni vertice ha grado almeno $k$: se un vertice avesse grado minore, i suoi archi formerebbero un taglio (vertice contro resto) più piccolo di $k$. Questo vale anche dopo ogni contrazione, perché i tagli del grafo contratto sono tagli del grafo originale.
2. Dunque il numero di archi è $m=\tfrac12\sum_v\deg(v)\ge \dfrac{nk}{2}$.
3. Sia $E_i$ l'evento "all'iterazione $i$ l'arco scelto non è nel taglio $C$" ed $F_{i}=E_1\cap\dots\cap E_i$. Alla fine dell'iterazione $i-1$ ci sono $n-i+1$ vertici, e se non si è mai pescato un arco di $C$ questo ha ancora $k$ archi, su almeno $(n-i+1)k/2$ totali:

$$\Pr[E_i\mid F_{i-1}]=1-\frac{k}{m_i}\ge 1-\frac{2}{n-i+1}=\frac{n-i-1}{n-i+1}$$

4. Si vuole la probabilità di non pescare mai un arco di $C$ nelle $n-2$ iterazioni. Per la **regola della catena**:

$$\Pr[F_{n-2}]=\prod_{i=1}^{n-2}\Pr[E_i\mid F_{i-1}]\ge\prod_{i=1}^{n-2}\frac{n-i-1}{n-i+1}=\frac{n-2}{n}\cdot\frac{n-3}{n-1}\cdot\frac{n-4}{n-2}\cdots\frac{2}{4}\cdot\frac{1}{3}$$

È un **prodotto telescopico**: ogni numeratore si cancella con il denominatore due fattori dopo, e restano solo i due ultimi numeratori (2 e 1) e i due primi denominatori ($n$ e $n-1$):

$$\Pr[F_{n-2}]\ge\frac{2\cdot 1}{n(n-1)}=\frac{2}{n(n-1)}$$

> [!warning] Refuso nelle slide
> Le slide (Chapter-1, p. 58) enunciano il teorema con probabilità $\ge\frac1{n(n-1)}$, ma il calcolo (p. 63) e l'amplificazione (p. 65, base $1-\frac2{n(n-1)}$) danno $\frac2{n(n-1)}$. L'enunciato è un refuso (come maggiorazione più debole resta vero): il valore corretto è quello degli appunti.
#### Amplificare la probabilità di successo
La probabilità di successo è piccola (circa $1/n^2$), ma si ripete l'algoritmo $N$ volte in modo indipendente e si tiene **il taglio più piccolo** tra i trovati. L'algoritmo fallisce solo se fallisce ogni volta:

$$\Pr[\text{fallimento}]\le\left(1-\frac{2}{n(n-1)}\right)^{N}\le e^{-2N/(n(n-1))}$$

Con $N=n(n-1)\ln n=\Theta(n^2\log n)$ ripetizioni (con $n$ numero di vertici) la probabilità di fallimento scende a $\le 1/n^2$: vedi [Corretto con alta probabilità](#Corretto%20con%20alta%20probabilit%C3%A0). Le slide (p. 65) scrivono $\log n$; l'uguaglianza $e^{-2\log n}=1/n^2$ vale con il logaritmo naturale (con $\log_2$ la maggiorazione $\le1/n^2$ resta vera, perché le ripetizioni sono di più). La disuguaglianza $1-x\le e^{-x}$ (sviluppo di Taylor) è a p. 66.

> [!question] Domanda tipica d'esame
> Dimostra che l'algoritmo di contrazione restituisce un taglio minimo con probabilità almeno $\frac{2}{n(n-1)}$ e spiega come si amplifica la probabilità di successo fino a $1-\frac1{n^2}$.
## Variabili aleatorie e valore atteso
Lezione 3 (13/10/2026): si riprende il [taglio minimo di Karger](#Taglio%20minimo%20di%20un%20grafo%20%28algoritmo%20di%20Karger%29) per chiarire quale spazio di probabilità genera un algoritmo randomizzato e come se ne controlla l'evoluzione con la probabilità condizionata. Poi si introducono gli strumenti del capitolo 2 del Mitzenmacher-Upfal: variabili aleatorie, indipendenza, valore atteso e la sua **linearità**, variabili Bernoulliane e binomiali. Si chiude con l'analisi del **randomized quicksort**, in cui la linearità riduce un'analisi apparentemente esponenziale a pochi passaggi. Slide: MITZ_UPFAL_Chapter-2, pp. 1-21 e MITZ_UPFAL_Chapter-1, pp. 57-63 (Karger); le pp. 12 e 26-36 (guardaroba, valore atteso condizionato) non sono state viste a lezione.
### Perché la randomizzazione conviene
Nella [verifica del prodotto tra matrici](#Verifica%20del%20prodotto%20tra%20matrici%20%28Freivalds%29) il metodo deterministico calcola $AB$ e lo confronta con $C$; anche i metodi più sofisticati per la moltiplicazione restano sopra $n^2$. L'algoritmo randomizzato genera un vettore casuale ($O(n)$) e fa tre prodotti matrice-vettore ($O(n^2)$ ciascuno), quindi costa $O(n^2)$: è un **miglioramento polinomiale**.

Non è gratis: si paga con una **probabilità di errore**, che però è controllabile, perché con ripetizioni indipendenti diventa piccola a piacere.

> [!info] Dimensione dell'input
> Se l'input è una matrice $n \times n$, la sua dimensione è $n^2$, non $n$. In questa prima parte del corso la differenza non è determinante: si può fare l'analisi in funzione di $n$, purché il confronto con il metodo deterministico sia coerente.
### Lo spazio di probabilità di un algoritmo randomizzato
Per verificare di aver capito davvero un algoritmo randomizzato, oltre all'idea, ci si devono porre due tipi di domande, che sono anche quelle tipiche dell'orale:
1. **da probabilista**: qual è lo spazio di probabilità generato dall'algoritmo a ogni passo? Con quale distribuzione? Quanti bit casuali servono?
2. **da informatico**: come si implementa il passo casuale? Quale struttura dati si sceglie, come si modifica, cosa si sceglie esattamente? Il linguaggio è libero (Python, C), ma la descrizione deve essere precisa.
#### Variabili aleatorie e valori deterministici
Si distinguono due tipi di oggetti, anche quando hanno lo stesso simbolo:
- $e_1, \dots, e_m$ sono **elementi di un insieme fissato**: deterministici, non cambiano nel tempo ($e_1$ è sempre l'arco $\{1, 2\}$);
- $A_t$, l'arco scelto al passo $t$, è una **variabile aleatoria**: l'esito (*outcome*) di un esperimento. Finché l'esperimento non è eseguito se ne conoscono solo i **valori possibili** e la **distribuzione**. (Si usa $A_t$ e non $E_t$ perché nelle slide $E_i$ è l'evento "l'arco contratto all'iterazione $i$ non è in $C$", vedi [Lo schema dell'analisi](#Lo%20schema%20dell%27analisi).)

Lo spazio di probabilità di un algoritmo randomizzato quindi non è fisso: al tempo 0 gli esiti possibili sono gli archi $E = \{e_1, \dots, e_m\}$ e la scelta è **uniforme**, $\Pr[A_1 = e_i] = 1/|E|$. Al passo $t$ il grafo $G_t$ ha un vertice in meno e un insieme di archi $E^{(t)} \subseteq E$ (spariscono l'arco contratto e i self loop creati), che **non si conosce** finché non si sono eseguiti i primi $t-1$ passi. Per ogni passo $t \geq 1$ e ogni $e \in E^{(t)}$,

$$\Pr[\,A_t = e\,] = \frac{1}{|E^{(t)}|}$$

dove $E^{(t)}$ è a sua volta una variabile aleatoria che dipende dalle scelte precedenti. In pratica si rinumerano gli archi rimasti e si chiede alla libreria un indice uniforme.

> [!question] Domanda tipica d'esame
> Si porta il min cut di Karger come argomento a piacere. Qual è lo spazio di probabilità generato al primo passo, e come cambia ai passi successivi? Come si implementa la scelta dell'arco da contrarre?
### Karger rivisto
#### La contrazione non diminuisce il taglio minimo
Il primo ingrediente dell'analisi è di natura **topologica**.

> [!quote] Lemma
> Ogni taglio del grafo ottenuto contraendo un arco è anche un taglio del grafo di partenza, con la stessa dimensione. Quindi la contrazione **non diminuisce** la dimensione del taglio minimo.

> [!example] Due clique (grafi completi) unite da un arco
> Si prendono due **clique**, cioè grafi completi con $n/2$ vertici ciascuno, collegate da un solo arco. Il taglio minimo ha dimensione 1 (quell'arco). Contraendo un arco interno a una clique il taglio minimo resta 1; contraendo l'arco ponte le due clique si fondono e il taglio minimo sale molto.

Un taglio è un insieme di archi la cui rimozione **disconnette** il grafo, e il taglio minimo misura la **resilienza** (*fault tolerance*) della rete: un grafo con taglio minimo $k$ resta connesso finché non si rompono almeno $k$ archi. Contrarre un arco toglie una possibilità di staccare il grafo, quindi non peggiora mai la situazione.

Una conseguenza importante: quando si contrae un arco, gli archi paralleli tra gli stessi due vertici diventano self loop e spariscono. Questi archi o fanno **tutti** parte del taglio $C$ o **nessuno**: togliendone solo alcuni il grafo non si stacca. Se l'arco contratto non è in $C$, nessuno degli archi eliminati con lui è in $C$.
#### Lo schema dell'analisi
L'analisi fissa un taglio minimo $C$ di dimensione $k$ nel grafo iniziale. $C$ **non** è una variabile dell'algoritmo: è l'analista che, con potere di calcolo illimitato, guarda dall'alto e segue cosa succede a quel taglio. A ogni passo ci sono due casi, descritti da una variabile booleana: l'arco scelto è in $C$ oppure no.

> [!info] Un'analisi nel caso peggiore
> I tagli minimi potrebbero essere più di uno: l'algoritmo potrebbe toccare un arco di $C$ e trovare comunque un altro taglio minimo. L'analisi non considera questa possibilità, quindi si mette nell'ipotesi più sfavorevole all'algoritmo.

Siano $E_i$ l'evento "al passo $i$ non si sceglie un arco di $C$" e $F_i = E_1 \cap \dots \cap E_i$ ("fino al passo $i$ è sempre andata bene").
- **Primo passo**. Ogni vertice ha grado almeno $k$, altrimenti staccarlo costerebbe meno di $k$ archi; quindi $|E| \geq nk/2$ e

$$\Pr[E_1] = 1 - \frac{k}{|E|} \geq 1 - \frac{k}{nk/2} = 1 - \frac{2}{n}$$

- **Secondo passo**. Lo spazio di probabilità dipende da cosa è successo prima, quindi si **condiziona**: ci si mette nell'ipotesi $F_1$ (se si è toccato $C$ l'algoritmo è già fallito, e quel caso non interessa). Sotto $F_1$ il numeratore non cambia, perché $C$ è intatto con i suoi $k$ archi; cambia il denominatore, perché la contrazione ha tolto un numero imprecisato di archi. Per il lemma il taglio minimo è ancora almeno $k$, quindi ogni vertice ha ancora grado almeno $k$, e i vertici sono $n-1$:

$$\Pr[E_2 \mid F_1] \geq 1 - \frac{k}{(n-1)k/2} = 1 - \frac{2}{n-1}$$

- **Passo generico**. Con lo stesso ragionamento su $n - i + 1$ vertici, $\Pr[E_i \mid F_{i-1}] \geq 1 - \frac{2}{n-i+1}$.

Senza il lemma topologico non si potrebbe dire nulla sui passi successivi al primo. Per la **regola della catena**, $\Pr[F_{n-2}] = \Pr[E_{n-2} \mid F_{n-3}] \cdot \Pr[F_{n-3}]$, e srotolando fino al primo passo si ottiene il prodotto telescopico già visto nella [probabilità di successo](#Probabilit%C3%A0%20di%20successo):

$$\Pr[F_{n-2}] \geq \frac{2}{n(n-1)}$$

#### Corretto con alta probabilità
La probabilità di successo di una singola esecuzione è dell'ordine di $1/n^2$: tende a zero, ma **in modo polinomiale**. L'algoritmo restituisce sempre un taglio, che non può essere più piccolo di quello minimo; quando fallisce restituisce un taglio più grande, anche di molto. Si esegue quindi $N$ volte in modo indipendente e si tiene il **taglio più piccolo** trovato; si sbaglia solo se tutte le esecuzioni falliscono.

Si usa una disuguaglianza che tornerà spesso, legata all'approssimazione di Taylor:

$$1 - x \leq e^{-x} \qquad\text{quindi}\qquad (1 - x)^N \leq e^{-xN}$$

Con $N = n(n-1) \ln n$ ripetizioni:

$$\Pr[\text{errore}] \leq \left(1 - \frac{2}{n(n-1)}\right)^{n(n-1)\ln n} \leq e^{-2 \ln n} = \frac{1}{n^2}$$

> [!quote] Alta probabilità
> Un algoritmo è **corretto con alta probabilità** (*with high probability*) se la sua probabilità di errore va come l'inverso di un polinomio nella dimensione dell'input, ad esempio $O(1/n)$ o $O(1/n^2)$.
### Variabili aleatorie
> [!quote] Variabile aleatoria
> Una **variabile aleatoria** $X$ su uno spazio di probabilità $(\Omega, \mathcal{F}, \Pr)$ è una funzione $X : \Omega \to \mathbb{R}$ che assegna un valore a ogni evento elementare. È **discreta** se assume un numero finito o numerabile di valori (nel corso, di solito, valori naturali).

Spazio di probabilità e variabile aleatoria vanno tenuti separati: lo spazio descrive gli esiti dell'esperimento, la variabile è una funzione definita sopra di essi. Anche nell'analisi di Karger si è usata una variabile aleatoria: la variabile booleana che vale 1 se l'arco scelto non è nel taglio. Nell'analisi di un algoritmo randomizzato il processo completo è molto complicato, ma interessano poche variabili, soprattutto due:
- la **correttezza**, variabile booleana (l'algoritmo ha risposto bene o no?);
- il **tempo di esecuzione**: eseguendo lo stesso algoritmo cento volte sullo stesso input, una volta fa 10 confronti, un'altra 100, un'altra 50.

> [!warning] Il tempo di un algoritmo randomizzato
> Dire che un ordinamento randomizzato "ci mette tempo $n \log n$" non ha senso: il tempo è una variabile aleatoria. Bisogna dire **con quale probabilità** lo fa, oppure che il **tempo atteso** è $O(n \log n)$. Il valore atteso è un numero deterministico; la variabile no.

> [!example] Due esempi
> - **Un dado**: lo spazio sono le sei facce, la variabile vale il numero letto sulla faccia uscita.
> - **Due monete e un premio**: si lanciano due monete in modo indipendente; se escono due teste si vincono 3 dollari, altrimenti se ne perde 1. Lo spazio ha 4 esiti (TT, TC, CT, CC), la variabile vale $3$ su TT e $-1$ sugli altri tre.

> [!quote] Indipendenza
> Due variabili aleatorie $X$ e $Y$ sono **indipendenti** se per ogni coppia di valori $x, y$
>
> $$\Pr[(X = x) \cap (Y = y)] = \Pr[X = x] \cdot \Pr[Y = y]$$
>
> e analogamente $X_1,\dots,X_k$ sono **mutuamente indipendenti** se per ogni sottoinsieme $I\subseteq[1,k]$ e ogni scelta dei valori $x_i$ ($i\in I$) vale $\Pr\big[\bigcap_{i\in I}X_i=x_i\big]=\prod_{i\in I}\Pr[X_i=x_i]$.

L'indipendenza è una definizione matematica, non un'idea fisica del tipo "uno non dà fastidio all'altro". La notazione $X = x$ ribadisce la distinzione: $x$ è un valore fissato tra quelli possibili, $X$ è l'esito.
### Valore atteso
> [!quote] Valore atteso
> Il **valore atteso** di una variabile aleatoria discreta $X$ è
>
> $$\mathbb{E}[X] = \sum_{i} i \cdot \Pr[X = i]$$
>
> dove la somma corre su tutti i valori che $X$ può assumere. Con infiniti valori la somma può anche divergere: va verificato caso per caso.

> [!example] Uno e due dadi
> - Per un dado equo $\mathbb{E}[X] = \sum_{i=1}^{6} i \cdot \frac16 = \frac{21}{6} = 3{,}5$. La variabile assume solo valori naturali, ma il valore atteso è un razionale, e non è un valore che la variabile può assumere.
> - Per la somma di due dadi i valori vanno da 2 a 12, non con distribuzione uniforme: 2 si ottiene solo con $(1,1)$ e 12 solo con $(6,6)$, probabilità $1/36$ ciascuno, mentre 4 si ottiene con $(1,3), (2,2), (3,1)$. Il calcolo diretto dà $\mathbb{E} = 7$.
> - (Dalle slide, p. 5) Se $X$ vale $2^i$ con probabilità $1/2^i$ per $i=1,2,\dots$, allora $\mathbb{E}[X]=\sum_i\frac1{2^i}2^i=\sum_i1=\infty$: il valore atteso è finito solo se $\sum_i|i|\Pr[X=i]$ converge.
> - (Dalle slide, p. 7) Si sceglie un numero in $[1,6]$ e si lanciano 3 dadi: si vince 1 dollaro per ogni dado che coincide, se ne perde 1 se nessuno coincide. $\mathbb{E}=-\left(\frac56\right)^3+3\cdot\frac16\left(\frac56\right)^2+2\cdot3\left(\frac16\right)^2\frac56+3\left(\frac16\right)^3=-\frac{17}{216}$: il gioco è sfavorevole.

La **mediana** è diversa dal valore atteso: (dalle slide, Chapter-2 p. 6) è un valore $m$ tale che $\Pr[X<m]\le\frac12$ e $\Pr[X>m]<\frac12$, cioè $m$ divide a metà la massa di probabilità. Non è detto che coincida con il valore atteso.
#### Linearità del valore atteso
> [!quote] Teorema (linearità del valore atteso)
> Per qualsiasi variabili aleatorie $X$ e $Y$, **indipendenti o no**, e per ogni costante $c$:
>
> $$\mathbb{E}[X + Y] = \mathbb{E}[X] + \mathbb{E}[Y] \qquad \mathbb{E}[c\,X] = c\,\mathbb{E}[X]$$

*Dimostrazione.* Per definizione e spezzando $i + j$:

$$\mathbb{E}[X + Y] = \sum_i \sum_j (i + j) \Pr[(X = i) \cap (Y = j)] = \sum_i i \sum_j \Pr[(X = i) \cap (Y = j)] + \sum_j j \sum_i \Pr[(X = i) \cap (Y = j)]$$

Gli eventi $\{Y = j\}$, al variare di $j$, formano una **partizione** dello spazio (disgiunti a due a due, con unione $\Omega$), quindi per la probabilità totale $\sum_j \Pr[(X = i) \cap (Y = j)] = \Pr[X = i]$. Il primo addendo è $\mathbb{E}[X]$, e allo stesso modo il secondo è $\mathbb{E}[Y]$. La seconda proprietà è immediata.

La forza del teorema è che non richiede alcuna ipotesi sulla dipendenza: si calcolano i valori attesi separatamente e si sommano. Non vale per altre grandezze: la **varianza** di una somma, ad esempio, non è la somma delle varianze quando le variabili sono correlate *(extra, non da slide)*.

> [!example] Somma di due dadi e numero di teste
> - Due dadi: $\mathbb{E}[X_1 + X_2] = 3{,}5 + 3{,}5 = 7$, senza il calcolo sui 36 esiti.
> - $n$ lanci di una moneta equa: il numero atteso di teste è $n \cdot \frac12$, perché ogni lancio contribuisce con $\frac12$. Confrontando con la somma diretta $\sum_{i=0}^{N}i\binom Ni2^{-N}$ (dalle slide, p. 11, con $N$ lanci) segue l'identità $\sum_{i=0}^{N}i\binom Ni2^{-N}=\frac N2$.
> - (Dalle slide, p. 11) La linearità vale anche per variabili dipendenti: un dado più il doppio di un secondo dado ha valore atteso $3{,}5+2\cdot3{,}5=10{,}5$; anche la somma di due dadi non indipendenti ha valore atteso 7.
> - (Dalle slide, p. 12; non visto a lezione) Guardaroba: $N$ persone lasciano il cappotto e ognuna ne riceve uno a caso. Se $X_i$ è la variabile **indicatrice** (vedi [Bernoulliana e binomiale](#Bernoulliana%20e%20binomiale)) "la persona $i$ riceve il suo", $\mathbb{E}[X_i]=\frac1N$ e il numero atteso di persone con il proprio cappotto è $\sum_i\mathbb{E}[X_i]=1$, per ogni $N$.
#### Bernoulliana e binomiale
> [!quote] Variabile Bernoulliana
> Una variabile **Bernoulliana** (o **indicatrice**) di parametro $p$ vale 1 con probabilità $p$ e 0 con probabilità $1 - p$. Il suo valore atteso è
>
> $$\mathbb{E}[X] = 1 \cdot p + 0 \cdot (1 - p) = p = \Pr[X = 1]$$

Per una variabile booleana il valore atteso coincide sempre con la probabilità che valga 1: è il trucco che si usa in quasi tutte le analisi.

> [!quote] Variabile binomiale
> Una variabile **binomiale** $X \sim B(n, p)$ conta i successi in $n$ prove Bernoulliane **indipendenti** di parametro $p$:
>
> $$\Pr[X = j] = \binom{n}{j} p^j (1 - p)^{n - j} \qquad j = 0, \dots, n$$

Il coefficiente $\binom{n}{j}$ sceglie le posizioni dei $j$ successi; per l'indipendenza, su quelle posizioni si ha $p^j$ e sulle altre $(1-p)^{n-j}$. Ad esempio, la probabilità di esattamente 75 teste su 100 lanci si ottiene sostituendo $n = 100$, $j = 75$, $p = 1/2$. È raro, nell'analisi di algoritmi complessi, conoscere la distribuzione esatta così; di solito ci si concentra sul valore atteso e al più sulla varianza.

Il valore atteso della binomiale si può calcolare dalla definizione (dalle slide, Chapter-2 p. 15): $\mathbb{E}[X]=\sum_{j=0}^{n}j\binom nj p^j(1-p)^{n-j}=np\sum_{j=1}^{n}\binom{n-1}{j-1}p^{j-1}(1-p)^{(n-1)-(j-1)}=np$, usando $j\binom nj=n\binom{n-1}{j-1}$ e il fatto che l'ultima somma, somma delle probabilità di una $B(n-1,p)$, vale 1; oppure in una riga con la linearità: $X = X_1 + \dots + X_n$ con $X_i$ Bernoulliane, quindi

$$\mathbb{E}[X] = \sum_{i=1}^{n} \mathbb{E}[X_i] = n\,p$$

### Randomized quicksort
Il quicksort con pivot casuale (già incontrato come esempio di [algoritmo Las Vegas](#Monte%20Carlo%20e%20Las%20Vegas)) ordina un insieme $S$ di $n$ elementi distinti. Ha lo stesso ordine di grandezza $\Theta(n\log n)$ di heapsort e mergesort *(extra, non da slide)*, ma è molto più semplice.

```pseudo
\begin{algorithm}
\caption{RandQuickSort($S$)}
\begin{algorithmic}
\If{$|S| \leq 1$}
  \State \Return $S$
\EndIf
\State scegli $y \in S$ uniformemente a caso
\State $S_1 \gets \{x \in S : x < y\}$
\State $S_2 \gets \{x \in S : x > y\}$
\State \Return \Call{RandQuickSort}{$S_1$}, $y$, \Call{RandQuickSort}{$S_2$}
\end{algorithmic}
\end{algorithm}
```

Una volta scelto $y$ e partizionato l'insieme, la posizione di $y$ nel vettore ordinato è determinata. A volte $y$ è vicino al centro e le due parti sono bilanciate, a volte è un estremo e una parte è quasi vuota.

Il pivot $y$ è una **variabile aleatoria**, e non ce n'è uno solo: lo spazio di probabilità è quello delle sequenze di pivot $y_1, y_2, \dots, y_t$, ognuno scelto uniformemente nel sottoinsieme corrente. Analizzare il numero di confronti caso per caso ("se $y_1$ è il primo elemento succede questo, poi $y_2$ dipende da $y_1$…") porta a un numero esponenziale di casi: senza un'idea più furba l'analisi è impossibile, e nessuna simulazione la sostituisce.

> [!quote] Teorema
> Per **qualunque** input di $n$ elementi, il numero atteso di confronti di RandQuickSort è $O(n \log n)$.

Non è un'analisi del caso medio sugli input: vale anche per l'istanza peggiore, e il valore atteso è preso sulle scelte casuali dell'algoritmo.
#### Dimostrazione con la linearità
Siano $s_1 < s_2 < \dots < s_n$ gli elementi in ordine crescente. Due elementi qualsiasi vengono confrontati **al più una volta**: si confrontano solo quando uno dei due è il pivot, e dopo quel passo il pivot esce dalle chiamate ricorsive. Si definisce allora, per $i < j$, la variabile indicatrice

$$X_{ij} = \begin{cases} 1 & \text{se } s_i \text{ e } s_j \text{ vengono confrontati durante l'esecuzione} \\ 0 & \text{altrimenti} \end{cases}$$

Non interessa quando né perché: solo se il confronto avviene. Il numero totale di confronti è $X = \sum_{i < j} X_{ij}$ e, per linearità,

$$\mathbb{E}[X] = \sum_{i=1}^{n-1} \sum_{j > i} \mathbb{E}[X_{ij}] = \sum_{i=1}^{n-1} \sum_{j > i} \Pr[X_{ij} = 1]$$

Tutto si riduce a una domanda: con che probabilità due elementi si confrontano? Si guarda l'insieme $\{s_i, s_{i+1}, \dots, s_j\}$, che ha $j - i + 1$ elementi e resta nella stessa chiamata ricorsiva finché non si sceglie come pivot uno di loro.
- Se il pivot è **fuori** dall'intervallo (minore di $s_i$ o maggiore di $s_j$), $s_i$ e $s_j$ finiscono nello stesso sottoinsieme e non si sa ancora nulla.
- Se il pivot è uno dei $j - i - 1$ elementi **strettamente in mezzo**, $s_i$ e $s_j$ finiscono in sottoinsiemi diversi e **non saranno mai confrontati**.
- Se il pivot è **$s_i$ o $s_j$**, i due vengono confrontati.

Il primo pivot scelto nell'intervallo è uniforme sui suoi $j - i + 1$ elementi, quindi

$$\Pr[X_{ij} = 1] = \frac{2}{j - i + 1}$$

Sostituendo, con $k = j - i + 1$:

$$\mathbb{E}[X] = \sum_{i=1}^{n-1} \sum_{j=i+1}^{n} \frac{2}{j - i + 1} \leq \sum_{i=1}^{n} \sum_{k=2}^{n} \frac{2}{k} \leq 2n\,H_n = O(n \log n)$$

dove $H_n = \sum_{k=1}^{n} 1/k \approx \ln n$ è la serie armonica.

> [!warning] Costante nel bound delle slide
> Le slide (Chapter-2, p. 21) scrivono $2nH_n=n\log n+O(n)$, ma $H_n\approx\ln n$ e quindi $2nH_n=2n\ln n+O(n)$ (circa $1{,}39\,n\log_2 n$): il coefficiente non è 1. Per la notazione $O(n\log n)$ non cambia nulla. Inoltre le slide definiscono $S_1=\{x\le y\}$ e $S_2=\{x>y\}$; qui gli elementi sono distinti e si usano $<$ e $>$.

> [!info] La lezione da portare a casa
> Una variabile enorme e intrattabile, il numero totale di confronti, si spezza in una somma di variabili indicatrici semplicissime. La linearità del valore atteso permette di analizzarle una per volta, senza preoccuparsi delle loro dipendenze.

> [!question] Domanda tipica d'esame
> Si porta il randomized quicksort. Qual è lo spazio di probabilità? Quali sono le variabili aleatorie in gioco? Perché $\Pr[X_{ij} = 1] = 2/(j - i + 1)$, e dove si usa che il pivot è scelto in modo uniforme? Perché serve la linearità del valore atteso e non l'indipendenza?
### Valore atteso condizionato
(Dalle slide, Chapter-2 pp. 26-36; non visto a lezione.) Il valore atteso di $Y$ dato $Z=z$ è $\mathbb{E}[Y\mid Z=z]=\sum_y y\Pr[Y=y\mid Z=z]$. L'espressione $\mathbb{E}[Y\mid Z]$ è una variabile aleatoria $f(Z)$ che vale $\mathbb{E}[Y\mid Z=z]$ quando $Z=z$, e vale

$$\mathbb{E}[Y]=\sum_z\Pr[Z=z]\,\mathbb{E}[Y\mid Z=z]=\mathbb{E}\big[\mathbb{E}[Y\mid Z]\big]$$

Con due dadi e $X=X_1+X_2$: $\mathbb{E}[X\mid X_1=2]=\frac{11}2$, $\mathbb{E}[X\mid X_1]=X_1+\frac72$ e $\mathbb{E}\big[\mathbb{E}[X\mid X_1]\big]=\frac72+\frac72=7$ e $\mathbb{E}[X_1\mid X=5]=\sum_{x=1}^4x\cdot\frac{1/36}{4/36}=\frac52$ (slide, p. 28).

> [!example] Processo che genera copie di sé stesso
> Un processo $S$ genera ricorsivamente un numero di copie distribuito come $B(n,p)$, indipendente per ogni chiamata. Se $Y_i$ è il numero di processi alla generazione $i$ ($Y_0=1$), condizionando su $Y_{i-1}$ si ha $\mathbb{E}[Y_i\mid Y_{i-1}]=Y_{i-1}\,np$, quindi $\mathbb{E}[Y_i]=(np)^i$ e il numero totale atteso di copie è $\sum_{i\ge0}(np)^i$: illimitato se $np\ge1$, uguale a $\frac1{1-np}$ se $np<1$.
## Analisi del caso medio e disuguaglianze di concentrazione
Lezione 4 (15/10/2026): si distingue l'analisi di un algoritmo randomizzato su un input peggiore dall'**analisi del caso medio** di un algoritmo deterministico su un input casuale, rifacendo il quicksort nei due modi a partire dal [randomized quicksort](#Randomized%20quicksort) della lezione precedente. Seguono una classificazione degli algoritmi randomizzati per problemi decisionali, la **distribuzione geometrica** con il problema del **coupon collector** e i primi strumenti per misurare quanto una variabile aleatoria si discosta dal suo valore atteso: varianza, **disuguaglianza di Markov** e **disuguaglianza di Chebyshev**. Slide: MITZ_UPFAL_Chapter-2, pp. 22-25 e 37-43 (quicksort deterministico, classificazione, geometrica, coupon collector) e MITZ_UPFAL_Chapter-3, pp. 1-12 (Markov, varianza, Chebyshev); le pp. 30-38 del Chapter-3 non sono state viste a lezione.
### Algoritmi randomizzati e analisi del caso medio
#### Il randomized quicksort, ancora
Nel randomized quicksort il numero di confronti è una variabile aleatoria definita sullo spazio delle scelte dei pivot $y$; anche **quanti** pivot si scelgono è aleatorio (in alcune esecuzioni l'albero delle chiamate è profondo $\log n$, in altre $n$). Il teorema dice che, **per qualunque input fissato**, anche il peggiore, il numero atteso di confronti è $O(n \log n)$: il caso peggiore riguarda l'input, il valore atteso riguarda le scelte dell'algoritmo. L'analisi si basava su [indicatrici e linearità](#Dimostrazione%20con%20la%20linearit%C3%A0): $s_i$ e $s_j$ si confrontano con probabilità $2/(j - i + 1)$, e la somma dà la serie armonica.

La probabilità entra però nell'algoritmica in due modi diversi.
- **Algoritmi randomizzati**: l'algoritmo, oltre a confronti, cicli e strutture dati, ogni tanto **lancia un bit casuale** e decide in base al risultato. L'input è nel caso peggiore, scelto da un **avversario** che conosce il codice ma **non** le scelte casuali fatte durante l'esecuzione (sa che al passo 33 si sceglierà un pivot a caso, non quale). L'avversario sceglie l'input "a bocce ferme", prima dell'esecuzione. È la stessa ipotesi su cui si regge la crittografia: l'avversario non legge i numeri casuali del sistema.
- **Analisi del caso medio** (*average case analysis*, o analisi probabilistica): l'algoritmo è **deterministico**, e si assume invece un **modello statistico dell'input**, cioè uno spazio di tutti gli input possibili con una distribuzione di probabilità. Le grandezze (tempo, spazio) sono valori attesi rispetto a quella distribuzione.

I due approcci si possono anche combinare.

> [!example] Dijkstra nel caso medio
> Normalmente Dijkstra si analizza sul grafo peggiore. Un'analisi del caso medio fissa $n$ e considera **tutti** i grafi con $n$ nodi: sono un numero esponenziale ma finito, quindi si può mettere su di essi la distribuzione uniforme e calcolare il numero atteso di confronti su un grafo scelto a caso.
#### Quicksort deterministico su input casuale
Per l'ordinamento lo spazio degli input sembra infinito (gli elementi sono reali qualsiasi). Ma a un algoritmo per confronti non interessa se un valore è 56 o 57,1: conta solo l'**ordine relativo** degli elementi. Fissato $n$ e chiamati $s_1 < s_2 < \dots < s_n$ gli elementi ordinati, gli input possibili sono le $n!$ **permutazioni**.

> [!quote] Modello di input uniforme
> L'input è una permutazione di $s_1, \dots, s_n$ scelta uniformemente a caso: ciascuna delle $n!$ permutazioni ha probabilità $1/n!$.

Si analizza la versione **deterministica** del quicksort, in cui il pivot è sempre il **primo** elemento della lista corrente.

```pseudo
\begin{algorithm}
\caption{DetQuickSort($S$)}
\begin{algorithmic}
\If{$|S| \leq 1$}
  \State \Return $S$
\EndIf
\State $y \gets$ primo elemento di $S$
\State $S_1 \gets$ elementi di $S$ minori di $y$, nell'ordine in cui compaiono
\State $S_2 \gets$ elementi di $S$ maggiori di $y$, nell'ordine in cui compaiono
\State \Return \Call{DetQuickSort}{$S_1$}, $y$, \Call{DetQuickSort}{$S_2$}
\end{algorithmic}
\end{algorithm}
```

Nel caso peggiore (ad esempio un vettore già ordinato al contrario) fa $\Theta(n^2)$ confronti.

> [!quote] Teorema
> Se l'input è una permutazione uniforme, il numero atteso di confronti di DetQuickSort è $O(n \log n)$.

La dimostrazione ricalca quella del randomized quicksort, con le stesse indicatrici $X_{ij}$. Cambia solo il **motivo** per cui $\Pr[X_{ij} = 1] = 2/(j - i + 1)$: $s_i$ e $s_j$ restano nella stessa sottolista finché il pivot non è uno degli elementi $s_i, \dots, s_j$, e il pivot è sempre il primo della sottolista nell'ordine dell'input. Quindi si confrontano se e solo se, tra i $j - i + 1$ elementi $s_i, \dots, s_j$, il **primo a comparire nell'input** è $s_i$ o $s_j$. Nella permutazione uniforme ognuno di quei $j - i + 1$ elementi ha la stessa probabilità di essere il primo: casi favorevoli 2 su $j - i + 1$. La somma dà di nuovo la serie armonica.

> [!warning] Due enunciati diversi
> Il risultato è identico nella forma, $O(n \log n)$ atteso, ma ha un significato completamente diverso. Per il randomized quicksort l'input è **fissato e arbitrario** e il valore atteso è sulle **scelte dell'algoritmo**. Per il quicksort deterministico l'algoritmo non genera alcuno spazio di probabilità e il valore atteso è sul **modello dell'input**. Se le permutazioni non sono equiprobabili (ad esempio con elementi in posizioni ricorrenti) l'analisi del caso medio non vale più.
>
> (Dalle slide, Chapter-2 p. 24) Inoltre le esecuzioni ripetute di un algoritmo randomizzato sono indipendenti tra loro, mentre un algoritmo deterministico ripetuto sullo stesso input dà sempre lo stesso risultato.

> [!info] Perché si chiama *quick* sort
> Anche selection sort e insertion sort costano $\Theta(n^2)$ nel caso peggiore, ma per il quicksort le permutazioni "cattive" sono **poche**: l'avversario deve disporre gli elementi in modo molto particolare. Per il selection sort, invece, **tutti** gli input costano $\Theta(n^2)$. Il modello statistico dell'input fa emergere questa differenza, ed è per questo che la sua costruzione, con le assunzioni dichiarate esplicitamente, è importante quanto l'algoritmo.
#### Tipi di algoritmi randomizzati
Per un **problema decisionale**, in cui ogni istanza ha risposta sì o no (un grafo è connesso? è 3-colorabile?), un algoritmo randomizzato può essere:
- a **errore bilaterale** (*two-sided error*): probabilità di errore maggiore di zero sia sulle istanze sì sia sulle istanze no;
- a **errore unilaterale** (*one-sided error*): sbaglia solo su uno dei due tipi di istanza. Sono di questo tipo l'[identity testing tra polinomi](#Soluzione%20randomizzata) e la [verifica del prodotto tra matrici](#Verifica%20del%20prodotto%20tra%20matrici%20%28Freivalds%29): se rispondono "diversi" hanno sempre ragione;
- **Las Vegas**: quando risponde, risponde sempre correttamente, ma a volte non risponde. Per la soddisfacibilità di una formula in forma normale congiuntiva, ad esempio, può dire "sì" (ed è certo), "no" (ed è certo) oppure "?". Se la probabilità di "?" è al più $1/3$, ripetendo l'algoritmo cresce la confidenza di ottenere prima o poi la risposta.

I problemi di ottimizzazione si riducono a problemi decisionali con un parametro: invece del numero minimo di colori, ci si chiede se esiste una colorazione con al più $k$ colori.

> [!warning] Definizioni delle slide
> Le slide (Chapter-2, p. 25) chiamano **Monte Carlo** un algoritmo randomizzato che può produrre una soluzione sbagliata (a un lato se per un problema decisionale sbaglia su una sola delle due risposte, a due lati altrimenti) e **Las Vegas** uno che produce **sempre** l'output corretto, e aggiungono che in entrambi i casi il **tempo di esecuzione è una variabile aleatoria**. Due differenze rispetto agli appunti: il tempo deterministico del Monte Carlo (lezione 2) vale per gli algoritmi visti ma non fa parte della definizione generale, e la variante del Las Vegas che può rispondere "?" è quella spiegata a lezione e non compare nelle slide.

> [!info] Domanda a lezione: e il randomized quicksort?
> L'ordinamento non è un problema decisionale: non ci sono istanze sì e istanze no. È un problema di **ricerca**, e si può vedere come problema di **ottimizzazione**: data la permutazione in input, minimizzare il numero di **inversioni** nella permutazione in uscita (il minimo è sempre 0). Il randomized quicksort risponde sempre correttamente; la casualità serve solo a migliorare l'efficienza.
### Distribuzione geometrica
> [!quote] Variabile geometrica
> Si ripete un esperimento che ha successo con probabilità $p$, in modo indipendente a ogni tentativo. La variabile **geometrica** $X$ di parametro $p$ conta il numero di tentativi fino al primo successo compreso:
>
> $$\Pr[X = n] = (1 - p)^{n - 1}\,p \qquad n = 1, 2, \dots$$

I primi $n - 1$ tentativi devono fallire, ciascuno con probabilità $1 - p$, e l'$n$-esimo deve riuscire; per l'indipendenza le probabilità si moltiplicano. Ad esempio, $X$ può contare i lanci di moneta fino alla prima testa: anche 100 000 croci di fila sono improbabili ma possibili.

> [!quote] Assenza di memoria
> Per ogni $n \geq 1$ e $k \geq 0$:
>
> $$\Pr[X = n + k \mid X > k] = \Pr[X = n]$$

Sapere che i primi $k$ tentativi sono falliti non cambia nulla: è come ripartire da zero. Per questo non ha senso puntare su un numero "in ritardo" al lotto. *Dimostrazione*: per definizione di probabilità condizionata il membro sinistro vale $\Pr[X = n + k] / \Pr[X > k]$; il numeratore è $(1 - p)^{n + k - 1} p$ e il denominatore, una serie geometrica, vale $\sum_{i \geq k} (1 - p)^i p = (1 - p)^k$. Il rapporto è $(1 - p)^{n - 1} p$.

Per una variabile a valori naturali vale

$$\mathbb{E}[X] = \sum_{i=1}^{\infty} \Pr[X \geq i]$$

perché, scrivendo $\Pr[X \geq i] = \sum_{j \geq i} \Pr[X = j]$ e scambiando le somme, il termine $\Pr[X = j]$ compare esattamente $j$ volte, una per ogni $i \leq j$. Per la geometrica $\Pr[X \geq i] = (1 - p)^{i - 1}$, quindi

$$\mathbb{E}[X] = \sum_{i=1}^{\infty} (1 - p)^{i - 1} = \frac{1}{p}$$

Con una moneta equa servono in media 2 lanci per la prima testa; con probabilità di successo $1/150$ servono in media 150 tentativi.

(Dalle slide, Chapter-3 p. 27 e Chapter-2 p. 41) Dimostrazione alternativa: si condiziona sul primo tentativo. Se $Z$ è il numero di tentativi dopo il primo, $\mathbb{E}[X]=(1-p)\mathbb{E}[Z+1]+p\cdot1$; per l'assenza di memoria $Z$ è geometrica come $X$, quindi $\mathbb{E}[X]=(1-p)\mathbb{E}[X]+1$, cioè $\mathbb{E}[X]=1/p$. Con lo stesso metodo (Chapter-3 pp. 30-32; svolto nella lezione 5, dal diario) $\mathbb{E}[X^2]=\frac{2-p}{p^2}$ e quindi $\mathrm{Var}[X]=\frac{1-p}{p^2}$.

> [!question] Domanda tipica d'esame
> Definisci la variabile geometrica, dimostra l'assenza di memoria e calcola $\mathbb{E}[X]$ in due modi.
#### Il coupon collector
> [!example] L'album di figurine
> Ogni pacchetto contiene una figurina scelta uniformemente a caso tra $n$, indipendentemente dalle precedenti. Quanti pacchetti servono in media per completare l'album? Lo stesso processo descrive l'allocazione online di risorse in cui ogni agente deve ricevere una risorsa almeno una volta.

Si divide il processo in **epoche**: l'epoca $i$ va dal momento in cui si ha l'$(i-1)$-esima figurina distinta a quello in cui si ottiene l'$i$-esima. Sia $X_i$ la sua durata.
- La prima figurina è sempre nuova, quindi $X_1 = 1$.
- Già $X_2$ è aleatoria: un collezionista sfortunato può trovare per cento volte la stessa figurina.
- Nell'epoca $i$ ci sono già $i - 1$ figurine, e ogni pacchetto ne porta una nuova con probabilità $p_i = 1 - \frac{i-1}{n} = \frac{n - i + 1}{n}$. Quindi $X_i$ è **geometrica** di parametro $p_i$.
- L'ultima epoca ha $p_n = 1/n$: tutte le figurine sono sempre equiprobabili, ma ne serve solo una. Per questo gli ultimi buchi dell'album sono i più lenti da riempire.

Il numero totale di pacchetti è $X = \sum_{i=1}^{n} X_i$ e, per linearità,

$$\mathbb{E}[X] = \sum_{i=1}^{n} \frac{1}{p_i} = \sum_{i=1}^{n} \frac{n}{n - i + 1} = n \sum_{k=1}^{n} \frac{1}{k} = n\,H_n = n \ln n + \Theta(n)$$

Lo stesso problema si enuncia come palline nelle scatole (dalle slide, Chapter-3 pp. 28-29): si lanciano palline in $n$ scatole indipendentemente e uniformemente, e $X$ è il numero di palline lanciate fino a che nessuna scatola è vuota; è il modello di [Bilanciamento del carico](#Bilanciamento%20del%20carico).

(Dalle slide, Chapter-3 pp. 33-35; l'analisi con Chebyshev è stata svolta nella lezione 5, dal diario.) Con Markov, $\Pr[X\ge2nH_n]\le\frac12$. Si fa meglio: le $X_i$ sono indipendenti e $\mathrm{Var}[X_i]\le1/p_i^2=\left(\frac n{n-i+1}\right)^2$, quindi $\mathrm{Var}[X]\le n^2\sum_{k=1}^n\frac1{k^2}\le\frac{\pi^2n^2}6$ e per Chebyshev $\Pr[|X-nH_n|\ge nH_n]\le\frac{\pi^2}{6H_n^2}=O\!\left(\frac1{\ln^2n}\right)$. Con un'analisi diretta: un fissato coupon manca dopo $n\ln n+cn$ pacchetti con probabilità $\left(1-\frac1n\right)^{n(\ln n+c)}<\frac1{e^cn}$, e per l'union bound ne manca almeno uno con probabilità minore di $e^{-c}$; dopo $2n\ln n$ pacchetti la probabilità è al più $\frac1n$.

> [!question] Domanda tipica d'esame
> Qual è il numero atteso di estrazioni per vedere tutti gli $n$ coupon almeno una volta? Spiega la divisione in epoche, perché la durata di ogni epoca è geometrica e con quale parametro, e dove si usa la linearità del valore atteso.
### Concentrazione attorno al valore atteso
In data mining non basta dire che un algoritmo ci mette tempo atteso $n \log n$: bisogna sapere **con che probabilità ci si discosta molto** dal valore atteso. Due distribuzioni possono avere lo stesso valore atteso ed essere completamente diverse:
- una **campana stretta** attorno alla media: nelle esecuzioni reali il tempo sarà quasi sempre vicino al valore atteso, ad esempio tra $\frac12 n \log n$ e $2 n \log n$, e il valore atteso è una buona previsione;
- una distribuzione a **due gobbe**, con la massa lontana a sinistra e a destra: il valore atteso non viene quasi mai osservato, e scommettere su di esso è pessimo.

> [!example] Tre giochi con valori attesi simili
> (Dalle slide, Chapter-3 p. 1.) (1) Con probabilità $\frac12$ si vince 1 dollaro, con probabilità $\frac12$ se ne perde 1. (2) Come (1) ma con 100 000 dollari. (3) Con probabilità $\frac1{1\,000\,000}$ si vincono 1 000 000 dollari, con probabilità $\frac12$ se ne pagano 5, altrimenti $0. I valori attesi sono $0$, $0$ e $1-2{,}5=-1{,}5$ dollari: piccoli e simili, ma i giochi sono molto diversi. Con un budget di 100 dollari nel primo si fanno tranquillamente un centinaio di tentativi, nel secondo si può fallire al primo.

(Chapter-3 p. 2) Analogamente, un lavoro da 1000 dollari a settimana e uno da 1 dollaro più un bonus di 1 000 000 dollari con probabilità $\frac1{1000}$ hanno valori attesi simili ma rischi diversi.

Studiare quanto una variabile si discosta dalla media è l'**analisi del secondo momento** (o della varianza).
#### Disuguaglianza di Markov
> [!quote] Disuguaglianza di Markov
> Sia $X$ una variabile aleatoria **non negativa**. Per ogni $a > 0$:
>
> $$\Pr[X \geq a] \leq \frac{\mathbb{E}[X]}{a}$$

*Dimostrazione.* Dalla definizione di valore atteso, trascurando i termini con $x < a$ (che sono non negativi) e minorando $x$ con $a$ negli altri:

$$\mathbb{E}[X] = \sum_x x \Pr[X = x] \geq \sum_{x \geq a} a \Pr[X = x] = a \Pr[X \geq a]$$

L'unica ipotesi è la non negatività: niente sull'indipendenza. Proprio per questo vale sempre, ma è molto **debole**.

> [!example] Troppe teste
> Lanciando $n$ monete eque, sia $X$ il numero di teste, con $\mathbb{E}[X] = n/2$. La probabilità di avere almeno $\frac34 n$ teste è
>
> $$\Pr\left[X \geq \tfrac34 n\right] \leq \frac{n/2}{3n/4} = \frac23$$
>
> Una costante, indipendente da $n$: secondo Markov la probabilità di stare lontano dalla media non diminuirebbe nemmeno con un milione di lanci. La **legge dei grandi numeri** (vedi [Media di più campioni e legge dei grandi numeri](#Media%20di%20pi%C3%B9%20campioni%20e%20legge%20dei%20grandi%20numeri)) dice il contrario: Markov non sfrutta l'indipendenza dei lanci.
#### Varianza
> [!quote] Varianza e deviazione standard
> La **varianza** di $X$ è il valore atteso del quadrato della distanza dalla media:
>
> $$\mathrm{Var}[X] = \mathbb{E}\big[(X - \mathbb{E}[X])^2\big] = \mathbb{E}[X^2] - \mathbb{E}[X]^2$$
>
> La **deviazione standard** è $\sigma[X] = \sqrt{\mathrm{Var}[X]}$.

Se la variabile sta spesso lontano dalla media la varianza è grande (le due gobbe); se è concentrata, come in una binomiale, è piccola. Il termine $\mathbb{E}[X^2]$ è il difficile: il quadrato non è lineare, e nei doppi prodotti entrano le **correlazioni**.

> [!example] Varianza di una Bernoulliana
> Per $X$ Bernoulliana di parametro $\frac12$:
>
> $$\mathrm{Var}[X] = \tfrac12\left(1 - \tfrac12\right)^2 + \tfrac12\left(0 - \tfrac12\right)^2 = \tfrac14$$
>
> In generale una Bernoulliana di parametro $p$ ha varianza $p(1 - p)$.

> [!quote] Variabili indipendenti
> Se $X$ e $Y$ sono **indipendenti**:
>
> $$\mathbb{E}[X\,Y] = \mathbb{E}[X]\,\mathbb{E}[Y] \qquad \mathrm{Var}[X + Y] = \mathrm{Var}[X] + \mathrm{Var}[Y]$$
>
> e lo stesso vale per somme di più variabili indipendenti a due a due.

La prima si dimostra dalla definizione: $\mathbb{E}[XY] = \sum_i \sum_j i\,j \Pr[(X = i) \cap (Y = j)]$, e per l'indipendenza la probabilità si fattorizza in $\Pr[X = i]\Pr[Y = j]$; la somma si separa nel prodotto dei due valori attesi. La seconda segue sviluppando il quadrato (la dimostrazione non è in programma). A differenza della [linearità del valore atteso](#Linearit%C3%A0%20del%20valore%20atteso), queste proprietà **richiedono** l'indipendenza.

Per una binomiale $B(n, \frac12)$, somma di $n$ Bernoulliane indipendenti, si ottiene quindi $\mathrm{Var}[X] = n/4$. In generale (dalle slide, Chapter-3 pp. 11-12) una binomiale $B(n,p)$ ha $\mathrm{Var}[X]=np(1-p)$.
#### Disuguaglianza di Chebyshev
> [!quote] Disuguaglianza di Chebyshev
> Per ogni variabile aleatoria $X$ e ogni $a > 0$:
>
> $$\Pr\big[\,|X - \mathbb{E}[X]| \geq a\,\big] \leq \frac{\mathrm{Var}[X]}{a^2}$$

*Dimostrazione.* L'evento $|X - \mathbb{E}[X]| \geq a$ coincide con $(X - \mathbb{E}[X])^2 \geq a^2$. La variabile $(X - \mathbb{E}[X])^2$ è non negativa, quindi per Markov

$$\Pr\big[(X - \mathbb{E}[X])^2 \geq a^2\big] \leq \frac{\mathbb{E}\big[(X - \mathbb{E}[X])^2\big]}{a^2} = \frac{\mathrm{Var}[X]}{a^2}$$

Due forme equivalenti, molto usate:
- con $a = t\,\sigma[X]$ (nelle slide, Chapter-3 p. 7, il moltiplicatore si chiama $a$: $\Pr[|X - \mathbb{E}[X]| \geq a\,\sigma[X]] \leq 1/a^2$): $\Pr[|X - \mathbb{E}[X]| \geq t\,\sigma[X]] \leq 1/t^2$;
- con un errore **relativo** $a = \varepsilon\,\mathbb{E}[X]$: $\Pr[|X - \mathbb{E}[X]| \geq \varepsilon\,\mathbb{E}[X]] \leq \dfrac{\mathrm{Var}[X]}{\varepsilon^2\,\mathbb{E}[X]^2}$.

> [!example] Troppe teste, con Chebyshev
> Si riprende il lancio di $n$ monete. Avere almeno $\frac34 n$ teste significa discostarsi dalla media $n/2$ di almeno $n/4 = \frac12\,\mathbb{E}[X]$. Con $\varepsilon = \frac12$ e $\mathrm{Var}[X] = n/4$:
>
> $$\Pr\left[X \geq \tfrac34 n\right] \leq \Pr\left[|X - \tfrac n2| \geq \tfrac n4\right] \leq \frac{n/4}{(n/4)^2} = \frac{4}{n}$$
>
> La probabilità ora **tende a zero** al crescere di $n$, e la stima copre entrambe le code. La differenza rispetto a Markov viene dall'aver usato l'indipendenza dei lanci, attraverso la varianza.

> [!info] Verifica con le slide
> Il risultato $4/n$ è confermato dalle slide (MITZ_UPFAL_Chapter-3, p. 10): $\Pr[X\ge\frac34N]\le\Pr[|X-\mathbb{E}[X]|\ge\frac{\mathbb{E}[X]}2]\le\frac{N/4}{(N^2/4)(1/4)}=\frac4N$, un bound molto migliore di quello di Markov.
#### Media di più campioni e legge dei grandi numeri
(Dalle slide, Chapter-3 pp. 36-38; non visto a lezione.) Per ogni costante $a$, $\mathrm{Var}[aX]=a^2\mathrm{Var}[X]$. Se $X_1,\dots,X_n$ sono indipendenti e identicamente distribuite e $\bar X=\frac1n\sum_iX_i$, allora $\mathrm{Var}[\bar X]=\frac1{n^2}\,n\,\mathrm{Var}[X_i]=\frac1n\mathrm{Var}[X_i]$: la media di più campioni è più concentrata. Con Chebyshev si ottiene la **legge debole dei grandi numeri**, $\Pr[|\bar X_n-\mathbb{E}[X]|>\varepsilon]\le\frac{\mathrm{Var}[X_i]}{n\varepsilon^2}\to0$ per ogni $\varepsilon>0$.

> [!question] Domanda tipica d'esame
> Enuncia e dimostra le disuguaglianze di Markov e di Chebyshev. Applicale alla probabilità di ottenere almeno $\frac34 n$ teste su $n$ lanci indipendenti e spiega perché Chebyshev dà un risultato molto migliore.
## Mediana randomizzata con il campionamento
Lezione 5 (20/10/2026), slide MEDIAN-andy-10-2025, pp. 13-27: prima applicazione algoritmica della [disuguaglianza di Chebyshev](#Disuguaglianza%20di%20Chebyshev). Si calcola la **mediana** di $n$ elementi in tempo lineare con alta probabilità: si estrae un **campione casuale** di $n^{3/4}$ elementi, lo si usa per isolare un piccolo intervallo che contiene la mediana e si ordina solo quello. L'analisi mostra che i tre modi in cui l'algoritmo può fallire hanno ciascuno probabilità $O(n^{-1/4})$. Le pp. 28-41 (geometrica, coupon collector, legge dei grandi numeri) sono state svolte almeno in parte nella stessa lezione: vedi [Il resto delle slide (pp. 28-41)](#Il%20resto%20delle%20slide%20%28pp.%2028-41%29).

> [!warning] Ricostruita dalle sole slide
> Di questa lezione non c'è registrazione: la sezione è ricostruita dalle slide. Argomenti e data vengono dal **diario ufficiale delle lezioni** del docente, quindi sono certi; manca ciò che ha detto a voce. Le slide sono MEDIAN-andy-10-2025.pdf, versione annotata a mano del capitolo 3 del Mitzenmacher-Upfal (le pp. 13-27 corrispondono alle pp. 13-24 di MITZ_UPFAL_Chapter-3, più tre pagine scritte a mano, le pp. 16, 23 e 25); le annotazioni potrebbero risalire all'anno precedente (il file è dell'ottobre 2025). Dal diario: ripasso della varianza, algoritmo per la mediana analizzato con Chebyshev, varianza della geometrica applicata a *balls into bins* (il [coupon collector](#Il%20coupon%20collector)). La [lezione di riepilogo del 22/12](#Ripasso%20del%2022%2012), registrata, aggiunge che l'analisi di $E_3$ era stata **saltata**.

È diversa dalla mediana di una variabile aleatoria vista nel [Valore atteso](#Valore%20atteso): qui è un elemento di un insieme finito. Ordinando l'insieme la si trova in $O(n\log n)$; esiste un algoritmo deterministico $O(n)$, ma è complicato e, annota il docente, "not suitable for most Big Data apps" (p. 13). L'obiettivo è un algoritmo randomizzato **semplice** e **lineare**.

> [!quote] Problema (slide p. 14)
> **Input**: un insieme $S$ di $n=2k+1$ elementi di un universo totalmente ordinato. **Output**: il $(k+1)$-esimo elemento più grande di $S$.

Nel disegno delle slide gli elementi ordinati sono $s_1<s_2<\dots<s_n$ e la mediana è quella in mezzo. Nel seguito $M$ indica la mediana di $S$.
### L'algoritmo
> [!quote] Algoritmo (slide p. 15)
> Si sceglie un campione $R$ abbastanza grande da essere "ben distribuito", si prendono due elementi $d$ e $u$ di $R$ appena sotto e appena sopra la mediana del campione, e si raccolgono in $C$ gli elementi di $S$ compresi tra loro. Se il campione è buono, $M\in C$ e $C$ è piccolo.

```pseudo
\begin{algorithm}
\caption{MedianaRandomizzata($S$)}
\begin{algorithmic}
\State $R \gets$ multiinsieme di $n^{3/4}$ elementi di $S$, scelti indipendentemente e uniformemente con reinserimento
\State ordina $R$
\State $d \gets$ il $(\frac12 n^{3/4}-\sqrt n)$-esimo elemento più piccolo di $R$
\State $u \gets$ il $(\frac12 n^{3/4}+\sqrt n)$-esimo elemento più piccolo di $R$
\State confrontando ogni $x \in S$ con $d$ e $u$: $C \gets \{x \in S : d \le x \le u\}$, $\ell_d \gets |\{x \in S : x < d\}|$, $\ell_u \gets |\{x \in S : x > u\}|$
\If{$\ell_d > n/2 \lor \ell_u > n/2$}
  \State \Return FAIL
\EndIf
\If{$|C| > 4n^{3/4}$}
  \State \Return FAIL
\EndIf
\State ordina $C$
\State \Return il $(\lfloor n/2\rfloor-\ell_d+1)$-esimo elemento di $C$ nell'ordine crescente
\end{algorithmic}
\end{algorithm}
```

Le annotazioni a p. 15 indicano $d\in R^-$ e $u\in R^+$ (la metà inferiore e superiore del campione), segnano come **lineari** il calcolo di $C$, $\ell_d$, $\ell_u$, e spiegano l'ultimo passo: $C$ "parte" da $\ell_d$, cioè il primo elemento di $C$ ha posizione $\ell_d+1$ in $S$. Se $M\in C$, la sua posizione dentro $C$ è quindi $(k+1)-\ell_d=\lfloor n/2\rfloor-\ell_d+1$.

**Costo** (nostra aggiunta, dai pezzi delle slide). Estrarre $R$ costa $O(n^{3/4})$ e ordinarlo $O(n^{3/4}\log n)=o(n)$; i confronti con $d$ e $u$ sono $2n$; se non si è fallito, $|C|\le4n^{3/4}$ e ordinarlo costa ancora $o(n)$. In totale $O(n)$. L'intuizione delle slide (p. 17) è più generale: un insieme di taglia minore di $n/\log n$ si ordina in tempo lineare.

**Quando risponde, risponde bene** (nostra aggiunta). Se $\ell_d\le n/2$, almeno $k+1$ elementi di $S$ sono $\ge d$, quindi $M\ge d$; simmetricamente $\ell_u\le n/2$ dà $M\le u$. Superati i due test, $M\in C$ e l'ultimo passo restituisce proprio $M$. L'algoritmo non dà mai una risposta sbagliata: al più risponde FAIL, e si può ripetere (è il comportamento Las Vegas descritto in [Tipi di algoritmi randomizzati](#Tipi%20di%20algoritmi%20randomizzati)).
#### Come si costruisce il campione
Pagina scritta a mano (p. 16): $R$ si costruisce con $n^{3/4}$ estrazioni con reinserimento.

```pseudo
\begin{algorithm}
\caption{CostruisciCampione($S$)}
\begin{algorithmic}
\State $R \gets \emptyset$
\For{$i = 1$ \To $n^{3/4}$}
  \State scegli $v \in S$ uniformemente a caso
  \State $R \gets R \cup \{v\}$ \Comment{$v$ resta in $S$}
\EndFor
\State \Return $R$
\end{algorithmic}
\end{algorithm}
```

> [!quote] Fatto (slide p. 16)
> Per ogni $v\in S$:
>
> $$\Pr[v\in R]=1-\left(1-\frac1n\right)^{n^{3/4}}\sim1-e^{-n^{3/4}/n}\sim\frac1{n^{1/4}}=\frac{n^{3/4}}n$$

Il primo passaggio è il complemento di "$v$ non viene mai estratto" ($n^{3/4}$ estrazioni indipendenti, ciascuna manca $v$ con probabilità $1-\frac1n$); il secondo usa $1-x\le e^{-x}$ (vedi [Corretto con alta probabilità](#Corretto%20con%20alta%20probabilit%C3%A0)), che per $x=\frac1n$ piccolo è quasi un'uguaglianza; il terzo usa $1-e^{-y}\approx y$ per $y=n^{-1/4}$ piccolo (nostra aggiunta). Ogni elemento di $S$ finisce nel campione con la stessa probabilità, circa $n^{-1/4}$, e la taglia attesa del campione è $\mathbb{E}[|R|]\sim n^{3/4}$.
### Perché funziona: intuizione
Il campione è sparso "più o meno" uniformemente tra gli elementi di $S$ (slide p. 17). Con $b=\frac12n^{3/4}-\sqrt n$, con alta probabilità valgono tre ipotesi:
1. più di $b$ campioni sono **minori** della mediana ($|R^<|\ge b$): allora $d\le M$;
2. più di $b$ campioni sono **maggiori** della mediana ($|R^>|\ge b$): allora $u\ge M$;
3. la mediana sta in $C$ e $|C|$ è piccolo (le slide: $|C|<n/\log n$).

Annotazione a p. 17: "se tutte le ipotesi 1-3 sono vere, il $(\lfloor n/2\rfloor-\ell_d+1)$-esimo elemento di $C$ è la mediana".

Perché proprio $n^{3/4}$ e $\pm\sqrt n$ è spiegato a voce nella [ripresa della lezione 6](#Ripresa%20la%20mediana%20con%20il%20campionamento): la finestra $\pm\sqrt n$ è molto più larga della deviazione standard del numero di campioni sotto la mediana, che è $\frac12n^{3/8}$, e quindi uscirne è improbabile. Ogni campione "rappresenta" circa $n/n^{3/4}=n^{1/4}$ elementi di $S$, quindi tra $d$ e $u$, che distano $2\sqrt n$ posizioni nel campione, ci si aspettano circa $2\sqrt n\cdot n^{1/4}=2n^{3/4}$ elementi di $S$: da qui la soglia $4n^{3/4}$ per $|C|$, con un margine di un fattore 2 (nostra aggiunta).
### Gli eventi cattivi
Slide pp. 18-19. Si numerano i campioni $x_1,\dots,x_{n^{3/4}}$ e si definiscono le indicatrici

$$Y_1^i=\begin{cases}1&\text{se il campione }x_i\text{ è minore della mediana}\\0&\text{altrimenti}\end{cases}\qquad Y_1=\sum_{i=1}^{n^{3/4}}Y_1^i$$

cioè $Y_1$ è il numero di campioni sotto la mediana; analogamente $Y_2$ è il numero di campioni sopra la mediana.

> [!quote] Eventi cattivi (slide p. 18)
> L'algoritmo **non** calcola la mediana in tempo $O(n)$ se e solo se accade almeno uno dei tre eventi:
> - $E_1$: $Y_1<\frac12n^{3/4}-\sqrt n$, cioè $R$ è troppo spostato a destra e $d$ è troppo grande;
> - $E_2$: $Y_2<\frac12n^{3/4}-\sqrt n$, il caso simmetrico ($u$ troppo piccolo);
> - $E_3$: $|C|$ troppo grande, cioè $R$ non è ben distribuito.

In $E_1$ il $(\frac12n^{3/4}-\sqrt n)$-esimo campione non è più sotto la mediana, quindi $d\ge M$ e (se $d>M$) l'algoritmo fallisce al test su $\ell_d$; $E_2$ è il simmetrico, con $u\le M$ (nostra aggiunta).

Lo spazio di probabilità (p. 19) è l'insieme di tutte le scelte con ripetizione di $n^{3/4}$ elementi tra $n$, e ha $n^{n^{3/4}}$ punti; ogni punto determina i valori di $Y_1$, $Y_2$ e $|C|$. Calcolare direttamente le probabilità è troppo complicato: si usano le **disuguaglianze sulla deviazione dal valore atteso**.
### Teorema 1: $E_1$ ed $E_2$
Le $Y_1^i$ sono Bernoulliane di parametro $\Pr[Y_1^i=1]\approx\frac12$ e, annota il docente, sono **mutuamente indipendenti**, perché le estrazioni lo sono (p. 20). Quindi, come per la [binomiale](#Bernoulliana%20e%20binomiale) e per la [varianza di una somma di variabili indipendenti](#Varianza):

$$\mathbb{E}[Y_1]=\frac12n^{3/4}\qquad\mathrm{Var}[Y_1]=\sum_{i=1}^{n^{3/4}}\mathrm{Var}[Y_1^i]=n^{3/4}\cdot\frac14$$

> [!info] Il "$\approx\frac12$"
> Le slide scrivono "not counting the median itself" (p. 20). Precisamente gli elementi sotto la mediana sono $k=\frac{n-1}2$, quindi $\Pr[Y_1^i=1]=\frac kn=\frac12-\frac1{2n}$, $\mathbb{E}[Y_1]$ è leggermente minore di $\frac12n^{3/4}$ e $\mathrm{Var}[Y_1^i]\le\frac14$. La differenza, $\frac12n^{-1/4}$, è trascurabile rispetto alla finestra $\sqrt n$ e non cambia il risultato (nostra aggiunta).

> [!quote] Teorema 1 (slide p. 21)
>
> $$\Pr[E_1]\le\frac14n^{-1/4}\qquad\Pr[E_2]\le\frac14n^{-1/4}\qquad\Pr[E_1\cup E_2]\le\frac24n^{-1/4}$$

*Dimostrazione.*
1. Se accade $E_1$, allora $Y_1$ sta sotto il suo valore atteso $\frac12n^{3/4}$ di più di $\sqrt n$, quindi $|Y_1-\mathbb{E}[Y_1]|>\sqrt n$.
2. Per [Chebyshev](#Disuguaglianza%20di%20Chebyshev) con $a=\sqrt n$ e $\mathrm{Var}[Y_1]=\frac14n^{3/4}$:

$$\Pr\left[Y_1<\tfrac12n^{3/4}-\sqrt n\right]\le\Pr\big[|Y_1-\mathbb{E}[Y_1]|>\sqrt n\big]\le\frac{\mathrm{Var}[Y_1]}{n}=\frac{n^{3/4}/4}{n}=\frac14n^{-1/4}$$

3. Per $E_2$ si ripete lo stesso ragionamento con $Y_2$.
4. Per lo [union bound](#Richiami%20di%20probabilit%C3%A0), $\Pr[E_1\cup E_2]\le\Pr[E_1]+\Pr[E_2]\le\frac24n^{-1/4}$. $\blacksquare$

Il docente annota "w.h.p." (*with high probability*): la probabilità di errore va a zero come l'inverso di un polinomio, come richiesto dalla definizione di [alta probabilità](#Corretto%20con%20alta%20probabilit%C3%A0).
### Lemma: $E_3$
> [!quote] Lemma (slide p. 22)
>
> $$\Pr[E_3]\le\frac12n^{-1/4}$$

Si spezza $E_3$ in due eventi:
- $\mathcal E_{3,1}$: almeno $2n^{3/4}$ elementi di $C$ sono **maggiori** della mediana;
- $\mathcal E_{3,2}$: almeno $2n^{3/4}$ elementi di $C$ sono **minori** della mediana.

**Se $|C|>4n^{3/4}$, accade almeno uno dei due** (pp. 22-23). È un fatto deterministico, che vale "per definizione di mediana": $M$ divide gli elementi di $C$ in quelli maggiori e quelli minori di $M$ (più eventualmente $M$ stesso); se entrambe le parti avessero meno di $2n^{3/4}$ elementi, $C$ ne avrebbe al più $4n^{3/4}$. Anzi, la pagina scritta a mano osserva che vale per **qualunque** $x\in S$ al posto di $M$ (p. 23).
#### Limitare $\mathcal E_{3,1}$
Sia $r=n^{3/4}$ la taglia del campione e $\delta=\sqrt n$ (notazione delle pp. 25-26). Ricordiamo che $u$ è il $(\frac12r+\delta)$-esimo elemento di $R$ ordinato e, per definizione di $C$, è il **più grande** elemento di $C$ (p. 24).

> [!quote] Claim 1 (slide p. 25)
> Poiché $u$ è il $(\frac12r+\delta)$-esimo elemento di $R$, i campioni maggiori di $u$ sono almeno
>
> $$r-\left(\tfrac12r+\delta\right)=\tfrac12r-\delta=\tfrac12n^{3/4}-\sqrt n$$

È "triviale": si contano le posizioni di $R$ da quella di $u$ in poi.

> [!quote] Claim 2 (slide p. 25)
> Se accade $\mathcal E_{3,1}$, allora $u$ ha posizione almeno $\frac12n+2r$ nell'ordine crescente di $S$; quindi gli elementi di $S$ maggiori di $u$ sono tutti tra i $\frac12n-2n^{3/4}$ più grandi di $S$.

*Dimostrazione.* $M$ ha posizione circa $\frac12n$; sotto $\mathcal E_{3,1}$ ci sono almeno $2r$ elementi di $C$ sopra $M$, e tutti gli elementi di $C$ sono $\le u$. Quindi sopra $M$ e fino a $u$ ci sono almeno $2r$ elementi, e $u$ ha posizione almeno $\frac12n+2r$. $\blacksquare$

> [!quote] Lemma A (slide p. 25)
> Da Claim 1 e Claim 2: se accade $\mathcal E_{3,1}$, almeno $\frac12n^{3/4}-\sqrt n$ campioni di $R$ sono stati estratti tra i $\frac12n-2n^{3/4}$ elementi più grandi di $S$.

Le slide (p. 24) riassumono la stessa catena: almeno $2n^{3/4}$ elementi di $C$ sopra la mediana $\Rightarrow$ $u$ è almeno il $(\frac12n+2n^{3/4})$-esimo in $S$ $\Rightarrow$ $R$ ha almeno $\frac12n^{3/4}-\sqrt n$ campioni tra i $\frac12n-2n^{3/4}$ elementi più grandi di $S$.

> [!warning] "Largest" nelle slide
> La pagina scritta a mano (p. 25) dice che $u$ è almeno il "$(\frac12n+2r)$-largest" in $S$ e conclude "tra i $(\frac12n+2r)$-largest"; la slide stampata (p. 24) dice "among the $\frac12n-2n^{3/4}$ largest". Le due frasi sono coerenti solo se la prima conta la posizione dal **più piccolo**: gli elementi sopra $u$ sono al più $n-(\frac12n+2r)=\frac12n-2r$. Qui si usa questa lettura, che è quella della dimostrazione stampata.

Si definisce ora (p. 24) la variabile che conta questi campioni:

$$X_i=\begin{cases}1&\text{se l'}i\text{-esimo campione è tra i }\frac12n-2n^{3/4}\text{ elementi più grandi di }S\\0&\text{altrimenti}\end{cases}\qquad X=\sum_{i=1}^{n^{3/4}}X_i$$

Per il Lemma A, $\mathcal E_{3,1}$ implica $X\ge\frac12n^{3/4}-\sqrt n$.

*Dimostrazione del Lemma su $E_3$* (slide pp. 26-27).
1. Ogni campione è uniforme su $S$, quindi

$$\Pr[X_i=1]=\frac{\frac12n-2n^{3/4}}{n}=\frac12-2n^{-1/4}$$

e, essendo $X_i$ indicatrice, $\mathbb{E}[X_i]=\mathbb{E}[X_i^2]=\frac12-2n^{-1/4}$.
2. $\mathrm{Var}[X_i]=\mathbb{E}[X_i^2]-\mathbb{E}[X_i]^2\le\frac14$ (una Bernoulliana di parametro $p$ ha varianza $p(1-p)\le\frac14$).
3. Per linearità e per l'indipendenza delle estrazioni:

$$\mathbb{E}[X]=n^{3/4}\left(\tfrac12-2n^{-1/4}\right)=\tfrac12n^{3/4}-2\sqrt n\qquad\mathrm{Var}[X]\le\tfrac14n^{3/4}$$

4. L'evento $X\ge\frac12n^{3/4}-\sqrt n$ significa che $X$ supera il suo valore atteso di almeno $(\frac12n^{3/4}-\sqrt n)-(\frac12n^{3/4}-2\sqrt n)=\sqrt n$. Per Chebyshev:

$$\Pr[\mathcal E_{3,1}]\le\Pr\left[X\ge\tfrac12n^{3/4}-\sqrt n\right]\le\Pr\big[|X-\mathbb{E}[X]|\ge\sqrt n\big]\le\frac{\mathrm{Var}[X]}{n}\le\frac{n^{3/4}/4}{n}=\frac14n^{-1/4}$$

5. Simmetricamente $\Pr[\mathcal E_{3,2}]\le\frac14n^{-1/4}$.
6. Poiché $E_3\subseteq\mathcal E_{3,1}\cup\mathcal E_{3,2}$, per lo union bound $\Pr[E_3]\le\frac12n^{-1/4}$. $\blacksquare$
### Teorema finale
> [!quote] Teorema (slide p. 27)
> L'algoritmo MedianaRandomizzata calcola la mediana in tempo $O(n)$ con probabilità almeno
>
> $$1-\big(\Pr[E_1]+\Pr[E_2]+\Pr[E_3]\big)\ge1-\frac14n^{-1/4}-\frac14n^{-1/4}-\frac12n^{-1/4}=1-\frac1{n^{1/4}}$$

È lo union bound sui tre eventi cattivi: non serve sapere come dipendono tra loro.

> [!warning] Precisazioni sulle slide
> - L'evento $E_3$ è scritto come $|C|>n/\log n$ (pp. 17-18 e 22), mentre l'algoritmo e la dimostrazione usano la soglia $4n^{3/4}$: per $n$ abbastanza grande $4n^{3/4}<n/\log n$, quindi la dimostrazione copre anche l'evento delle slide.
> - Nella definizione di $\mathcal E_{3,1}$ le slide alternano "almeno $2n^{3/4}$" (p. 22) e "$>2n^{3/4}$" (p. 23): per l'argomento non cambia nulla.
> - Con soli strumenti del secondo momento l'errore è $n^{-1/4}$, piccolo ma polinomiale con esponente basso. Con i [bound di Chernoff](#I%20bound%20di%20Chernoff) della lezione 6 la stessa analisi darebbe una probabilità di errore molto più piccola (nostra osservazione, non nelle slide).

> [!question] Domanda tipica d'esame
> Descrivi l'algoritmo randomizzato per la mediana, spiega perché è lineare e dimostra che fallisce con probabilità al più $n^{-1/4}$. Dove si usa Chebyshev, dove l'indipendenza dei campioni, dove lo union bound?
>
> *Traccia con numeri* (nostro esempio). Con $n\approx10^8$: $|R|=n^{3/4}=10^6$ e $\sqrt n=10^4$, quindi $d$ è il $490\,000$-esimo campione e $u$ il $510\,000$-esimo. Ogni elemento di $S$ entra nel campione con probabilità circa $n^{-1/4}=\frac1{100}$. $Y_1$ ha media $5\cdot10^5$ e varianza $2{,}5\cdot10^5$ (deviazione standard 500): la finestra $10^4$ è 20 deviazioni standard, e Chebyshev dà $\Pr[E_1]\le\frac{2{,}5\cdot10^5}{10^8}=\frac1{400}$. $C$ ha circa $2n^{3/4}=2\cdot10^6$ elementi e si fallisce se supera $4\cdot10^6$. In tutto l'algoritmo fallisce con probabilità al più $n^{-1/4}=\frac1{100}$. Se $\ell_d=49\,010\,000$ e $n=2k+1$ con $k=5\cdot10^7$, la mediana è l'elemento $k-\ell_d+1=990\,001$ di $C$ ordinato.
### Ripasso del 22/12
Lezione 22 (22/12/2026), lezione di riepilogo su argomenti proposti dagli studenti, prima parte: il docente rifà l'algoritmo e l'analisi di $E_1$. Cosa aggiunge a quanto sopra:
- **A cosa serve questo argomento**: è un'applicazione di Chebyshev. Interessa capire quanto conta la **varianza** e come la si controlla, non i conti in sé.
- **L'analisi di $E_3$ era stata saltata a lezione** perché più complicata; le idee probabilistiche sono le stesse di $E_1$ ed $E_2$. Qui la dà solo a voce, "per curiosità".
- **Prima la logica, poi la probabilità**: se i test non falliscono, l'algoritmo trova la mediana con probabilità **1**. È un fatto combinatorio: $C$ non contiene solo i campioni, ma **tutti** gli elementi di $S$ compresi tra $d$ e $u$, quindi contiene $M$ e l'ordine dentro $C$ è quello di $S$ traslato di $\ell_d$. La probabilità entra solo nel dimostrare che i test falliscono di rado.
- **Costo**: ordinare $R$ costa $O(n^{3/4}\log n)$, cioè è **sublineare**.

> [!warning] Il $\lfloor n/2\rfloor$ dell'ultimo passo
> Uno studente chiede se in $\lfloor n/2\rfloor-\ell_d+1$ la $n$ sia la taglia di $S$ o quella di $C$. È quella di **$S$**: si cerca la posizione della mediana nell'insieme intero, e $\ell_d$ elementi stanno già a sinistra di $C$. **Non** si prende la metà di $C$: se $d$ è il ventesimo elemento più piccolo, dentro $C$ si conta 20, 21, 22, ... fino a $n/2$. A voce il docente dice anche "più la metà di $C$", ma nella discussione si corregge.

> [!info] Perché $\le$ e non $=$ nel passo con Chebyshev
> $\Pr\big[Y_1<\mathbb{E}[Y_1]-\sqrt n\big]\le\Pr\big[|Y_1-\mathbb{E}[Y_1]|>\sqrt n\big]$ perché il valore assoluto comprende anche lo scostamento dall'altro lato, che qui non interessa. Attenzione al verso: $d$ finisce **a destra** della mediana quando i campioni **più piccoli** della mediana sono troppo **pochi** (a voce il docente dice prima "tanti", poi corregge in "meno di").

> [!info] Perché anche per $E_3$ lo scostamento è $\sqrt n$
> Uno studente osserva che la soglia su $|C|$ è dell'ordine di $n^{3/4}$ e si aspetta uno scostamento di $n^{3/4}$. Ma la variabile $X$ conta **campioni**, non elementi di $S$: ha media $\frac12n^{3/4}-2\sqrt n$ e la soglia è $\frac12n^{3/4}-\sqrt n$, quindi la differenza è $\sqrt n$, e Chebyshev dà ancora $\frac14n^{-1/4}$. Lo spostamento di $2n^{3/4}$ elementi in $S$ vale solo $2\sqrt n$ posizioni nel campione, perché ogni campione ne rappresenta $n^{1/4}$ (quest'ultima frase è una nostra aggiunta).

Lo union bound è innocuo perché i casi cattivi sono in numero **costante**: la somma di un numero costante di probabilità $O(n^{-\epsilon})$ è ancora $O(n^{-\epsilon})$. Se i casi fossero un numero polinomiale bisognerebbe controllare l'esponente.
### Il resto delle slide (pp. 28-41)
Dopo la mediana le slide riprendono la [distribuzione geometrica](#Distribuzione%20geometrica) (pp. 28-35) e il [coupon collector](#Il%20coupon%20collector) (pp. 31-38), poi la [media di più campioni e la legge debole dei grandi numeri](#Media%20di%20pi%C3%B9%20campioni%20e%20legge%20dei%20grandi%20numeri) (pp. 39-41). Il contenuto è già negli appunti della lezione 4, a cui si rimanda. Dal diario delle lezioni, il 20/10 il docente ha fatto la **varianza della distribuzione geometrica** e la sua applicazione a *balls into bins*, per stimare in concentrazione il tempo di completamento (pp. 33-37), e il 22/10 è tornato sulla varianza della geometrica; la legge dei grandi numeri nel diario non compare. Le annotazioni a mano, forse dell'anno precedente, indicano cosa è stato svolto:
- "Fare" sulla definizione della geometrica (p. 28) e "Yes" sull'assenza di memoria (p. 29); "fatto" sul valore atteso (p. 30), con "memoryless process" accanto a $\mathbb{E}[Z]=\mathbb{E}[X]$;
- sul coupon collector (pp. 31-32): per ogni pallina e ogni scatola la probabilità di finirci è $\frac1n$, indipendentemente dalle altre palline; la fase $i$ è il "time target", con $X_1=1$ e $p_i$ = probabilità di scegliere una scatola vuota;
- "Skip" sulla varianza della geometrica (p. 33): vale per l'anno a cui risale l'annotazione, perché quest'anno il diario la elenca tra gli argomenti svolti;
- sul bound con Chebyshev (p. 37) il docente annota che le $X_i$ sono **mutuamente indipendenti**, e per questo la varianza della somma è la somma delle varianze;
- sul bound diretto (p. 38): l'evento è "c'è almeno una scatola vuota", e con $2n\ln n$ palline la probabilità è al più $\left(e^{-2\ln n}\right)\cdot n\le\frac1n$ per lo union bound;
- "fare" sulla media di più campioni (p. 39); sulla legge debole (p. 41) il docente aggiunge $\mathbb{E}[\bar X_n]=\mathbb{E}[X_i]$ e $\Pr[|\bar X_n-\mathbb{E}[\bar X_n]|>\varepsilon]\le\frac{\mathrm{Var}[X_i]}{n\varepsilon^2}$, ottenuta dal teorema sulla media e da Chebyshev.
### Prossimi passi
La [lezione 6](#Bound%20di%20Chernoff%20e%20bilanciamento%20del%20carico) riprende a voce l'idea dell'analisi ($n^{3/4}$ contro la deviazione standard) e introduce i **bound di Chernoff**, che per somme di variabili indipendenti danno code esponenziali dove Chebyshev dà code polinomiali, applicandoli poi al bilanciamento del carico.
## Bound di Chernoff e bilanciamento del carico
Lezione 6 (22/10/2026), prima parte: l'ultima lezione dedicata alla probabilità. Si completano gli strumenti di **concentrazione** con i **bound di Chernoff**, che danno code esponenziali dove [Chebyshev](#Disuguaglianza%20di%20Chebyshev) dà code polinomiali, e li si applica al **bilanciamento del carico** con assegnazione casuale. La lezione 5, senza registrazione, è ricostruita dalle slide in [Mediana randomizzata con il campionamento](#Mediana%20randomizzata%20con%20il%20campionamento). Nella seconda parte comincia il data mining vero e proprio ([03 - Ricerca di oggetti simili > Trovare oggetti simili](03%20-%20Ricerca%20di%20oggetti%20simili.md#Trovare%20oggetti%20simili)); da qui in poi la probabilità resta solo come strumento, da usare quando serve. Slide: MITZ_UPFAL_Chapter-3, pp. 13-24 (mediana randomizzata) e MITZ_UPFAL_Chapter-4, pp. 1-17 (Chernoff e lancio di monete); il bilanciamento del carico non è nelle slide (segue Kleinberg-Tardos) e le pp. 18-49 del Chapter-4 non sono state viste a lezione.
### Ripresa: la mediana con il campionamento
All'inizio si riprende l'algoritmo randomizzato per la **mediana** visto nella lezione precedente, che sceglie un campione $R$ di $n^{3/4}$ elementi dell'insieme $S$ da ordinare. L'idea dell'analisi:
- in $n$ esperimenti indipendenti la **deviazione standard** è dell'ordine di $\sqrt n$: è di quanto ci si può discostare dal valore medio con probabilità significativa;
- il campione ha $n^{3/4}$ elementi, **polinomialmente** più grande di $\sqrt n$ (il rapporto è $n^{1/4}$). Nel gergo del corso, una cosa è "leggermente più grande" se il rapporto è una costante, "abbastanza più grande" se è un logaritmo, "molto più grande" se è un polinomio;
- se il campione fosse distribuito perfettamente, la sua mediana coinciderebbe con quella di $S$. Non lo è, ma può sbagliare di un fattore dell'ordine di $\sqrt n$: prendendo gli estremi $d$ e $u$ a circa metà campione $\pm\sqrt n$, la vera mediana cade tra i due con alta probabilità. Il contrario richiederebbe uno scostamento polinomialmente più grande della deviazione standard, che è altamente improbabile.
L'algoritmo, gli eventi cattivi e l'analisi con Chebyshev sono nella [sezione della lezione 5](#Mediana%20randomizzata%20con%20il%20campionamento), ricostruita dalle slide.
### Contention resolution
Slide Cont-Resolution-Slides-Andy, pp. 4-7 (Kleinberg e Tardos, *Algorithm Design*, par. 13.1, con le annotazioni a mano del docente).

> [!warning] Ricostruita dalle slide
> Il diario delle lezioni elenca la *contention resolution* tra gli argomenti del 22/10, ma nella registrazione che abbiamo non compare: questa parte viene dalle slide.

**Il problema.** $n$ processi $P_1,\dots,P_n$ vogliono accedere a una risorsa condivisa (un database); se due o più ci provano nello stesso istante, **nessuno** ci riesce. I processi **non possono comunicare**: serve un modo per rompere la simmetria. L'applicazione annotata dal docente è una rete wireless con **una sola frequenza radio**, su cui può trasmettere un solo nodo alla volta, e con nodi **anonimi**.

> [!quote] Protocollo randomizzato
> A ogni istante $t$ ciascun processo chiede l'accesso con probabilità $p=\frac1n$, indipendentemente dagli altri. Si ripete per $T=\Theta(n\log n)$ passi.

> [!quote] Claim 1 (slide p. 5)
> Sia $S[i,t]$ l'evento "il processo $i$ accede con successo al tempo $t$". Per $n\geq2$:
>
> $$\frac1{e\,n}\leq\Pr\big[S[i,t]\big]\leq\frac1{2n}$$

**Dimostrazione.** Il processo $i$ deve chiedere l'accesso e gli altri $n-1$ no: per l'indipendenza $\Pr[S[i,t]]=p(1-p)^{n-1}$, che è massima per $p=\frac1n$ e vale $\frac1n\left(1-\frac1n\right)^{n-1}$. Al crescere di $n$ da 2, $\left(1-\frac1n\right)^{n-1}$ scende in modo monotono da $\frac12$ a $\frac1e$. $\blacksquare$

> [!quote] Claim 2 (slide p. 6)
> La probabilità che il processo $i$ fallisca in tutti i primi $\lceil en\rceil$ passi è al più $\frac1e$; dopo $\lceil en\rceil\lceil c\ln n\rceil$ passi è al più $n^{-c}$.

**Dimostrazione.** Sia $F[i,t]$ l'evento "$i$ fallisce in tutti i passi da 1 a $t$". I tentativi in passi diversi sono indipendenti, quindi $\Pr[F[i,t]]\leq\left(1-\frac1{en}\right)^t$. Con $t=\lceil en\rceil$ si ottiene al più $\frac1e$; ripetendo $\lceil c\ln n\rceil$ volte, $\left(\frac1e\right)^{c\ln n}=n^{-c}$. $\blacksquare$

> [!quote] Claim 3 (slide p. 7)
> Con probabilità almeno $1-\frac1n$, dopo $2\lceil en\rceil\lceil\ln n\rceil$ passi **tutti** i processi hanno avuto accesso almeno una volta.

**Dimostrazione.** L'evento cattivo è $F[t]=\bigcup_iF[i,t]$: almeno un processo ha sempre fallito. Per lo union bound, con $t=2\lceil en\rceil\lceil\ln n\rceil$ e il Claim 2 con $c=2$:

$$\Pr\big[F[t]\big]\leq\sum_{i=1}^n\Pr\big[F[i,t]\big]\leq n\cdot n^{-2}=\frac1n\qquad\blacksquare$$

> [!warning] Dove c'è indipendenza e dove no
> Il docente annota che, fissato $t$, gli eventi $F[1,t],\dots,F[n,t]$ **non sono indipendenti**: se un processo ha successo in un passo, tutti gli altri in quel passo falliscono. Per questo si usa lo union bound, che non richiede indipendenza, e non il prodotto. Sono invece indipendenti i tentativi dello **stesso** processo in passi diversi (Claim 2). Nella slide p. 7 il tempo è scritto con una costante $c$ in più, $2\lceil en\rceil\lceil c\ln n\rceil$: il risultato $\frac1n$ è quello per $c=1$.

> [!question] Domanda tipica d'esame
> Descrivi il protocollo randomizzato per la contention resolution e dimostra che dopo $O(n\log n)$ passi tutti i processi hanno avuto accesso con probabilità almeno $1-\frac1n$. Dove serve l'indipendenza e dove lo union bound?
### I bound di Chernoff
La parte probabilistica di questa lezione segue il libro di Kleinberg e Tardos, *Algorithm Design* (capitolo sugli algoritmi randomizzati). Il docente consiglia di studiare sul libro e non sulle slide, e per le varie forme del bound il capitolo 4 di Mitzenmacher e Upfal.

Finora:
- la **disuguaglianza di Markov** vale per qualunque variabile aleatoria non negativa, ma è molto grossolana;
- la **disuguaglianza di Chebyshev** misura lo scostamento dal valore medio in funzione della **varianza** (analisi del secondo momento). Per $n$ bit casuali indipendenti con $\Pr[1]=\frac12$ e $X$ la loro somma: $\mathbb{E}[X]=\frac n2$, $\mathrm{Var}[X]=\frac n4$, e

$$\Pr\left[X\geq\tfrac34n\right]\leq\frac4n$$

che tende a 0 come l'inverso di un **polinomio** (legge dei grandi numeri).

Le **code** sono le aree sotto la "campana" della distribuzione oltre una certa soglia: più sono piccole, più la variabile è concentrata attorno al valore medio. I bound di Chernoff mostrano che, nelle stesse condizioni (somma di variabili binarie indipendenti), la distribuzione è molto più concentrata di quanto dica Chebyshev: a $\frac34n$ la coda decresce **esponenzialmente** in $n$.

> [!quote] Teorema (bound di Chernoff, coda superiore)
> Siano $X_1,\dots,X_n$ variabili binarie (Bernoulli) indipendenti, $X=\sum_iX_i$ e $\mu=\mathbb{E}[X]$ (nella versione di Kleinberg-Tardos basta $\mu\geq\mathbb{E}[X]$). Allora per ogni $\delta>0$
>
> $$\Pr[X\geq(1+\delta)\mu]<\left[\frac{e^\delta}{(1+\delta)^{1+\delta}}\right]^\mu$$

Come leggerlo: per $\delta$ costante la base $\frac{e^\delta}{(1+\delta)^{1+\delta}}$ è una **costante minore di 1**, e l'esponente è il valore medio $\mu$. Se $\mu$ cresce linearmente con $n$, la probabilità decresce **esponenzialmente** in $n$. (Dalle slide, Chapter-4 p. 2) Per una binomiale con $\mu=np$ e $q=1-p$ Chebyshev dà $\Pr[|X-\mu|>\delta\mu]\le\frac{npq}{\delta^2n^2p^2}=\frac q{\delta^2\mu}$, mentre Chernoff dà $2e^{-\mu\delta^2/3}$.

> [!example] Troppe teste, con Chernoff
> Con le $n$ monete, $\mu=\frac n2$. Per avere almeno $\frac34n$ teste serve $(1+\delta)\mu=\frac34n$, cioè $\delta=\frac12$ (lo scostamento $\frac n4$ è metà del valore medio):
>
> $$\Pr\left[X\geq\tfrac34n\right]<\left[\frac{e^{1/2}}{(3/2)^{3/2}}\right]^{n/2}\approx0{,}8975^{\,n/2}$$
>
> Chebyshev dava $\frac4n$, che va a zero come l'inverso di un polinomio; qui la probabilità va a zero esponenzialmente. Già con $n=100$ Chernoff dà circa $4{,}5\cdot10^{-3}$ contro $0{,}04$, e con $n=1000$ circa $3\cdot10^{-24}$ contro $0{,}004$. Con la forma 2 si ha $e^{-\mu\delta^2/3}=e^{-n/24}$ (le slide, p. 17, scrivono $2e^{-n/24}$ per le due code).

> [!warning] Valore di $\delta$ nell'esempio a lezione
> A lezione l'esempio è stato calcolato con $\delta=\frac14$, ottenendo base $\approx0{,}9715$. Ma $\delta=\frac14$ corrisponde a $(1+\delta)\mu=\frac58n$, non a $\frac34n$: per $\frac34n$ serve $\delta=\frac12$, come nelle slide. Il bound resta esponenziale; cambiano la base e i confronti numerici, con Chernoff migliore di Chebyshev già a $n=100$.

Le dimostrazioni non sono richieste: bisogna conoscere gli **enunciati**, saperli **interpretare** e saperli **applicare**.
#### Le altre forme
Con $X_1,\dots,X_n$ binarie indipendenti con $\Pr[X_i=1]=p_i$, $X=\sum_iX_i$ e $\mu=\mathbb{E}[X]$ (forme di Mitzenmacher e Upfal):
1. per ogni $\delta>0$: $\Pr[X\geq(1+\delta)\mu]\leq\left[\dfrac{e^\delta}{(1+\delta)^{1+\delta}}\right]^\mu$;
2. per $0<\delta<1$: $\Pr[X\geq(1+\delta)\mu]\leq e^{-\mu\delta^2/3}$;
3. per $R\geq6\mu$: $\Pr[X\geq R]\leq2^{-R}$.

La forma 2 vale per scostamenti non più grandi di $\mu$ ($\delta$ come $\frac34$, $\frac18$, $\frac1{\sqrt n}$). La forma 3 serve per scostamenti molto grandi, multipli del valore medio. Con $p=\frac12$ non ha senso (con $n$ lanci non si possono avere $3n$ teste), ma se $p$ è piccolo sì: con $p=\frac1{150}$ il valore atteso è $\frac n{150}$, e chiedersi la probabilità di avere 6 o 7 volte quel numero di uni è sensato. In quel caso vale anche la forma 1, ma la 3 è più forte.

Per la **coda inferiore**, per $0<\delta<1$:

$$\Pr[X\leq(1-\delta)\mu]\leq\left[\frac{e^{-\delta}}{(1-\delta)^{1-\delta}}\right]^\mu\qquad\Pr[X\leq(1-\delta)\mu]\leq e^{-\mu\delta^2/2}$$

Anche qui, per $\delta$ costante, la concentrazione è esponenziale.
#### Idea della dimostrazione (dalle slide, non richiesta)
(MITZ_UPFAL_Chapter-4, pp. 3-15.) Per $t>0$, Markov applicato a $e^{tX}$ dà $\Pr[X\ge a]=\Pr[e^{tX}\ge e^{ta}]\le\mathbb{E}[e^{tX}]/e^{ta}$. La **funzione generatrice dei momenti** $M_X(t)=\mathbb{E}[e^{tX}]$ di una somma di variabili indipendenti è il prodotto delle funzioni generatrici; per una Bernoulliana $M_{X_i}(t)=1+p_i(e^t-1)\le e^{p_i(e^t-1)}$, quindi $M_X(t)\le e^{(e^t-1)\mu}$. Scegliendo $t=\ln(1+\delta)$ si ottiene la forma 1; le forme 2 e 3 ne seguono con maggiorazioni elementari, e per la coda inferiore si usa $t=\ln(1-\delta)<0$. Proprietà della funzione generatrice dei momenti (pp. 5-6): $\mathbb{E}[X^n]=M_X^{(n)}(0)$ (da cui il nome); due variabili con la stessa $M$ in un intorno di 0 hanno la stessa distribuzione; per variabili **indipendenti** $M_{X+Y}(t)=M_X(t)M_Y(t)$. Per la coda inferiore (p. 3) si usa $t<0$: $\Pr[X\le a]\le\min_{t<0}\mathbb{E}[e^{tX}]/e^{ta}$.
#### Scostamenti vicini al valore medio
Chernoff permette di analizzare anche scostamenti **non costanti** rispetto al valore medio. Con le $n$ monete la deviazione standard è $\sqrt{n/4}$. Spostandosi di un fattore appena più grande, circa $\sqrt{n\log n}$, applicando la forma 2 con $\mu=\frac n2$ e $\delta=\sqrt{6\ln n/n}$ alle due code:

$$\Pr\left[\left|X-\tfrac n2\right|\geq\tfrac12\sqrt{6\,n\ln n}\right]\leq\frac2n$$

Due cose importanti:
- lo scostamento $\sqrt{n\log n}$ è **sublineare**: il rapporto con il valore medio $\frac n2$ tende a 0, eppure fuori da quella fascia c'è solo una probabilità $O(1/n)$;
- Chebyshev dava lo stesso tipo di bound, $O(1/n)$, ma solo per le code oltre $\frac34n$ e sotto $\frac14n$.

> [!warning] Costante nelle slide
> Le slide (Chapter-4, p. 16) scrivono lo stesso calcolo con $\delta=\sqrt{4\ln n/n}$ (scostamento $\sqrt{n\ln n}$) e concludono $\le2/n$. Ma con la forma 2 si ha $e^{-\mu\delta^2/3}=e^{-\frac13\cdot\frac n2\cdot\frac{4\ln n}n}=n^{-2/3}$, non $n^{-1}$. Per ottenere $2/n$ serve $\delta=\sqrt{6\ln n/n}$, come negli appunti: cambia solo la costante sotto radice.

Il quadro completo: dentro $\frac n2\pm\sqrt{n\log n}$ c'è quasi tutta la probabilità, le code da lì in poi pesano come l'inverso di un polinomio, e le code oltre $\frac34n$ e sotto $\frac n4$ pesano come un esponenziale decrescente.

Per i big data il messaggio è che, sotto condizioni di indipendenza, il **valore medio è molto attendibile**: rappresenta bene la distribuzione.
#### Altre applicazioni nelle slide (non viste a lezione)
Le slide del Mitzenmacher-Upfal (Chapter-4, pp. 18-49) proseguono con la stima di un parametro tramite intervalli di confidenza (pp. 18-22), con il **set balancing** (data $A\in\{0,1\}^{n\times n}$ si cerca $b\in\{-1,1\}^n$ che minimizzi $\|Ab\|_\infty$: con $b$ casuale vale $\|Ab\|_\infty\le\sqrt{4n\ln n}$ con probabilità almeno $1-\frac2n$, grazie a un Chernoff per somme di $\pm1$, $\Pr[X\ge a]\le e^{-a^2/2n}$, pp. 23-33) e con il **packet routing** sull'ipercubo, in cui l'instradamento in due fasi (prima verso una destinazione casuale) porta ogni permutazione a destinazione in $O(\log N)$ passi con alta probabilità (pp. 34-49).

> [!question] Domanda tipica d'esame
> Enuncia il bound di Chernoff (forma 1 e forma 2) e confrontalo con Chebyshev sulla probabilità di avere almeno $\frac34n$ teste su $n$ lanci: come decresce la probabilità nei due casi? Che cosa dice Chernoff sullo scostamento $\sqrt{n\log n}$ dalla media?
### Bilanciamento del carico
Ci sono $m$ job (ad esempio pacchetti da instradare) e $n$ server in parallelo. Un assegnamento deterministico come il **round robin** (i job assegnati ai server a turno, in ordine ciclico) richiederebbe di coordinarsi a ogni arrivo, e con input online, traffico e server che cadono spesso non funziona. Si usa allora una tecnica **casuale**: ogni job viene mandato a un server scelto uniformemente, indipendentemente dagli altri. È il modello delle **palline nelle scatole** (*balls into bins*).

Ogni server è una macchina sequenziale: il tempo per smaltire i job è lineare nel numero di job ricevuti. Il caso pessimo è che tutti i job finiscano sullo stesso server (tempo $m$); il caso ideale è una distribuzione uniforme, con carico massimo $\frac mn$ e uno speedup di un fattore $n$.

Sia $Y_{ij}=1$ se il job $j$ va al server $i$ ($j=1,\dots,m$, $i=1,\dots,n$). Le $Y_{ij}$ determinano tutto lo spazio di probabilità, e lanci di job diversi sono indipendenti. Il **carico** del server $i$ è

$$X_i=\sum_{j=1}^mY_{ij}\qquad\mathbb{E}[X_i]=\sum_{j=1}^m\frac1n=\frac mn$$

per la linearità del valore atteso. In media il carico è quello ottimale; ma il valore atteso non basta, serve sapere quanto ci si discosta.
#### $m=n$: il carico massimo è $\Theta(\log n/\log\log n)$
Con $m=n$ il carico medio è $\mu=1$. Per la forma 1, con $c=1+\delta$:

$$\Pr[X_i>c]<\frac{e^{c-1}}{c^c}<\left(\frac ec\right)^c$$

Sia $\gamma(n)$ tale che $\gamma(n)^{\gamma(n)}=n$: si ha $\gamma(n)=\Theta\left(\frac{\log n}{\log\log n}\right)$. Scegliendo $c=e\,\gamma(n)$:

$$\Pr[X_i>e\,\gamma(n)]<\left(\frac1{\gamma(n)}\right)^{e\gamma(n)}<\left(\frac1{\gamma(n)}\right)^{2\gamma(n)}=\frac1{n^2}$$

Con lo **union bound** sugli $n$ server, la probabilità che **qualche** server abbia carico maggiore di $e\,\gamma(n)$ è minore di $\frac1n$.

> [!info] Cosa significa in pratica
> Con $n$ job su $n$ server il carico medio è 1, ma il carico **massimo** è con alta probabilità dell'ordine di $\frac{\log n}{\log\log n}$, che **cresce** con $n$, anche se lentamente (circa 3,6 per $n=10^3$, 6,8 per $n=10^9$, con logaritmi naturali *(extra, non da slide)*). Qualche server sarà sicuramente più carico della media, e nessuno lo sarà oltre quel valore. Per dimensionare memoria e potenza dei server non basta il valore atteso: bisogna tenere conto di questa congestione.
#### $m=\Theta(n\log n)$: il carico si uniforma
Con $m=16\,n\ln n$ job il carico medio è $\mu=16\ln n$, e il valore medio compare all'**esponente** del bound. Con $\delta=1$ (forma 1):

$$\Pr[X_i>2\mu]<\left(\frac e4\right)^{16\ln n}<\frac1{n^2}$$

e con $\delta=\frac12$ (coda inferiore):

$$\Pr\left[X_i<\tfrac12\mu\right]<e^{-\frac12\left(\frac12\right)^2\mu}=e^{-2\ln n}=\frac1{n^2}$$

Con lo union bound, con alta probabilità **tutti** i server hanno carico tra metà e il doppio della media: con molti più job che server, la distribuzione diventa "piatta".

> [!example] L'esempio della lezione
> A lezione il calcolo è stato rifatto con $\mu=\ln n$ e $\delta=\frac12$: la probabilità che un server abbia carico inferiore a $\frac12\ln n$ è al più $e^{-\delta^2\mu/2}=n^{-1/8}$, che tende a zero come l'inverso di un polinomio. Con la costante 16 delle slide si arriva a $\frac1{n^2}$, che permette lo union bound su tutti i server.

> [!question] Domanda tipica d'esame
> Applica Chernoff al bilanciamento del carico: con $n$ job assegnati a caso a $n$ server, qual è il carico massimo con alta probabilità? E con $\Theta(n\log n)$ job? Perché serve l'union bound?
