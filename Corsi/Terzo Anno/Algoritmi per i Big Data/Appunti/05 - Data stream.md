---
tags:
  - algoritmi-big-data
  - data-stream
  - sketch
  - algoritmi-randomizzati
slide:
  - "ch04-streams1_Andy_14-11-23.pdf"
  - "ch04-streams1_Andy_11_26.pdf"
  - "slides_PER_RND_SAMPLING_11_2026.pdf"
  - "count-triangles-slides-andy-11-11-26.pdf"
  - "ch04-streams2_Andy_8_12_25.pdf"
  - "ch04_2_ABD_Andy_SLIDES.pdf"
  - "AMS_F2_estimator_slides_11_2026.pdf"
  - "Flaj_Martin_Algo_Analysis.pdf"
---
# Data stream
## Il modello stream, pattern matching e campionamento
Lezione 11 (10/11/2026), slide ch04-streams1_Andy_14-11-23 (adattamento di A. Clementi delle slide di Leskovec, Rajaraman e Ullman, mmds.org), pp. 3-21 e 34-38 (saltate le pp. 22-33 sul campione di proporzione fissa); i numeri di pagina sono quelli del PDF, che dalla p. 6 in poi differiscono di uno o due da quelli stampati in fondo alle slide. Riferimento principale: la **sezione 4 delle note di Prezza** (*Algorithms for Massive Data*), che il docente consiglia di riscaricare ogni tanto da arXiv perché vengono aggiornate. Chiuso il problema degli [oggetti simili](03%20-%20Ricerca%20di%20oggetti%20simili.md), comincia un argomento caratterizzato non da un problema specifico ma dal **modello di input**: i dati non sono fermi in memoria, arrivano di continuo. Si vedono il modello stream e le query tipiche, gli **sketch** dei dati, l'algoritmo di **Karp-Rabin** per il pattern matching (prima statico, poi sullo stream) e l'inizio del **reservoir sampling**.
### Il modello stream
Come detto all'inizio del corso ([01 - Introduzione al corso e al data mining > Data stream](01%20-%20Introduzione%20al%20corso%20e%20al%20data%20mining.md#Data%20stream)), una parte importante del corso è la **modellazione**. In molte applicazioni non è realistico assumere che l'input sia tutto in memoria e resti fermo mentre l'algoritmo lavora (una "foto" al tempo $t$): la borsa e i titoli, le decisioni dentro un dispositivo mobile, un robot o un drone, un server che fa data mining sui pacchetti che arrivano da tutto il mondo. L'input cambia più rapidamente di quanto si possa ricaricarlo e rieseguire l'algoritmo.

Le slide (p. 3) precisano che il flusso è controllato dall'esterno (le interrogazioni a un motore di ricerca, gli aggiornamenti di stato su Twitter o Facebook), che l'intero insieme di dati non è noto in anticipo e che lo stream va pensato come **infinito** e **non stazionario**: la distribuzione dei dati cambia nel tempo.

Il modello **stream** (*data streaming*) descrive queste situazioni:
- l'input è una sequenza **discreta** di dati $x_1,x_2,\dots$: al tempo $t$ arriva un nuovo dato (un bit, un intero, un simbolo, o un vettore quando il dato è composito);
- lo stream **non** si può memorizzare per intero: si tiene solo uno **sketch** (una firma, come nel [min-hashing](03%20-%20Ricerca%20di%20oggetti%20simili.md#Shingling%20e%20min-hashing)), e su quello si risponde alle query dell'utente;
- gli elementi (le **tuple**) entrano a ritmo elevato da una o più **porte d'ingresso**, ciascuna delle quali è uno stream (slide p. 4).

La domanda delle slide (p. 4) è: come si fanno calcoli critici sullo stream con una quantità limitata di memoria (secondaria)?

Quando gli elementi sono tuple (un'email, un pacchetto) le query riguardano di solito **una componente** (il mittente, l'indirizzo IP: quanti messaggi ha mandato quell'indirizzo, oppure un forte cambiamento nei pacchetti da un certo server, che può essere un'anomalia), quindi si può assumere che lo stream sia di **scalari**.

La memoria è a due livelli (slide p. 5): una memoria di lavoro **piccola e veloce** (la *limited working storage* delle slide, in pratica la cache), dove stanno gli sketch, e una memoria d'archivio (*archival storage*) grande ma ad accesso **lentissimo**, dove si può tenere una parte importante dello stream. Gli accessi all'archivio vanno minimizzati: si lavora sugli sketch e solo ogni tanto si recuperano dati dall'archivio. Nello schema un **processore** riceve gli stream in ingresso e produce l'output rispondendo a due tipi di query: le interrogazioni **ad hoc** poste dall'utente e quelle di base (*basic queries*) sempre attive sullo stream.

> [!example] Query tipiche
> - In uno stream **binario**, contare gli 1 visti finora è banale: un contatore, che cresce al più in modo logaritmico. Più difficile: contare gli 1 nella **finestra** degli ultimi $N$ elementi.
> - Elementi in $\{0,\dots,k\}$, i codici dei prodotti venduti in un supermercato: per **ogni** prodotto, quanti ne sono stati venduti nelle ultime 24 ore (la frequenza), oppure quali sono i 5 prodotti più frequenti.
>
> Tenendo tutto lo stream sono esercizi di programmazione di base; con memoria **sublineare** nella dimensione dello stream il problema cambia completamente.

> [!info] Le query nelle slide (pp. 6-9)
> Nella mappa dei temi del corso (p. 2) si passa dai dati ad alta dimensionalità (LSH) ai dati "**infiniti**", e in particolare alle *queries on streams*. Tipi di query: costruire un **campione casuale** dello stream; query su **finestre scorrevoli** (*sliding windows*), come il **pattern matching** o il numero di elementi di tipo $x$ negli ultimi $k$; **filtrare** lo stream (elementi con una proprietà $x$); contare gli elementi **distinti** negli ultimi $k$; stimare i **momenti** (media e deviazione standard degli ultimi $k$); trovare gli elementi **frequenti**. Applicazioni: le query più frequenti oggi rispetto a ieri (Google), le pagine con un numero insolito di visite nell'ultima ora (Yahoo), i *trending topic* sui social, le reti di sensori, i tabulati telefonici, i pacchetti IP monitorati da uno switch.
### Data sketch
Un **data sketch** generalizza la firma del min-hashing. È una funzione, in generale **randomizzata**,

$$f:\Sigma^*\to\{0,1\}^k$$

che a una stringa qualunque su un alfabeto $\Sigma$ associa una parola di codice, con tre proprietà (slide p. 11):
1. **Dimensione**: $k\ll|x|$, lo sketch deve essere una versione compressa e approssimata del dato (nel min-hashing si passava dalla grande matrice a un indice logaritmico).
2. **Facile da aggiornare e da combinare**: se a $x$ si toglie il dato più vecchio e si aggiunge il più nuovo, ottenendo $x'$, non si deve ricalcolare tutto da zero, ma ottenere $f(x')$ dal solo sketch vecchio e dal nuovo simbolo: $f(xa)=F\big(f(x),f(a)\big)$. Così non si va nella memoria grande a recuperare lo stream: se $x$ è 50 MB e $f(x)$ 6 MB, basta rileggere i 6 MB.
3. **Preservare (con alta probabilità) la proprietà che interessa** di $x$. Quale proprietà dipende dal problema: per il min-hashing era la **similarità** di Jaccard, per il pattern matching è l'**identità**.

> [!warning] Identità, non similarità
> Nel min-hashing due documenti dovevano risultare vicini se erano "dentro una sfera" di raggio dato attorno all'altro. Qui la richiesta è molto più forte: gli sketch devono coincidere se e solo se le due stringhe coincidono. Se $y$ differisce da $x$ in un solo carattere, uno sketch buono deve dire con alta probabilità che sono **diverse**, mentre per la distanza di Hamming sarebbero vicinissime.

> [!question] Domanda tipica d'esame
> Cos'è un data sketch e quali proprietà deve avere? Perché per il pattern matching serve preservare l'identità e non la similarità?
### Il pattern matching
Il **pattern matching** su uno stream: data una stringa fissata (una parola chiave, una proteina, un indirizzo IP), contare quante volte compare nello stream, aggiornando il conteggio man mano che arrivano i caratteri. Si parte dalla versione **statica** del problema: date $x,y\in\Sigma^n$ con

$$\Sigma=[s]=\{0,1,\dots,s-1\}$$

(alfabeto finito e fissato), decidere se $x=y$. Le due stringhe sono vettori di $n$ componenti, ciascuna tra $0$ e $s-1$. L'algoritmo banale confronta carattere per carattere: tempo lineare, ma anche **spazio** lineare, perché servono entrambi i vettori. Si vuole invece uno sketch che, una volta costruito (anche in tempo $n$), occupi molto meno di $n$.

> [!warning] L'idea sbagliata (slide p. 12)
> Si potrebbe vedere $x$ come un numero di $n$ cifre (con $s=2$, la sua codifica binaria) e usare una [funzione hash universale](04%20-%20Funzioni%20hash%20universali.md#Seconda%20costruzione%20una%20retta%20casuale) $f(x)=\big((ax+b)\bmod M\big)\bmod d$, con $M$ primo, $a,b$ scelti a caso e $d$ la dimensione della tabella hash. Ma per rilevare l'identità bisogna mandare con alta probabilità numeri distinti in slot distinti, e serve $M>x$ come **valore**, non come lunghezza: l'aritmetica modulare lavora su numeri di $n$ cifre e lo sketch occupa spazio $\Theta(n)$. Non si è compresso nulla.
### L'impronta di Karp-Rabin
L'idea di **Rabin** (con Richard Karp, tra i padri dell'informatica teorica) è usare non le codifiche numeriche ma i **polinomi** su un campo finito.

> [!quote] Definizione (impronta di Rabin, slide p. 13)
> Si fissa un **primo** $q>s$ (più grande dell'**alfabeto**, non della stringa) e si sceglie $z$ uniformemente a caso in $\mathbb{Z}_q=[q]$. Per $x=\langle x[0],\dots,x[n-1]\rangle\in[s]^n$:
>
> $$K_{q,z}(x)=\left(\sum_{i=0}^{n-1}x[n-1-i]\,z^i\right)\bmod q=\big(x[0]\,z^{n-1}+x[1]\,z^{n-2}+\dots+x[n-1]\big)\bmod q$$
>
> Nelle slide (pp. 13 e 15) la sommatoria è scritta con $x[n-1]$ al posto di $x[n-1-i]$ e l'ultima componente con indice $s-1$ invece di $n-1$: sono refusi, qui si usa la forma corretta. Le slide la chiamano *Rabin hash function*.

*(extra, non da slide)* Basterebbe anche $q=s$ quando $s$ è primo, perché le differenze tra simboli stanno in $1,\dots,s-1$ e restano non nulle modulo $q$.

Le componenti del vettore sono i **coefficienti** di un polinomio di grado al più $n-1$ in $\mathbb{Z}_q$, leggendo da sinistra a destra: $x[0]$ è il coefficiente più significativo, di $z^{n-1}$, e $x[n-1]$ il termine noto. Fissate le coordinate, il polinomio in forma canonica è unico. Con $q$ primo $\mathbb{Z}_q$ è un **campo** ([04 - Funzioni hash universali > Rappresentare l'universo](04%20-%20Funzioni%20hash%20universali.md#Rappresentare%20l%27universo)): somme, differenze e prodotti di polinomi sono polinomi, e un polinomio non nullo di grado $d$ ha al più $d$ **radici** (proprietà dei polinomi su un campo). È lo stesso fatto già usato nel test di [identità tra polinomi](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Identity%20testing%20tra%20polinomi), il primo algoritmo randomizzato del corso.

> [!example] Un esempio (nostro)
> Con $q=3$ e $x=\langle1,0,2,2,1\rangle$ ($n=5$) il polinomio è $z^4+2z^2+2z+1$ in $\mathbb{Z}_3$. Con $z=2$: $16+8+4+1=29\equiv2\pmod3$, e lo sketch è il solo numero $2$. A lezione l'esempio alla lavagna conteneva una cifra 3, non ammessa in $\mathbb{Z}_3$ (le cifre vanno da $0$ a $q-1$), come ha fatto notare uno studente.

Alla lavagna (slide p. 14) il docente disegna il polinomio $p(z)=x_0z^n+x_1z^{n-1}+\dots+x_n\bmod q$ come curva sull'asse $z\in[0,q-1]$: due stringhe diverse danno due curve diverse, che si incontrano in pochi punti (al più il grado). Lo sketch è l'ordinata della curva nel punto $z$ scelto a caso: le due stringhe collidono solo se $z$ cade in uno dei punti di incontro.

Rappresentare il **polinomio** costerebbe ancora $n$ coefficienti. Il punto è che $z$ non è un'indeterminata ma una **variabile aleatoria** uniforme in $\mathbb{Z}_q$: lo sketch è il **valore** del polinomio in un punto casuale, un numero di $\mathbb{Z}_q$.
- **Tempo di costruzione**: $O(n)$ operazioni nel campo (una sommatoria di $n$ termini e le potenze $z^i$), ciascuna $O(1)$.
- **Spazio**: un valore di $\mathbb{Z}_q$, cioè $\log q$ bit. Si passa da $n\log q$ a $\log q$.

Restano da verificare le altre due proprietà: l'aggiornamento facile e la preservazione dell'identità.
#### Aggiornamento e concatenazione
> [!quote] Lemma 3.2 (facile da aggiornare)
> Per ogni carattere $c\in[s]$:
>
> $$K_{q,z}(x\,c)=\big(K_{q,z}(x)\cdot z+c\big)\bmod q$$

**Dimostrazione.** Il polinomio di $x\,c$ è $x[0]z^n+x[1]z^{n-1}+\dots+x[n-1]z+c$: tutti i coefficienti di $x$ salgono di un grado, cioè il polinomio di $x$ è moltiplicato per $z$, e $c$ diventa il nuovo termine noto. $\blacksquare$

Il docente insiste a leggere gli enunciati "da informatici": cosa serve per calcolare il membro sinistro? Solo lo sketch vecchio (un numero già in memoria), $z$ e il nuovo carattere: un prodotto, una somma e un modulo, tempo e spazio $O(\log q)$, senza tornare al polinomio di $x$ né alla memoria secondaria. Ricalcolando da zero a ogni carattere, costruire lo sketch di una stringa lunga $n$ costerebbe $O(n^2)$; con il lemma si costruisce incrementalmente in $O(n)$:

```pseudo
\begin{algorithm}
\caption{Rabin-Sketch($q, x$)}
\begin{algorithmic}
\State scegli $z$ uniformemente in $\mathbb{Z}_q$ \Comment{l'unica scelta casuale, una volta per tutte}
\State $K \gets 0$ \Comment{sketch della stringa vuota}
\For{$j \gets 1$ \textbf{to} $n$}
	\State $K \gets (K \cdot z + x[j-1]) \bmod q$
\EndFor
\State \Return $K$
\end{algorithmic}
\end{algorithm}
```

Se arriva un nuovo carattere non si rifà il ciclo: si fa un passo in più.

**Concatenazione di due stringhe** (l'esercizio per casa della slide p. 13, risolto a lezione). Noti $K_{q,z}(x)$ e $K_{q,z}(y)$, con lo **stesso** $z$, nel polinomio di $x\,y$ i coefficienti di $x$ diventano i più significativi, spostati di $|y|$ posizioni, cioè moltiplicati per $z^{|y|}$:

$$K_{q,z}(x\,y)=\big(K_{q,z}(x)\cdot z^{|y|}+K_{q,z}(y)\big)\bmod q$$

L'unica quantità che manca è $z^{|y|}$. Calcolarla con $|y|$ moltiplicazioni costerebbe $O(|y|)$, cioè quanto ricalcolare lo sketch di $y$. Si usa l'**esponenziazione veloce** (vista ad Algoritmi):

$$z^k=\begin{cases}z^{k/2}\cdot z^{k/2}&k\text{ pari}\\ z\cdot z^{\lfloor k/2\rfloor}\cdot z^{\lfloor k/2\rfloor}&k\text{ dispari}\end{cases}$$

con una sola chiamata ricorsiva per livello (il valore di $z^{k/2}$ si calcola una volta e si usa due volte): $O(\log k)$ chiamate con 2 o 3 operazioni ciascuna, quindi $O(\log|y|)$ operazioni in $\mathbb{Z}_q$. Le slide (p. 15) danno lo spazio $O(\log q)$ per lo sketch e $O(\log q+\log|y|\log q)$ per la concatenazione, e osservano che $z^{|y|}$ si può **precalcolare**.
#### Lo sketch preserva l'identità
> [!quote] Lemma 3.4 (buono sketch per l'identità, slide p. 16)
> Per ogni $x\neq y$ in $[s]^n$:
>
> $$\Pr_z\big[K_{q,z}(x)\equiv K_{q,z}(y)\pmod q\big]\leq\frac nq$$

Se $x=y$ i polinomi coincidono coefficiente per coefficiente, e comunque si scelga $z$ gli sketch sono uguali: probabilità 1. Non ci sono falsi negativi. Se le lunghezze sono diverse ci si accorge subito che le stringhe sono diverse, quindi si assume $|x|=|y|=n$.

**Dimostrazione.** $K_{q,z}(x)\equiv K_{q,z}(y)$ se e solo se $K_{q,z}(x)-K_{q,z}(y)\equiv0$. Raggruppando i termini dello stesso grado,

$$K_{q,z}(x)-K_{q,z}(y)=\big(x[0]-y[0]\big)z^{n-1}+\dots+\big(x[n-1]-y[n-1]\big)\equiv K_{q,z}(x-y)\pmod q$$

dove $x-y$ è la differenza componente per componente in $\mathbb{Z}_q$: fare la differenza dei polinomi o il polinomio della differenza dà lo stesso risultato. Poiché $x\neq y$, almeno una componente di $x-y$ è non nulla, quindi $K_{q,z}(x-y)$ è un polinomio **non nullo** di grado al più $n-1$. L'evento "sketch uguali" accade solo se il punto casuale $z$ è una sua **radice**, e le radici sono al più $n$ (meglio, $n-1$). Con $z$ uniforme sui $q$ valori di $\mathbb{Z}_q$, casi favorevoli su casi possibili: probabilità al più $\frac nq$. $\blacksquare$

> [!info] Come scegliere $q$
> Uno studente obietta: con l'alfabeto di 26 lettere e $q=29$, per una stringa di 500 caratteri il lemma non dice nulla. Giusto: il lemma non dice che la probabilità è bassa, ma che è **parametrizzabile** in $q$. Il primo $q$ deve solo superare l'alfabeto, ma può essere molto più grande: si immerge l'alfabeto in un campo molto più grande, usando solo pochi dei coefficienti possibili, e tutte le proprietà restano valide. La probabilità di errore (falsi positivi) decresce **linearmente** in $q$, mentre spazio e tempo crescono solo come $\log q$. Con $q=\Theta(n^2)$ la probabilità di errore è $O(1/n)$, e i costi restano $O(\log n^2)=O(\log n)$ (logaritmo di $n^2$, non logaritmo al quadrato). Basta che $q$ sia **polinomiale** in $n$.

> [!quote] Corollario 3.4.1 (slide p. 17)
> Se $q$ è un primo con $n^{b+1}\leq q\leq2n^{b+1}$ per una costante $b>0$, allora per ogni $x\neq y$
>
> $$\Pr\big[K_{q,z}(x)\equiv K_{q,z}(y)\big]\leq\frac1{n^b}$$
>
> e lo sketch occupa $O(\log n)$ bit: si comprime da $n$ a $\log n$.

Nella slide il secondo estremo è stampato $n^{b+1}$ e il fattore $2$ è aggiunto a penna dal docente: $n^{b+1}\leq q\leq2n^{b+1}$ (per il postulato di Bertrand tra $N$ e $2N$ esiste sempre un primo). Sempre a penna la slide annota $\log q=\Theta(\log n)$, che giustifica lo spazio $O(\log n)$. Nella versione statica $n$ è noto, e si sceglie $q$ in funzione di $n$.

> [!question] Domanda tipica d'esame
> Definisci l'impronta $K_{q,z}$ e dimostra che si aggiorna in tempo costante quando si aggiunge un carattere. Come si calcola lo sketch della concatenazione di due stringhe? Dimostra che $\Pr[K_{q,z}(x)=K_{q,z}(y)]\leq n/q$ per $x\neq y$ e spiega come scegliere $q$.
### Karp-Rabin sullo stream
Il caso realistico: un **pattern** fissato $y\in[s]^n$ (una proteina, un indirizzo IP, un'immagine), abbastanza piccolo da tenerlo in cache con memoria $O(n)$, e lo **stream** $x=\langle x[1],x[2],\dots,x[m]\rangle$, con $m\gg n$ al tempo $m$. Si vuole contare le occorrenze di $y$ nello stream. (Rispetto alla parte statica, $x$ e $y$ si scambiano i ruoli: ora $y$ è il pattern e $x$ lo stream; slide p. 18.)

- Si calcola una volta $K_{q,z}(y)$.
- Per i primi $n-1$ caratteri dello stream non può esserci un'occorrenza: si costruisce solo lo sketch del prefisso con il lemma di aggiornamento.
- Al carattere $n$ si confrontano i due sketch.
- **Passo induttivo** (slide p. 19): elaborati $x[1],\dots,x[i]$ con $i\geq n$, si conoscono $K_{q,z}(\langle x[i-n+1],\dots,x[i]\rangle)$, lo sketch della finestra degli ultimi $n$ caratteri, e $K_{q,z}(y)$.
	1. Si confrontano; se coincidono si incrementa il contatore delle occorrenze.
	2. Arrivato $x[i+1]$, si fa **scorrere** la finestra: si toglie il carattere più vecchio, che era il coefficiente di grado massimo $z^{n-1}$, e si aggiunge il nuovo come termine noto:

	$$K_{q,z}(\langle x[i-n+2],\dots,x[i+1]\rangle)=\Big(\big(K_{q,z}(\langle x[i-n+1],\dots,x[i]\rangle)-x[i-n+1]\,z^{n-1}\big)\cdot z+x[i+1]\Big)\bmod q$$

	3. Si torna al passo 1.

Se invece si tenesse uno sketch di tutto lo stream senza togliere nulla, il suo valore resterebbe in $\mathbb{Z}_q$, ma non descriverebbe più la finestra da confrontare con il pattern.

> [!quote] Prestazioni (slide p. 20)
> Con stream di lunghezza $m$ e pattern di lunghezza $n$:
> - **spazio** $\Theta(n)$: per il passo 2 serve il carattere $x[i-n+1]$, uscito dalla finestra, e al passo dopo quello successivo, quindi bisogna tenere in memoria gli **ultimi $n$ caratteri** dello stream;
> - **tempo** $O(1)$ per aggiornamento: basta **precalcolare** $z^{n-1}\bmod q$ (e anche ricalcolandolo con l'esponenziazione costerebbe solo $O(\log n)$).

Lo spazio non dipende dalla lunghezza dello stream, ma è lineare nel pattern. Nella maggior parte delle applicazioni il pattern è piccolo e lo stream enorme, quindi è ragionevole.

> [!info] Porat e Porat (slide p. 21)
> Anche $n$ può essere molto grande. Un risultato del 2009 di **Porat e Porat** risolve il pattern matching nel modello stream con spazio $O(\log n)$: anche la finestra degli ultimi $n$ caratteri viene compressa in sketch. Algoritmo e analisi sono molto complicati, da laurea magistrale o dottorato; sono nella sezione 4.1.2 delle note di Prezza. Fuori programma.

> [!question] Domanda tipica d'esame
> Descrivi l'algoritmo di Karp-Rabin su uno stream e analizzane spazio e tempo: perché servono gli ultimi $n$ caratteri e perché l'aggiornamento costa $O(1)$?
### Campionare uno stream
Il problema centrale del data mining su stream: mantenere un **campione rappresentativo** di tutti i dati visti finora. Se la memoria contiene $s$ elementi (ad esempio 100 numeri), si vuole un campione di dimensione **fissa** $s$ tale che, dopo $n$ elementi, **ogni** elemento visto stia nel campione con la stessa probabilità

$$\Pr[\text{elemento nel campione}]=\frac sn$$

La probabilità cresce con la dimensione del campione e tende a zero al crescere dello stream, ma conta l'**uniformità**: nessun elemento è privilegiato. Quando si passa da $n$ a $n+1$ elementi, la probabilità di ciascuno deve diventare $\frac s{n+1}$. La soluzione banale, tenere tutti gli $n$ elementi e sceglierne $s$ a caso, è impraticabile (slide p. 35).

> [!info] Campione di proporzione fissa (slide pp. 22-33, saltate)
> Le slide trattano prima il campione di una **proporzione** fissa dello stream (ad esempio un elemento su 10, o il 30%), con l'esempio delle query di un motore di ricerca, il campionamento per utente con una funzione hash e la soluzione pratica con i bucket e una soglia (p. 33). Il docente l'ha saltato: al crescere dello stream cresce anche il campione, mentre la memoria disponibile è fissa.
#### Reservoir sampling
> [!quote] Algoritmo Reservoir Sampling $RS(s)$ (slide p. 36)
> - I primi $s$ elementi dello stream si mettono tutti nel campione $S$.
> - Visti $n-1$ elementi, al tempo $n>s$ arriva l'$n$-esimo:
> 	1. con probabilità $\frac sn$ lo si prende, altrimenti lo si scarta (e il campione resta com'è);
> 	2. se lo si è preso, sostituisce uno degli $s$ elementi del campione scelto uniformemente, cioè con probabilità $\frac1s$.

> [!quote] Teorema
> Per ogni $s\geq1$ e ogni tempo $n\geq s$, il campione $S$ contiene ciascuno degli $n$ elementi visti finora con probabilità esattamente $\frac sn$.

Come sempre l'algoritmo è semplice e l'analisi più impegnativa: la dimostrazione, per **induzione** su $n$, è rimandata alla lezione successiva. Le slide (pp. 37-38) la impostano così: la base è $n=s$ (ogni elemento è nel campione con probabilità $\frac ss=1$); per il passo, l'elemento $n+1$ entra con probabilità $\frac s{n+1}$, e un elemento vecchio già nel campione ci resta se il nuovo viene scartato oppure se viene preso ma sostituisce un altro elemento:

$$\left(1-\frac s{n+1}\right)+\frac s{n+1}\cdot\frac{s-1}s=\frac n{n+1}$$

quindi è nel campione al tempo $n+1$ con probabilità $\frac sn\cdot\frac n{n+1}=\frac s{n+1}$.

> [!question] Domanda tipica d'esame
> Cosa si chiede a un campione di dimensione fissa $s$ di uno stream, e perché non basta il campione di proporzione fissa? Enuncia l'algoritmo Reservoir Sampling $RS(s)$ e il teorema sulla probabilità $\frac sn$.
### Prossimi passi
Giovedì si fa l'analisi del reservoir sampling. Le slide proseguono (pp. 40-48) con le **finestre scorrevoli**: contare gli 1 negli ultimi $N$ bit di uno stream binario, il limite inferiore di $N$ bit per la risposta esatta e l'algoritmo approssimato **DGIM** (dalle iniziali di Datar, Gionis, Indyk e Motwani, slide p. 46) con spazio $O(\log^2N)$.
## Analisi del reservoir sampling
Lezione 12 (12/11/2026), slide ch04-streams1_Andy_11_26, pp. 36-38, e slides_PER_RND_SAMPLING_11_2026 (*Notes for Distributed Random Sampling*, A. Clementi), pp. 12-21 (numeri di pagina del PDF): la dimostrazione per induzione che il **reservoir sampling** tiene ogni elemento con probabilità $\frac sn$, poi la versione più forte (Vitter, 1985) in cui l'intero campione è un sottoinsieme **uniforme** fra tutti quelli di dimensione $s$.

> [!warning] Ricostruita dalle sole slide
> Di questa lezione non c'è registrazione: la sezione è ricostruita dalle slide. Argomenti e data vengono dal **diario ufficiale delle lezioni** del docente, quindi sono certi; manca ciò che ha detto a voce. Le slide sono ch04-streams1_Andy_11_26 pp. 36-38 e slides_PER_RND_SAMPLING_11_2026 pp. 12-21. Il diario conferma **entrambe** le dimostrazioni: prima l'uniformità del singolo elemento, poi l'analisi più approfondita sui sottoinsiemi. La lezione era cominciata con [Fisher-Yates](#Permutazioni%20casuali%20e%20campionamento%20distribuito), qui nella sezione successiva.

### Il problema e l'algoritmo
Il problema è quello introdotto alla fine della lezione 11 ([05 - Data stream > Campionare uno stream](#Campionare%20uno%20stream)): mantenere un campione $S$ di dimensione **fissa** $s$ di uno stream di lunghezza ignota, tale che dopo $n$ elementi ciascuno stia in $S$ con probabilità $\frac sn$ (slide ch04 p. 35). L'algoritmo $RS(s)$ è quello di [05 - Data stream > Reservoir sampling](#Reservoir%20sampling) (slide ch04 p. 36).

### Prima dimostrazione: la probabilità marginale $\frac sn$
> [!quote] Teorema (slide ch04 p. 36)
> Per ogni $s\geq1$ e ogni tempo $n\geq s$, dopo $n$ passi il campione di $RS(s)$ contiene ciascuno degli $n$ elementi visti finora con probabilità $\frac sn$.

**Dimostrazione** (per induzione su $n$, slide ch04 pp. 37-38).
1. **Base** $n=s$: i primi $s$ elementi sono tutti nel campione, ciascuno con probabilità $\frac ss=1$.
2. **Ipotesi induttiva**: dopo $n$ passi ogni elemento visto è in $S$ con probabilità $\frac sn$.
3. **Il nuovo elemento** $n+1$ entra in $S$ con probabilità $\frac s{n+1}$ per costruzione.
4. **Un elemento vecchio** $x$ già in $S$ ci resta se il nuovo viene scartato, oppure se viene preso ma il posto da liberare (scelto con probabilità $\frac1s$ fra gli $s$) non è quello di $x$:

$$\underbrace{\left(1-\frac s{n+1}\right)}_{\text{$n+1$ scartato}}+\underbrace{\frac s{n+1}}_{\text{$n+1$ preso}}\cdot\underbrace{\frac{s-1}s}_{\text{$x$ non rimosso}}=\frac{n+1-s+s-1}{n+1}=\frac n{n+1}$$

5. La scelta al passo $n+1$ è indipendente da quanto accaduto prima (nostra aggiunta: è questo che permette di moltiplicare), quindi

$$\Pr[x\in S\text{ al tempo }n+1]=\frac sn\cdot\frac n{n+1}=\frac s{n+1}.\qquad\blacksquare$$

### Seconda dimostrazione: il campione è un sottoinsieme uniforme
Il deck PER_RND_SAMPLING formula il problema in modo più forte (slide pp. 12-15). Lo stream è $a_1,a_2,\dots,a_k,\dots$ (modello **one-pass**: un elemento passato non si recupera se non è stato memorizzato; l'obiettivo è poca memoria e tempo di risposta breve).

> [!quote] Problema P2 e obiettivo di uniformità (slide pp. 14-15)
> Mantenere, a ogni round $k\geq s$, un sottoinsieme casuale $\mathcal S(s,k)$ di esattamente $s$ elementi di $\{a_1,\dots,a_k\}$ tale che
>
> $$\forall S'\in\binom{\{a_1,\dots,a_k\}}{s}:\qquad\Pr[\mathcal S(s,k)=S']=\frac1{\binom ks}=\frac{s!\,(k-s)!}{k!}$$

L'algoritmo è lo stesso reservoir sampling, scritto con un solo indice casuale (slide p. 16):

```pseudo
\begin{algorithm}
\caption{RSA (Reservoir Sampling Algorithm)}
\begin{algorithmic}
\Require stream $a_1,\dots,a_k,\dots$; $s \in [n]$
\State $\mathcal S(s,k) \gets \emptyset$
\For{$k \gets 1$ \textbf{to} $s$}
	\State $\mathcal S(s,k) \gets \mathcal S(s,k) \cup \{a_k\}$
\EndFor
\For{$k \gets s+1, s+2, \dots$}
	\State scegli $j$ uniformemente in $[k]$
	\If{$j \leq s$}
		\State sostituisci $a_j$ con $a_k$ \Comment{caso (i)}
	\Else
		\State scarta $a_k$ \Comment{caso (ii)}
	\EndIf
\EndFor
\State mantieni e restituisci $\mathcal S(s,k)$
\end{algorithmic}
\end{algorithm}
```

Con un solo lancio si ottengono entrambe le scelte di $RS(s)$ (nostra aggiunta): $j\leq s$ con probabilità $\frac sk$ e, condizionato a questo, $j$ è uniforme su $[s]$, cioè il posto da liberare ha probabilità $\frac1s$. Qui "$a_j$" indica l'elemento in posizione $j$ del campione.

> [!quote] Teorema 1 (slide p. 16)
> Per ogni $s\geq1$, al round $k\geq s$, per ogni $S'\subseteq\{a_1,\dots,a_k\}$ con $|S'|=s$, la probabilità che RSA restituisca $S'$ è $1/\binom ks$.

**Dimostrazione** (per induzione su $k$, slide pp. 17-20).
1. **Base** $k=s$: RSA ha inserito i primi $s$ elementi; l'unico sottoinsieme di dimensione $s$ è $\{a_1,\dots,a_s\}$ e ha probabilità $1=1/\binom ss$.
2. **Ipotesi induttiva**: dopo $k$ elementi ogni sottoinsieme di dimensione $s$ di $\{a_1,\dots,a_k\}$ è $\mathcal S(s,k)$ con probabilità $1/\binom ks$.
3. Arriva $a_{k+1}$, si sceglie $j$ uniforme in $[k+1]$: se $j>s$ l'elemento è scartato, se $j\leq s$ sostituisce l'elemento in posizione $j$. Si fissa un generico $S'\subseteq\{a_1,\dots,a_{k+1}\}$ con $|S'|=s$ e si distinguono due casi.
4. **Caso (a): $a_{k+1}\notin S'$** (slide p. 18). Serve la congiunzione di due eventi indipendenti: $a_{k+1}$ scartato ($j>s$, probabilità $\frac{k+1-s}{k+1}$) e $S'$ già scelto al round precedente (probabilità $1/\binom ks$ per ipotesi induttiva):

$$\Pr[\mathcal S(s,k+1)=S']=\frac{k+1-s}{k+1}\cdot\frac{s!\,(k-s)!}{k!}=\frac{s!\,(k+1-s)!}{(k+1)!}=\frac1{\binom{k+1}s}$$

5. **Caso (b): $a_{k+1}\in S'$** (slide p. 19). Sia $S_{\text{fixed}}=S'\setminus\{a_{k+1}\}$, di $s-1$ elementi. Il campione precedente doveva essere $S_k=S_{\text{fixed}}\cup\{X\}$ con $X$ un qualunque elemento di $\{a_1,\dots,a_k\}\setminus S_{\text{fixed}}$, e $a_{k+1}$ deve aver sostituito proprio $X$. Le scelte di $X$ sono $k-(s-1)=k-s+1$.
6. Le configurazioni sono mutuamente esclusive, quindi si sommano (slide p. 20); per ciascuna: probabilità $1/\binom ks$ (ipotesi induttiva), $a_{k+1}$ entra con probabilità $\frac s{k+1}$, sostituisce proprio $X$ con probabilità $\frac1s$:

$$\Pr[\mathcal S(s,k+1)=S']=(k-s+1)\left[\frac1{\binom ks}\cdot\frac s{k+1}\cdot\frac1s\right]=(k-s+1)\cdot\frac{s!\,(k-s)!}{k!}\cdot\frac1{k+1}=\frac{s!\,(k-s+1)!}{(k+1)!}=\frac1{\binom{k+1}s}.\qquad\blacksquare$$

Dal Teorema 1 si ritrova la prima dimostrazione (nostra aggiunta): i sottoinsiemi di dimensione $s$ che contengono un elemento fissato sono $\binom{k-1}{s-1}$, quindi

$$\Pr[a_i\in\mathcal S(s,k)]=\frac{\binom{k-1}{s-1}}{\binom ks}=\frac sk.$$

Il viceversa non vale in generale: probabilità marginali uguali non implicano che tutti i sottoinsiemi siano equiprobabili.

Riferimento principale (slide p. 21): J. S. Vitter, *Random Sampling with a Reservoir* (1985).

> [!question] Domanda tipica d'esame
> Dimostra per induzione che il reservoir sampling $RS(s)$ mantiene ogni elemento visto con probabilità $\frac sn$. Poi dimostra la versione forte: ogni sottoinsieme di dimensione $s$ dei primi $k$ elementi è il campione con probabilità $1/\binom ks$ (i due casi $a_{k+1}\notin S'$ e $a_{k+1}\in S'$).

### Prossimi passi
Il 17/11 il reservoir sampling diventa il mattone per stimare il numero di triangoli in uno stream di archi (TRIÈST-BASE), con un reservoir di $M$ archi. Prima, l'altra parte della lezione del 12/11: le permutazioni casuali.

## Permutazioni casuali e campionamento distribuito
Lezione 12 (12/11/2026), slide slides_PER_RND_SAMPLING_11_2026 (*Notes for Distributed Random Sampling*), pp. 3-11 e 22-38 (numeri di pagina del PDF): l'algoritmo di **Fisher-Yates** per una permutazione casuale e il campione uniforme di dimensione fissa da un array, la sua combinazione con il reservoir sampling (**PRSA**) per mantenere un campione ordinato a caso, e il protocollo per **fondere** campioni uniformi tenuti da nodi diversi di una rete a stella, con la distribuzione **ipergeometrica**.

> [!warning] Ricostruita dalle sole slide
> Di questa lezione non c'è registrazione: la sezione è ricostruita dalle slide. Argomenti e data vengono dal **diario ufficiale delle lezioni** del docente, quindi sono certi; manca ciò che ha detto a voce. Le slide sono slides_PER_RND_SAMPLING_11_2026 pp. 3-11 e 22-38. Il diario del 12/11 elenca **Fisher-Yates** e la sua applicazione al campione di dimensione fissa, prima del reservoir sampling. **Non** elenca invece PRSA, la fusione di campioni in una rete a stella e l'ipergeometrica: sono nelle slide, ma probabilmente non sono stati svolti.

### Il quadro: tre problemi di campionamento
Il deck si apre (pp. 3-5) con tre compiti:
1. **Campione uniforme da un array**: dato $A$ di $n$ elementi in un array $\vec A[1:n]$, l'algoritmo di Fisher-Yates genera una permutazione u.a.r. $\vec A_\pi$; i primi $s$ elementi $\mathcal S$ sono (a) un sottoinsieme uniforme fra i $\binom ns$ di dimensione $s$ e (b) ordinati u.a.r. fra le $s!$ disposizioni.
2. **Campione uniforme da uno stream** (il server $C$ riceve $a_1,a_2,\dots$): mantenere online un campione $\mathcal S(k)$ di dimensione $s$ senza rimpiazzo che (a1) alla fine del round $k$ sia uniforme sui sottoinsiemi di dimensione $s$ di $\vec A[1,k]$ e (b1) sia mantenuto in ordine casuale.
3. **Campionamento distribuito**: in una rete a stella con server centrale $C$ e $m\geq2$ nodi periferici $P_1,\dots,P_m$, il dataset $A$ è partizionato in $A_1,\dots,A_m$ tenuti privatamente dai nodi; $C$ deve ottenere un campione di $A$ ottimizzando la **complessità in messaggi**. Il protocollo ingenuo (ogni nodo manda il proprio campione e la propria dimensione $n_i$) costa $\tilde\Theta(m\cdot s)$; quello ottimo, basato sul **principio delle decisioni differite**, costa $\tilde\Theta(m+s)$.

### Fisher-Yates
```pseudo
\begin{algorithm}
\caption{FYA (Fisher-Yates Shuffle)}
\begin{algorithmic}
\Require $\vec A[1:n]$ di $n$ interi distinti
\Ensure una permutazione u.a.r. $\vec A_\pi$ di $\vec A$
\State $\vec A_\pi[1:n] \gets A[1:n]$
\For{$i \gets 1$ \textbf{to} $n$}
	\State scegli $j$ uniformemente in $[i]$
	\State scambia $\vec A_\pi[i]$ con $\vec A_\pi[j]$
\EndFor
\State \Return $\vec A_\pi[1:n]$
\end{algorithmic}
\end{algorithm}
```
(slide p. 7)

> [!quote] Lemma 1 (slide p. 8)
> Alla fine di ogni round $i=1,\dots,n$, il prefisso $\vec A_\pi[1:i]$ è una permutazione casuale dei primi $i$ elementi del vettore iniziale $A[1:i]$.

**Dimostrazione** (per induzione su $i$, slide pp. 8-9). Sia $\langle a_1,\dots,a_i\rangle$ una qualunque disposizione di $A[1:i]$ e $\mathcal E(i)$ l'evento "$\vec A_\pi[1:i]=\langle a_1,\dots,a_i\rangle$"; si vuole $\Pr[\mathcal E(i)]=\frac1{i!}$.
1. **Base** $i=1$: $\Pr[\mathcal E(1)]=1=\frac1{1!}$.
2. **Ipotesi induttiva**: alla fine del round $i-1$, $\Pr[\mathcal E(i-1)]=\frac1{(i-1)!}$ per ogni disposizione dei primi $i-1$ elementi.
3. Al round $i$ si sceglie $J(i)$ uniforme in $[i]$; due casi mutuamente esclusivi.
4. **Caso a)** $J(i)=i$: nessuno scambio, l'unica configurazione favorevole è che l'elemento iniziale $\vec A[i]$ sia $a_i$ e che il prefisso al round $i-1$ fosse $\langle a_1,\dots,a_{i-1}\rangle$. Poiché $\Pr[J(i)=i]=\frac1i$, per indipendenza e ipotesi induttiva $\Pr[\mathcal E(i)]=\frac1{(i-1)!}\cdot\frac1i$.
5. **Caso b)** $J(i)=k$ per qualche $k<i$: sia $a_i=x$. L'unica configurazione favorevole è che al round $i-1$ fosse $\vec A_\pi[1,i-1]=\langle a_1,\dots,a_k=x,\dots,a_{i-1}\rangle$, cioè con $x$ in posizione $k$ (e l'elemento iniziale $\vec A[i]$ uguale all'$a_k$ voluto, *nostra aggiunta*). La configurazione è unica e si ripete l'argomento del caso a).
6. In entrambi i casi (nostra aggiunta: l'elemento iniziale $\vec A[i]$ deve finire nella posizione che ha nella disposizione voluta, quindi esattamente un valore di $J(i)$ è favorevole) si ottiene $\Pr[\mathcal E(i)]=\frac1{(i-1)!}\cdot\frac1i=\frac1{i!}$. $\blacksquare$

> [!quote] FY-Sample e Lemma (slide p. 10)
> **FY-Sample**$(\vec A[1:n],s)$: esegui FYA e restituisci $\mathcal S:=\vec A_\pi[1:s]$.
> La distribuzione di $\mathcal S$ soddisfa: (a) come sottoinsieme non ordinato, $\mathcal S$ è uniforme sui $\binom ns$ sottoinsiemi; (b) $\vec{\mathcal S}[1:s]$ è ordinato u.a.r. fra le $s!$ disposizioni.

**Dimostrazione** (slide p. 10). (a) Fissato un sottoinsieme $S\subset A$ di dimensione $s$: alla fine $\vec A[1:n]$ è una permutazione casuale completa, e le permutazioni che mettono gli elementi di $S$ nelle prime $s$ posizioni sono $s!\,(n-s)!$, quindi $\Pr[\mathcal S=S]=\frac{s!\,(n-s)!}{n!}=1/\binom ns$. (b) Conseguenza immediata di FYA. $\blacksquare$

### Campione ordinato da uno stream: PRSA
> [!quote] Problema P3 (slide p. 22)
> Dato lo stream $a_1,\dots,a_k,\dots$, generare e mantenere a ogni round $k\geq1$ un campione ordinato $\vec{\mathcal S}(s,k)$ di dimensione $s$ tale che (a) sia scelto u.a.r. fra tutti i sottoinsiemi di dimensione $s$ di $\{a_1,\dots,a_k\}$; (b) i suoi elementi siano ordinati u.a.r.

Si combinano RSA ([05 - Data stream > Seconda dimostrazione: il campione è un sottoinsieme uniforme](#Seconda%20dimostrazione%20il%20campione%20%C3%A8%20un%20sottoinsieme%20uniforme)) e FYA:

```pseudo
\begin{algorithm}
\caption{PRSA (Permuting Reservoir Sampling Algorithm)}
\begin{algorithmic}
\Require stream $a_1,\dots,a_k,\dots$; $s \in [n]$
\State $\vec{\mathcal S}(s,0)[1:s] \gets \vec 0$
\For{$k \gets 1$ \textbf{to} $s$} \Comment{applica FYA}
	\State $\vec{\mathcal S}(s,k)[k] \gets a_k$; scegli $i$ uniformemente in $[k]$
	\State scambia $\vec{\mathcal S}(s,k)[i]$ con $\vec{\mathcal S}(s,k)[k]$
\EndFor
\For{$k \gets s+1, \dots$} \Comment{i due casi di RSA}
	\State scegli $j$ uniformemente in $[k]$
	\If{$j \leq s$} \Comment{caso (i)}
		\State rimuovi $a_j$ da $\vec{\mathcal S}(s,k-1)[1:s]$; i primi $s-1$ elementi di $\vec{\mathcal S}(s,k)$ sono quelli rimasti, nell'ordine di $\vec{\mathcal S}(s,k-1)$
		\State $\vec{\mathcal S}(s,k)[s] \gets a_k$; scegli $h$ uniformemente in $[s]$
		\State scambia $\vec{\mathcal S}(s,k)[s]$ con $\vec{\mathcal S}(s,k)[h]$ \Comment{applica FYA}
	\Else \Comment{caso (ii)}
		\State scarta $a_k$; $\vec{\mathcal S}(s,k) \gets \vec{\mathcal S}(s,k-1)$
	\EndIf
\EndFor
\State mantieni e restituisci $\vec{\mathcal S}(s,k)[1:s]$
\end{algorithmic}
\end{algorithm}
```
(slide p. 23)

> [!quote] Teorema 2 (slide p. 24)
> PRSA risolve il Problema P3 con spazio e tempo $\tilde O(s)$ per round. La procedura è descritta con copie distinte del vettore per chiarezza, ma tutte le operazioni si possono fare **in place** su un unico array di dimensione $s$.

**Traccia della dimostrazione** (slide pp. 24-25). Le proprietà (a) e (b) seguono dal Teorema 1 e dal Lemma 2 (nostra aggiunta: presumibilmente il lemma su FY-Sample, che nelle slide non è numerato).
1. Grazie alla strategia di RSA, l'insieme $\mathcal S(s,k)$ è uniforme sui $\binom ks$ sottoinsiemi.
2. Per l'ordine, induzione su $k$: si assume $\vec{\mathcal S}(s,k-1)[1:s]$ ordinato u.a.r.
3. **Caso (i)**, $a_k$ entra: il sottovettore $\vec{\mathcal S}(s,k)[1:s-1]$ è per costruzione una sotto-permutazione u.a.r. degli $s-1$ elementi sopravvissuti; inserendo $a_k$ in una posizione u.a.r. $h\in[s]$, l'analisi di FYA mostra che il vettore finale è ordinato u.a.r.
4. **Caso (ii)**, $a_k$ scartato: banale, l'ordine casuale del round precedente si conserva. $\blacksquare$

### Fondere campioni distribuiti
> [!quote] Problema P4 (slide p. 27)
> Rete a stella $G=(V,E)$ con $V=\{C,P_1,\dots,P_h\}$, $E=\{\{C,P_i\}:i=1,\dots,h\}$, $h\geq2$. $C$ deve mantenere un campione u.a.r. $\mathcal S$ di un dataset globale $D$ partizionato in $h$ sottoinsiemi disgiunti $D_1,\dots,D_h$, ciascuno gestito privatamente da $P_i$; $C$ non ha accesso diretto ai dati periferici.

- **Idea banale**: $C$ chiede tutti i dati ai nodi e campiona $s$ elementi dall'unione.
- **Idea di base**: i nodi generano campioni locali $\mathcal S_i$; $C$ decide, con un processo casuale locale, quanti elementi $s_i$ chiedere a ciascun $P_i$ per formare il campione globale.

#### La distribuzione ipergeometrica
> [!quote] Definizione (slide p. 28)
> Dato un dataset di $n$ elementi, di cui $m$ "successi" (tipo 1) e $n-m$ "insuccessi" (tipo 2), il numero $X$ di successi in un campione u.a.r. **senza rimpiazzo** di dimensione $s$ ha distribuzione $X\sim\text{Hypergeometric}(n,m,s)$:
>
> $$\Pr[X=k]=\frac{\binom mk\binom{n-m}{s-k}}{\binom ns},\qquad k\in\{\max(0,s-(n-m)),\dots,\min(s,m)\}.$$

> [!quote] Fatti (slide pp. 29-30)
> - $\mathbb E[X]=s\cdot\frac mn$ e $\mathrm{Var}(X)=s\cdot\frac mn\cdot\frac{n-m}n\cdot\frac{n-s}{n-1}$; il termine $\frac{n-s}{n-1}$ è il **fattore di correzione per popolazione finita**.
> - **Urna**: se $Y_1,\dots,Y_s$ sono le variabili binarie delle estrazioni ($Y_i=1$ se l'$i$-esima è un successo), $\Pr[Y_1=1]=\frac mn$, $\Pr[Y_2=1\mid Y_1=1]=\frac{m-1}{n-1}$, $\Pr[Y_2=1\mid Y_1=0]=\frac m{n-1}$.
> - **Scambiabilità**: la sequenza è scambiabile, la probabilità di una sequenza dipende solo dal numero totale $k$ di successi:
>
> $$\Pr[Y_1=y_1\wedge\dots\wedge Y_s=y_s]=\frac{m!\,(n-m)!\,(n-s)!}{n!\,(m-k)!\,(n-m-(s-k))!}.$$

Per $h\geq3$ (caso multivariato) la logica è simile ma i calcoli più complessi: le slide si limitano a $h=2$.

#### Il protocollo WHS
```pseudo
\begin{algorithm}
\caption{WHS (Weighted Hypergeometric Merging), $h=2$}
\begin{algorithmic}
\State $C$ chiede $|D_1|$ e $|D_2|$ a $P_1$ e $P_2$
\State $C$ pone $n_1 \gets |D_1|$, $n_2 \gets |D_2|$, $n \gets n_1+n_2$ e genera $k \sim$ Hypergeometric$(n, n_1, s)$
\State $C$ invia $k$ a $P_1$ e $s-k$ a $P_2$
\State ogni $P_i$ estrae da $D_i$ un campione $\mathcal S_i$ di dimensione $s$
\State $P_1$ estrae da $\mathcal S_1$ un sottoinsieme u.a.r. $\mathcal R_1$ di dimensione $k$; $P_2$ estrae da $\mathcal S_2$ un sottoinsieme u.a.r. $\mathcal R_2$ di dimensione $s-k$; li inviano a $C$
\State $C$ mantiene $\mathcal S \gets \mathcal R_1 \cup \mathcal R_2$
\end{algorithmic}
\end{algorithm}
```
(slide p. 31)

> [!warning] Refusi nella slide p. 31
> La slide indica la dimensione di $D_2$ come "$\ell=n-m$" e al passo 5 scrive "$P_2$ extracts $\mathcal R_1$ from $\mathcal S_B$": va letto $\mathcal R_2$ da $\mathcal S_2$, come nel resto della prova *(nostra aggiunta)*. La prova assume implicitamente $n_1,n_2\geq s$, perché i campioni locali hanno dimensione $s$ *(nostra aggiunta)*.

> [!quote] Teorema 6 (correttezza della fusione, slide p. 32)
> Nel sistema a stella con $D=D_1\cup D_2$, il protocollo WHS genera un campione $\mathcal S$ u.a.r. di dimensione $s$, con complessità in messaggi $O(s+h)$, $h=2$. Cioè, per ogni $X\subset D$ di dimensione $s$: $\Pr[\mathcal S=X]=1/\binom ns$.

**Dimostrazione** (slide pp. 33-38). Sia $X$ con $k$ elementi in $D_1$ e $s-k$ in $D_2$. $\Pr[\mathcal S=X]$ è il prodotto delle probabilità di tre eventi (indipendenti perché $C$, $P_1$, $P_2$ usano casualità separate, *nostra aggiunta*):
1. $E_1$: la variabile ipergeometrica $K$ vale $k$:

$$\Pr[E_1]=\frac{\binom{n_1}k\binom{n_2}{s-k}}{\binom ns}.$$

2. $E_2$: $\mathcal S_1$ contiene $X\cap D_1$ e questi sono scelti come $\mathcal R_1$. La probabilità che un insieme fissato di $k$ elementi sia in un campione uniforme di dimensione $s$ fra $n_1$ è $\binom{n_1-k}{s-k}/\binom{n_1}s$ (si scelgono gli altri $s-k$); quella di sceglierli dal campione è $1/\binom sk$:

$$\Pr[E_2]=\frac{\binom{n_1-k}{s-k}}{\binom{n_1}s}\cdot\frac1{\binom sk}.$$

3. $E_3$: $\mathcal S_2$ contiene $X_2=X\cap D_2$ ($|X_2|=s-k$) e questi sono scelti come $\mathcal R_2$ (p. 35). **Inclusione**: i modi di formare $\mathcal S_2$ contenente $X_2$ sono $\binom{n_2-|X_2|}{s-|X_2|}$, quindi

$$\Pr[X_2\subset\mathcal S_2]=\frac{\binom{n_2-(s-k)}{s-(s-k)}}{\binom{n_2}s}=\frac{\binom{n_2-s+k}k}{\binom{n_2}s}.$$

**Selezione**: $\Pr[\text{scegliere }X_2\mid X_2\subset\mathcal S_2]=1/\binom s{s-k}$. Quindi

$$\Pr[E_3]=\frac{\binom{n_2-s+k}k}{\binom{n_2}s\binom s{s-k}}.$$

4. **Identità del comitato** (p. 36): $\binom NK\binom Kr=\binom Nr\binom{N-r}{K-r}$. Con $N=n_2$, $K=s$, $r=s-k$:

$$\binom{n_2}s\binom s{s-k}=\binom{n_2}{s-k}\binom{n_2-(s-k)}{s-(s-k)}=\binom{n_2}{s-k}\binom{n_2-s+k}k,$$

e sostituendo

$$\Pr[E_3]=\frac{\binom{n_2-s+k}k}{\binom{n_2}{s-k}\binom{n_2-s+k}k}=\frac1{\binom{n_2}{s-k}}.$$

5. Nel prodotto, il $\binom{n_2}{s-k}$ al numeratore di $\Pr[E_1]$ si cancella con il denominatore di $\Pr[E_3]$ (p. 37): il binomiale $\binom{n_2-s+k}k$ dell'inclusione locale è proprio ciò che serve a trasformare la scelta locale $\binom{n_2}s$ nella componente ipergeometrica $\binom{n_2}{s-k}$.
6. Totale (p. 38):

$$\Pr[\mathcal S=X]=\left[\frac{\binom{n_1}k\binom{n_2}{s-k}}{\binom ns}\right]\cdot\left[\frac{\binom{n_1-k}{s-k}}{\binom{n_1}s\binom sk}\right]\cdot\left[\frac1{\binom{n_2}{s-k}}\right]=\frac{\binom{n_1}k\binom{n_1-k}{s-k}}{\binom ns\binom{n_1}s\binom sk}.$$

Per la stessa identità, $\binom{n_1}k\binom{n_1-k}{s-k}=\binom{n_1}s\binom sk$, e tutto si cancella:

$$\Pr[\mathcal S=X]=\frac1{\binom ns}.$$

Il campione è un campione casuale semplice (SRS). $\blacksquare$

> [!question] Domanda tipica d'esame
> Descrivi l'algoritmo di Fisher-Yates e dimostra che il prefisso dopo il round $i$ è una permutazione casuale. Descrivi il protocollo WHS per fondere i campioni di due nodi in una rete a stella e dimostra che il campione ottenuto è uniforme: qual è il ruolo della distribuzione ipergeometrica?

### Prossimi passi
Il 17/11 il reservoir sampling viene applicato agli archi di un grafo, per stimarne i triangoli.

## Conteggio dei triangoli in uno stream di archi (TRIÈST-BASE)
Lezione 13 (17/11/2026), prima parte, slide count-triangles-slides-andy-11-11-26, pp. 1-28: l'algoritmo **TRIÈST-BASE** (De Stefani, Epasto, Riondato, Upfal, 2016) stima il numero di triangoli, globali e incidenti a ogni vertice, di un grafo che arriva come stream di archi, tenendo in memoria al più $M$ archi scelti con il reservoir sampling; gli stimatori sono resi **non distorti** moltiplicando i conteggi sul campione per l'inverso della probabilità che tre archi fissati siano nel reservoir.

> [!warning] Ricostruita dalle sole slide
> Di questa lezione non c'è registrazione: la sezione è ricostruita dalle slide. Argomenti e data vengono dal **diario ufficiale delle lezioni** del docente, quindi sono certi; manca ciò che ha detto a voce. Le slide sono count-triangles-slides-andy-11-11-26 pp. 1-28, con le annotazioni a mano del docente. Il diario del 17/11 parla di progetto dello sketch e **analisi della media**, senza varianza né concentrazione, come negli obiettivi delle slide.

Obiettivi dichiarati (slide p. 2): costruire uno sketch campionario con memoria limitata (un reservoir di $M$ archi); mantenere **esattamente** i triangoli presenti nel campione, globali e per vertice; ricavare la probabilità che tre archi fissati siano nel reservoir; dimostrare che la correzione per questa probabilità rende gli stimatori non distorti. Fuori dalla lezione: varianza, concentrazione, la variante TRIÈST-IMPR e le cancellazioni di archi (solo stream *insertion-only*, solo l'**aspettazione**).

### Modello e stato dell'algoritmo
> [!quote] Modello e task (slide p. 3)
> Un grafo semplice non orientato arriva come stream di archi $e_1,e_2,\dots$ con $e_i=\{u_i,v_i\}$; il tempo $t$ coincide con il numero di archi distinti letti. Sia $E^{(t)}=\{e_1,\dots,e_t\}$, $G^{(t)}=(V^{(t)},E^{(t)})$, $\Delta^{(t)}$ l'insieme dei triangoli di $G^{(t)}$ e $\Delta^{(t)}_v=\{\lambda\in\Delta^{(t)}:v\text{ è un vertice di }\lambda\}$.
> **Task**: stimare a ogni tempo $t$ sia $T^{(t)}=|\Delta^{(t)}|$ sia $T^{(t)}_v=|\Delta^{(t)}_v|$, usando al più $M$ archi memorizzati (nel paper $M\geq6$).

Stato mantenuto (slide p. 4; $M$ è la dimensione massima della memoria, annotazione a mano):
- $S\subseteq E^{(t)}$: il **reservoir**, di $\min(t,M)$ archi;
- $G_S=(V_S,S)$: il sottografo campionato;
- $\tau$: numero di triangoli interamente contenuti in $G_S$;
- $\tau_v$: numero di triangoli di $G_S$ incidenti a $v$ (vale 0 se $v$ non è in $V_S$);
- $N^S_u$: i vicini di $u$ nel campione.

L'idea: non si campionano direttamente i triangoli, ma gli **archi**, e si contano tutti i triangoli che questi archi formano nel reservoir.

### Reservoir di archi e aggiornamento dei contatori
La regola al passo $t$ (slide p. 5) è il reservoir sampling con $M$ al posto di $s$: se $t\leq M$ si inserisce $e_t$; se $t>M$, con probabilità $\frac Mt$ si sceglie uniformemente un arco di $S$, lo si rimuove e si inserisce $e_t$; con probabilità $1-\frac Mt$ si ignora $e_t$.

Quando un arco $e=\{u,v\}$ entra o esce da $S$, cambiano solo i triangoli che lo contengono (slide p. 6). Sia $C=N^S_u\cap N^S_v$: ogni $w\in C$ individua il triangolo $(u,v,w)$ con gli altri due archi già in $S$. Inserire $e$ **crea** esattamente $|C|$ triangoli in $G_S$, rimuoverlo ne **distrugge** esattamente $|C|$; per ogni $w\in C$ il contatore globale e i tre contatori locali di $u,v,w$ cambiano di $\pm1$.

```pseudo
\begin{algorithm}
\caption{TRIÈST-BASE (Algoritmo 1)}
\begin{algorithmic}
\State $S \gets \emptyset$; $t \gets 0$; $\tau \gets 0$; tutti i $\tau_v \gets 0$
\For{\textbf{each} arco $e=\{u,v\}$ dello stream}
	\State $t \gets t+1$
	\If{\Call{SampleEdge}{$e, t$}}
		\State $S \gets S \cup \{e\}$
		\State \Call{UpdateCounters}{$+1, e$}
	\EndIf
\EndFor
\Function{SampleEdge}{$e, t$}
	\If{$t \leq M$}
		\State \Return true
	\EndIf
	\If{Bernoulli$(M/t) = 1$}
		\State scegli $e' \in S$ uniformemente a caso
		\State $S \gets S \setminus \{e'\}$; \Call{UpdateCounters}{$-1, e'$}
		\State \Return true
	\EndIf
	\State \Return false
\EndFunction
\Function{UpdateCounters}{$\sigma, e=\{u,v\}$} \Comment{$\sigma \in \{+1,-1\}$}
	\State $C \gets N^S_u \cap N^S_v$
	\For{\textbf{each} $w \in C$}
		\State $\tau \gets \tau + \sigma$; $\tau_u \gets \tau_u + \sigma$; $\tau_v \gets \tau_v + \sigma$; $\tau_w \gets \tau_w + \sigma$
	\EndFor
\EndFunction
\end{algorithmic}
\end{algorithm}
```
(slide pp. 7-8)

> [!warning] Attenzione all'ordine (slide p. 8)
> Per una **rimozione** l'arco esce prima da $S$ e poi si decrementano i contatori; per un'**inserzione** l'arco entra prima in $S$ e poi si incrementano. In entrambi i casi $N^S_u\cap N^S_v$ individua correttamente i vertici che completano un triangolo (l'arco $\{u,v\}$ stesso non cambia l'insieme dei vicini comuni di $u$ e $v$, *nostra aggiunta*).

### Le stime restituite
> [!quote] Definizione (slide p. 9)
> Per $1\leq a\leq\min\{M,b\}$:
>
> $$\xi_{a,b}=\begin{cases}1 & b\leq M\\[2pt] \dfrac{\binom ba}{\binom Ma}=\displaystyle\prod_{i=0}^{a-1}\frac{b-i}{M-i} & b>M\end{cases}$$
>
> Per i triangoli si usa $\xi^{(t)}:=\xi_{3,t}$ e si restituisce
>
> $$\widehat T^{(t)}=\xi^{(t)}\tau^{(t)},\qquad\widehat T^{(t)}_v=\xi^{(t)}\tau^{(t)}_v.$$

Se $t\leq M$, $\xi^{(t)}=1$ e le risposte sono esatte; se $t>M$, $\xi^{(t)}=\frac{t(t-1)(t-2)}{M(M-1)(M-2)}$.

Piano delle prove (slide p. 10), con due ingredienti indipendenti: correttezza **deterministica** dei contatori e probabilità di inclusione dovuta alla **randomizzazione**.
1. Lemma A.1 (supporto): il reservoir è un sottoinsieme uniforme di $M$ archi.
2. Lemma 4.1: una famiglia fissata di $k$ archi è nel reservoir con probabilità $1/\xi_{k,t}$.
3. Lemma 4.3: dopo ogni aggiornamento $\tau$ e $\tau_v$ sono i **veri** conteggi nel grafo campionato $G_S$.
4. Teorema 4.2: $\mathbb E[\widehat T^{(t)}]=|\Delta^{(t)}|$ e, per ogni $v$, $\mathbb E[\widehat T^{(t)}_v]=|\Delta^{(t)}_v|$.

### Lemma A.1: il reservoir è uniforme
> [!quote] Lemma A.1 (Vitter 1985, slide p. 11)
> Per $t>M$ e ogni $A\subseteq E^{(t)}$ con $|A|=M$: $\Pr[S=A]=1/\binom tM$.

È il Teorema 1 della sezione precedente con $M$ al posto di $s$ e $t$ al posto di $k$ ([05 - Data stream > Seconda dimostrazione: il campione è un sottoinsieme uniforme](#Seconda%20dimostrazione%20il%20campione%20%C3%A8%20un%20sottoinsieme%20uniforme)). Nelle slide la prova (pp. 11-13) è barrata a mano con il rimando "vedi lezioni precedenti": per completezza, i due passi di induzione su $t$ (base $t=M$: $S=E^{(M)}$ con probabilità 1).
- **Caso $e_t\notin A$** (p. 12): il reservoir precedente deve essere $A$ e il nuovo arco non va accettato:

$$\Pr[S_t=A]=\Pr[S_{t-1}=A]\left(1-\frac Mt\right)=\frac1{\binom{t-1}M}\cdot\frac{t-M}t=\frac1{\binom tM},$$

usando $\binom tM=\frac t{t-M}\binom{t-1}M$.
- **Caso $e_t\in A$** (p. 13): con $B=A\setminus\{e_t\}$ ($M-1$ archi), il campione precedente deve essere $B\cup\{f\}$ per uno dei $t-M$ archi $f\in E^{(t-1)}\setminus B$:

$$\Pr[S_t=A]=\sum_{f\in E^{(t-1)}\setminus B}\Pr[S_{t-1}=B\cup\{f\}]\cdot\frac Mt\cdot\frac1M=(t-M)\frac1{\binom{t-1}M}\frac1t=\frac1{\binom tM}.\qquad\blacksquare$$

### Lemma 4.1: probabilità di inclusione
> [!quote] Lemma 4.1 (slide p. 14)
> Sia $B\subseteq E^{(t)}$ un insieme fissato di $k\leq t$ archi. Allora
>
> $$\Pr[B\subseteq S]=\begin{cases}0 & k>M\\ \xi^{-1}_{k,t} & k\leq M\end{cases}$$

**Dimostrazione** (slide pp. 14-16).
1. Casi immediati: $k>M$ è impossibile perché $|S|\leq M$; se $t\leq M$ tutti gli archi sono presenti e la probabilità è $1=\xi^{-1}_{k,t}$. Resta $t>M$, $k\leq M$.
2. Sia $\mathcal B=\{C\subseteq E^{(t)}:|C|=M,\ B\subseteq C\}$, i reservoir possibili che contengono $B$. Sono $|\mathcal B|=\binom{t-k}{M-k}$: gli altri $M-k$ archi si scelgono fra i $t-k$ restanti.
3. Per il Lemma A.1 ciascun $C\in\mathcal B$ ha probabilità $1/\binom tM$, e gli eventi $\{S=C\}$ sono disgiunti:

$$\Pr[B\subseteq S]=\frac{\binom{t-k}{M-k}}{\binom tM}.$$

4. Semplificando:

$$\frac{\binom{t-k}{M-k}}{\binom tM}=\frac{(t-k)!}{(M-k)!\,(t-M)!}\cdot\frac{M!\,(t-M)!}{t!}=\frac{M(M-1)\cdots(M-k+1)}{t(t-1)\cdots(t-k+1)}=\prod_{i=0}^{k-1}\frac{M-i}{t-i}=\frac1{\xi_{k,t}}.\qquad\blacksquare$$

Ecco perché $\xi_{k,t}$ è definito così. Il **caso chiave** è $k=3$, i tre archi di un triangolo fissato:

$$\Pr[\text{un triangolo fissato è tutto in }S]=\frac{M(M-1)(M-2)}{t(t-1)(t-2)}=\frac1{\xi^{(t)}}.$$

### Lemma 4.3: i contatori sono esatti nel campione
> [!quote] Lemma 4.3 (forma esplicitata, slide p. 17)
> Dopo ciascuna chiamata a UpdateCounters, $\tau=|\Delta_S|$ e $\tau_v=|\Delta_{S,v}|$ per ogni vertice $v$ (con $\tau_v=0$ se non esiste un contatore esplicito), dove $\Delta_S$ sono i triangoli di $G_S$ e $\Delta_{S,v}$ quelli incidenti a $v$.

**Dimostrazione** (per induzione sul numero di aggiornamenti; un arco inserito o rimosso può modificare solo i triangoli che lo contengono; slide pp. 18-20).
1. **Base**: all'inizio $S=\emptyset$, $\tau=0$, $\tau_v=0$; dopo il primo arco non ci può essere alcun triangolo.
2. **Inserzione, contatore globale** (p. 18). Sia $e=\{u,v\}$ inserito e $S^-=S\setminus\{e\}$ il campione prima; $C=N^{S^-}_u\cap N^{S^-}_v$. I triangoli nuovi sono esattamente quelli che contengono $e$:

$$\Delta_S=\Delta_{S^-}\,\dot\cup\,\{\{u,v,w\}:w\in C\},\qquad|\Delta_S|=|\Delta_{S^-}|+|C|.$$

Per ipotesi induttiva $\tau^-=|\Delta_{S^-}|$, e la procedura aggiunge 1 a $\tau$ per ogni $w\in C$: $\tau^+=\tau^-+|C|=|\Delta_S|$.
3. **Inserzione, contatori locali** (p. 19). Fissato un vertice arbitrario $x$, i triangoli nuovi che contengono $x$ sono $A_x=\{\{u,v,w\}:w\in C,\ x\in\{u,v,w\}\}$, quindi $|\Delta_{S,x}|=|\Delta_{S^-,x}|+|A_x|$. UpdateCounters incrementa $\tau_u,\tau_v,\tau_w$ per ciascun $w\in C$, cioè incrementa $\tau_x$ una volta per ogni triangolo nuovo che contiene $x$: $\tau^+_x=\tau^-_x+|A_x|=|\Delta_{S,x}|$. Vale anche se $|A_x|=0$ e per contatori creati al momento.
4. **Rimozione** (p. 20). Sia $e=\{u,v\}$ rimosso e $S^-=S\cup\{e\}$ il campione prima. I triangoli distrutti sono $D_e=\{\{u,v,w\}:w\in N^S_u\cap N^S_v\}$, quindi $\Delta_{S^-}=\Delta_S\,\dot\cup\,D_e$ e $|\Delta_S|=|\Delta_{S^-}|-|D_e|$. La procedura decrementa $\tau$ di $|D_e|$, quindi $\tau^+=|\Delta_S|$; e per ogni vertice $x$, con $D_{e,x}=\{\lambda\in D_e:x\in\lambda\}$, decrementa $\tau_x$ esattamente di $|D_{e,x}|$: $\tau^+_x=\tau^-_x-|D_{e,x}|=|\Delta_{S,x}|$.

Gli invarianti globali e locali resistono a ogni chiamata. $\blacksquare$

### Teorema 4.2: gli stimatori non sono distorti
> [!quote] Teorema 4.2 (slide p. 21)
> Per ogni $t$:
>
> $$\begin{cases}\widehat T^{(t)}=|\Delta^{(t)}| & t\leq M\quad\text{(esattezza)}\\ \mathbb E[\widehat T^{(t)}]=|\Delta^{(t)}| & t>M\quad\text{(unbiasedness)}\end{cases}$$
>
> e lo stesso vale per $\widehat T^{(t)}_v$ rispetto a $|\Delta^{(t)}_v|$.

**Dimostrazione, caso globale** (slide pp. 21-23).
1. **$t\leq M$**: $S=E^{(t)}$ e $\xi^{(t)}=1$, e il Lemma 4.3 dà $\widehat T^{(t)}=\tau^{(t)}=|\Delta^{(t)}|$.
2. **$t>M$**. Se $|\Delta^{(t)}|=0$ la stima è 0 con certezza; altrimenti, per ogni triangolo $\lambda\in\Delta^{(t)}$ con archi $E(\lambda)$, si definiscono l'indicatore e il suo contributo pesato:

$$I_\lambda=\mathbf 1\{E(\lambda)\subseteq S\},\qquad\delta_\lambda=\xi^{(t)}I_\lambda.$$

3. Per il Lemma 4.1 con $k=3$: $\Pr[I_\lambda=1]=\mathbb E[I_\lambda]=\frac1{\xi^{(t)}}$, quindi $\mathbb E[\delta_\lambda]=1$. È l'osservazione decisiva: ogni triangolo reale contribuisce **in media esattamente 1** alla stima, anche se quasi sempre non compare nel campione.
4. Per il Lemma 4.3, $\tau^{(t)}=|\Delta_S|=\sum_{\lambda\in\Delta^{(t)}}I_\lambda$ (un triangolo di $G_S$ è un triangolo di $G^{(t)}$ con i tre archi in $S$); moltiplicando per $\xi^{(t)}$, $\widehat T^{(t)}=\sum_{\lambda\in\Delta^{(t)}}\delta_\lambda$.
5. Per [linearità del valore atteso](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Linearit%C3%A0%20del%20valore%20atteso):

$$\mathbb E[\widehat T^{(t)}]=\sum_{\lambda\in\Delta^{(t)}}\mathbb E[\delta_\lambda]=\sum_{\lambda\in\Delta^{(t)}}1=|\Delta^{(t)}|.$$

Non serve alcuna indipendenza fra gli indicatori. $\blacksquare$

**Dimostrazione, caso locale** (slide p. 24). Fissato $v$, per il Lemma 4.3 $\tau^{(t)}_v=|\Delta_{S,v}|=\sum_{\lambda\in\Delta^{(t)}_v}I_\lambda$, e la correzione è la **stessa** per ogni triangolo. Se $t>M$:

$$\mathbb E[\widehat T^{(t)}_v]=\mathbb E\Big[\sum_{\lambda\in\Delta^{(t)}_v}\xi^{(t)}I_\lambda\Big]=\sum_{\lambda\in\Delta^{(t)}_v}\xi^{(t)}\Pr[E(\lambda)\subseteq S]=\sum_{\lambda\in\Delta^{(t)}_v}\xi^{(t)}\frac1{\xi^{(t)}}=|\Delta^{(t)}_v|.$$

Se $t\leq M$, $S=E^{(t)}$ e $\widehat T^{(t)}_v=\tau^{(t)}_v=|\Delta^{(t)}_v|$ esattamente; se $\Delta^{(t)}_v=\emptyset$ entrambi i lati valgono 0. $\blacksquare$

> [!example] Esempio numerico (slide p. 25)
> $M=6$, $t=10$. Per un triangolo fissato $\Pr[E(\lambda)\subseteq S]=\frac{6\cdot5\cdot4}{10\cdot9\cdot8}=\frac16$, quindi $\xi_{3,10}=6$. Con probabilità $\frac16$ i tre archi sono in $S$ e il triangolo contribuisce 6 alla stima, con probabilità $\frac56$ contribuisce 0: $\mathbb E[\delta_\lambda]=\frac16\cdot6+\frac56\cdot0=1$. Lo stesso vale per i triangoli che contengono un vertice $v$ fissato.

### Cosa resta fuori
Riassunto delle slide (p. 26): TRIÈST-BASE conserva **al più $M$ archi**, quindi lo spazio non dipende dalla lunghezza dello stream; i contatori sono esatti **nel reservoir** (Lemma 4.3), non nel grafo originale; un insieme fissato di 3 archi è incluso con probabilità $1/\xi_{3,t}$ (Lemma 4.1); la moltiplicazione per $\xi_{3,t}$ dà stimatori non distorti, globali e locali. Ma **non distorto non significa accurato in ogni esecuzione**: la dispersione richiederebbe l'analisi della varianza, fuori programma. Fonte (p. 28): arXiv:1602.07424v2, §4.1 (Algorithm 1, $\xi_{a,b}$, Lemma 4.1), §4.1.3 (Lemma 4.3, Teorema 4.2), Appendice A.1; la prova del Lemma A.1 e i dettagli dei contatori locali sono esplicitazioni didattiche aggiunte nelle slide.

> [!question] Domanda tipica d'esame
> Descrivi TRIÈST-BASE: stato mantenuto, reservoir di archi, aggiornamento dei contatori. Dimostra che $\Pr[B\subseteq S]=1/\xi_{k,t}$ e che $\widehat T^{(t)}=\xi^{(t)}\tau^{(t)}$ è uno stimatore non distorto di $|\Delta^{(t)}|$.
>
> Le domande per la classe delle slide (p. 27), con una traccia di risposta *(nostra aggiunta)*:
> 1. Perché correggere con $(t/M)^3$ non dà, in generale, uno stimatore *esattamente* non distorto? (Il reservoir è un campione **senza rimpiazzo**: i tre archi non sono inclusi indipendentemente con probabilità $\frac Mt$ ciascuno, e la probabilità vera è $\frac{M(M-1)(M-2)}{t(t-1)(t-2)}$.)
> 2. Perché la prova dell'aspettazione non richiede che i triangoli campionati siano indipendenti? (Basta la linearità del valore atteso.)
> 3. Perché l'intersezione dei vicinati comuni resta invariata quando si aggiunge o si toglie proprio l'arco $\{u,v\}$? (L'arco cambia $N_u$ di $v$ e $N_v$ di $u$, e né $u$ né $v$ può stare in $N_u\cap N_v$ in un grafo semplice.)
> 4. Perché la prova locale non richiede una nuova probabilità di inclusione? (Un triangolo incidente a $v$ è comunque un insieme fissato di 3 archi: vale lo stesso Lemma 4.1.)

### Prossimi passi
Nella stessa lezione cominciano i problemi di **conteggio** su stream, con il limite inferiore per contare gli 1 in una finestra; il 19/11 l'algoritmo approssimato DGIM.

## Finestre scorrevoli e algoritmo DGIM
Lezione 13 (17/11/2026), seconda parte, per il limite inferiore, e lezione 14 (19/11/2026) per DGIM e il filtraggio, slide ch04-streams1_Andy_11_26, pp. 39-64 (numeri di pagina del PDF; il numero stampato è di uno più alto, di due dalla p. 61): le query sugli ultimi $N$ elementi di uno stream, il limite inferiore di $N$ bit per contare esattamente gli 1 negli ultimi $k$ bit, l'algoritmo approssimato **DGIM** (Datar, Gionis, Indyk, Motwani, SICOMP 2002) con spazio $O(\log^2N)$ ed errore al più del 50%, e l'estensione alle somme di interi. La lezione si è chiusa con l'introduzione del problema del **filtraggio**.

> [!warning] Ricostruita dalle sole slide
> Di questa lezione non c'è registrazione: la sezione è ricostruita dalle slide. Argomenti e data vengono dal **diario ufficiale delle lezioni** del docente, quindi sono certi; manca ciò che ha detto a voce. Le slide sono ch04-streams1_Andy_11_26 pp. 39-64. Dal diario: il 17/11 l'introduzione ai problemi di conteggio e il limite inferiore lineare; il 19/11 DGIM con l'analisi di complessità e approssimazione, poi il problema del filtraggio con il *First-Cut Algorithm*, in modo informale. DGIM è stato ripreso nella [lezione di riepilogo del 22/12](#Ripasso%20del%2022%2012), che è registrata. L'estensione alle somme di interi e la riduzione dell'errore non compaiono nel diario.

### Query su una finestra scorrevole
Un modello utile: le query riguardano una **finestra** di lunghezza $N$, cioè gli $N$ elementi più recenti (slide p. 40). Il caso interessante per i big data è quando $N$ è così grande che la finestra non sta in memoria né su disco, oppure ci sono così tanti stream che non si possono tenere le finestre di tutti. Con $N=6$ la finestra scorre di un carattere a ogni arrivo (p. 41), come in [05 - Data stream > Karp-Rabin sullo stream](#Karp-Rabin%20sullo%20stream).

> [!example] Applicazione (slide p. 40)
> Ogni elemento dello stream è una transazione di una grande azienda. Per ogni prodotto $x$ si tiene uno stream 0/1 che dice se $x$ è stato venduto nella $j$-esima transazione ($j=1,\dots,N$). Query tipica: dato $k\leq N$, quante volte si è venduto $x$ nelle ultime $k$ transazioni?

> [!quote] Problema (slide p. 42)
> **Input**: uno stream binario infinito online $I$ e la lunghezza della finestra $N$.
> **Output**: la funzione $\#1(I,N,k)$ = numero di 1 negli ultimi $k$ bit, per ogni $k\leq N$.

La soluzione banale tiene gli $N$ bit più recenti e, quando arriva un bit nuovo, scarta l'$(N+1)$-esimo.

### Il limite inferiore
> [!quote] Teorema (limite inferiore nel caso peggiore, slide p. 43)
> Per distribuzioni arbitrarie dello stream in input, calcolare $\#1(I,N,k)$ richiede $\text{Memory-Space}(N,k)\geq N$.

**Dimostrazione** (slide p. 43).
1. Si supponga di poter usare uno schema di rappresentazione $R(N,k)$ con $|R(N,k)|\leq N-1$ bit.
2. Le finestre di $N$ bit sono $2^N$, le rappresentazioni al più $2^{N-1}$ (nostra aggiunta: è il principio della piccionaia), quindi esistono due finestre diverse $x\neq z$ con la stessa rappresentazione $R$.
3. Senza perdita di generalità differiscono nella posizione $k$ (contando dal bit più recente), e coincidono nei $k-1$ bit più recenti (nostra aggiunta: si prende come $k$ la prima posizione, dalla più recente, in cui differiscono):

$$x=\dots1\,x_{k-1}x_{k-2}\dots x_1,\qquad z=\dots0\,x_{k-1}x_{k-2}\dots x_1.$$

4. Allora $\#1(I,N,k)$ vale per $x$ uno in più che per $z$, ma un algoritmo che ha accesso solo a $R$ non può distinguere $x$ da $z$: su uno dei due sbaglia. $\blacksquare$

Nello scenario big data (p. 44), ad esempio un miliardo di stream con $N$ pari a un miliardo, non ci si può permettere $N$ bit per stream: ci si accontenta di una risposta **approssimata**.

### Una soluzione che non funziona: l'ipotesi di uniformità
Se si assume che lo stream sia uniforme (p. 45), bastano due contatori: $S$, il numero di 1 nella finestra di $N$ bit (spazio $\Theta(\log N)$), e $Z$, il numero di 0 (gratis: $S+Z=N$). Si risponde

$$\#1(I,N,k)\approx k\cdot\frac S{S+Z}.$$

Ma se la distribuzione non è uniforme, o cambia nel tempo, la stima non vale.

DGIM invece (p. 46) funziona per **qualunque** distribuzione dell'input, usa $O(\log^2N)$ bit per stream e dà una risposta approssimata che nel caso peggiore non sbaglia di più del **50%**; l'errore si può ridurre a qualunque costante $>0$ con algoritmi più complicati e proporzionalmente più bit.

### Un primo tentativo: bucket esponenziali
L'algoritmo **Exp-Buckets** (p. 47, non è nel libro) tiene uno sketch (numero di 1 e un puntatore all'inizio) di regioni dello stream di lunghezza **esponenzialmente crescente**, guardando all'indietro (mod $N$), e scarta un bucket piccolo se comincia nello stesso punto di uno più grande. Si ricostruisce $\#1$ sugli ultimi $N$ bit, tranne che non si sa quanti degli 1 del bucket più vecchio, che sporge oltre la finestra (l'**area ignota**), cadono negli ultimi $N$ bit.
- **Pregi** (p. 48): spazio $O(\log^2N)$ bit, cioè $O(\log N)$ bucket da $\log_2N$ bit ciascuno; aggiornamento facile; errore nel caso peggiore non superiore al numero di 1 nell'area ignota.
- **Difetto** (p. 49): finché gli 1 sono distribuiti in modo abbastanza uniforme l'errore dovuto all'area ignota è piccolo, ma potrebbero stare **tutti** nell'area ignota: in quel caso l'errore relativo non è limitato.

### L'algoritmo DGIM
L'idea chiave (p. 50): invece di riassumere blocchi di **lunghezza** fissata, si riassumono blocchi con un **numero di 1** fissato, che cresce esponenzialmente. Quando nella finestra ci sono pochi 1, i blocchi restano piccoli e l'errore resta piccolo.

**Timestamp** (p. 51): ogni bit ha un timestamp $1,2,\dots$; li si registra mod $N$, così ogni timestamp rilevante occupa $O(\log_2N)$ bit.

> [!quote] Bucket e regole (slide pp. 52-53)
> Un **bucket** è un record $\langle A,B\rangle$ con
> - $A$ = il timestamp della sua **fine** (il bit più recente), $O(\log N)$ bit;
> - $B$ = la **dimensione** del bucket, cioè il numero di 1 fra il suo inizio e la sua fine, $O(\log\log N)$ bit.
>
> Regole:
> 1. la dimensione è sempre una **potenza di 2** (per questo $B$ costa $O(\log\log N)$ bit: basta memorizzare l'esponente, *nostra aggiunta*);
> 2. per ogni dimensione esistono **uno o due** bucket;
> 3. i bucket **non si sovrappongono** nei timestamp;
> 4. i bucket sono **ordinati per dimensione**: i più vecchi non sono più piccoli dei più recenti;
> 5. un bucket scompare quando la sua fine è più di $N$ unità di tempo nel passato.

Le proprietà 2, 3 e 4 vanno mantenute dinamicamente. Nell'esempio di p. 54, da destra (il presente): due bucket di dimensione 1, uno di dimensione 2, due di dimensione 4, due di dimensione 8 e almeno uno di dimensione 16, che sporge in parte oltre la finestra.

Lo spazio (nostra aggiunta, coerente con p. 46): le dimensioni sono potenze di 2 non superiori a $N$, quindi $O(\log N)$ dimensioni, al più due bucket per dimensione, ciascuno di $O(\log N)$ bit: in tutto $O(\log^2N)$ bit.

```pseudo
\begin{algorithm}
\caption{DGIM-Update (arrivo del bit $x$ al tempo $t$)}
\begin{algorithmic}
\If{la fine del bucket più vecchio è anteriore a $t-N$}
	\State elimina il bucket più vecchio
\EndIf
\If{$x = 1$}
	\State crea un bucket di dimensione 1 con fine $t$
	\State $d \gets 1$
	\While{ci sono tre bucket di dimensione $d$}
		\State fondi i due più vecchi in un bucket di dimensione $2d$ \Comment{la fine è quella del più recente dei due}
		\State $d \gets 2d$
	\EndWhile
\EndIf \Comment{se $x = 0$ non serve altro}
\end{algorithmic}
\end{algorithm}
```
(slide pp. 55-56; il commento sulla fine del bucket fuso è *nostra aggiunta*, coerente con la definizione di $A$)

La slide p. 56 chiede quanti passi di fusione servono per bit nel caso peggiore: le fusioni possono propagarsi a cascata attraverso tutte le dimensioni, quindi al più $O(\log N)$ *(nostra aggiunta)*. L'esempio di p. 57 mostra lo stato dei bucket mentre arrivano 1, 1, 0, 1: due bucket di dimensione 1 si fondono in uno di dimensione 2, e la fusione si propaga alle dimensioni successive.

> [!quote] L'output di DGIM (slide p. 58)
> L'approssimazione $Y$ di $\#1(I,N,k)$ si calcola così:
> 1. si sommano le dimensioni di tutti i bucket vivi con fine entro gli ultimi $k$ bit, tranne il più vecchio;
> 2. si aggiunge **metà** della dimensione del più vecchio di essi.
>
> Non si sa quanti 1 del bucket più vecchio cadano ancora nella sotto-finestra di $k$ bit (esempio a p. 59).

### L'errore di DGIM
> [!quote] Teorema (slide p. 60)
> Nel caso peggiore il rapporto di approssimazione di DGIM per $\#1(I,N,k)$ è al più $1{,}5$.

**Dimostrazione** (slide p. 60). Si assume che (i) il bucket più vecchio abbia dimensione $2^r$ e (ii) $\#1(I,N,k)<Y$.
1. DGIM assume che metà dei suoi 1, cioè $2^{r-1}$, cadano nella sotto-finestra, quindi

$$Y=\sum_{j=0}^{r-1}a_j2^j+\frac12\cdot2^r=\Sigma+2^{r-1},\qquad a_j\in\{1,2\},$$

dove $\Sigma=\sum_{j=0}^{r-1}a_j2^j$ è la somma dei bucket più recenti.
2. Nel caso peggiore $\#1(I,N,k)\geq\Sigma+1$: del bucket più vecchio è nella sotto-finestra almeno l'ultimo bit, che è un 1 (nostra aggiunta: la fine di un bucket è sempre un 1).
3. Quindi

$$\frac Y{\#1(I,N,k)}\leq\frac{\Sigma+2^{r-1}}{\Sigma+1}.\qquad(*)$$

4. C'è almeno un bucket di ciascuna dimensione minore di $2^r$, quindi $\Sigma\geq1+2+\dots+2^{r-1}=2^r-1$.
5. Da $(*)$: $\frac{\Sigma+2^{r-1}}{\Sigma+1}\leq1+\frac{2^{r-1}}{\Sigma+1}\leq1+\frac{2^{r-1}}{2^r}=1+0{,}5$ (la slide scrive $\frac\Sigma\Sigma+\frac{2^{r-1}}{2^r-1}\approx1+0{,}5$; il passaggio con $\Sigma+1\geq2^r$ è *nostra aggiunta*).
6. Il caso $\#1(I,N,k)>Y$ è simile. $\blacksquare$

### Ripasso del 22/12
Lezione 22 (22/12/2026), lezione di riepilogo su argomenti proposti dagli studenti, seconda parte: il docente ripercorre DGIM dal problema alla dimostrazione dell'errore. Cosa aggiunge a quanto sopra:
- **$N$ e $k$ hanno ruoli diversi**: $N$ è fissato **prima** che parta lo stream, e la struttura dati si progetta su $N$; $k$ arriva con la **query**, durante l'esecuzione, e può cambiare ogni volta.
- **Perché i bucket di lunghezza fissata falliscono**: se $k$ cade dentro un blocco, si sa solo il totale dei suoi 1. Un **avversario** può metterli tutti da una parte o tutti dall'altra di $k$, e l'errore relativo non è controllabile né contandoli tutti né contandone zero. Con DGIM, per arrivare a un blocco grande bisogna aver già visto molti 1 **più recenti**, che sono contati esattamente: l'errore sull'ultimo blocco è piccolo rispetto a loro.
- **Aggiornamento**: se arriva 0 non si fa nulla; se arriva 1 si crea un bucket da 1, e con tre bucket della stessa dimensione si fondono i due più vecchi, risalendo a cascata (come i ribilanciamenti in un AVL). Le dimensioni sono in numero logaritmico, quindi il tempo di aggiornamento nel caso peggiore è $O(\log N)$.
- **Dove si sbaglia**: solo sull'ultimo bucket, quello che $k$ taglia. Se $k$ cade tra due bucket il conteggio dei precedenti è esatto.

> [!info] Il caso peggiore nella dimostrazione
> Il rapporto $\frac{\Sigma+2^{r-1}}{\Sigma+1}$ tende a 1 quando $\Sigma$ cresce, perché $\Sigma$ compare sopra e sotto. Il caso peggiore è quindi il $\Sigma$ più **piccolo** possibile, cioè tutti gli $a_j=1$: la serie geometrica $\Sigma=\sum_{j=0}^{r-1}2^j=2^r-1$. Da qui
>
> $$\frac{\Sigma+2^{r-1}}{\Sigma+1}\leq1+\frac{2^{r-1}}{\Sigma+1}\leq1+\frac{2^{r-1}}{2^r}=1{,}5$$
>
> A voce il docente usa $\Sigma\geq2^r-1$ in modo approssimato ("più o meno 0,5"): tenendo il $+1$ al denominatore il conto è esatto. Il numero vero di 1 è almeno $\Sigma+1$ perché l'ultimo bucket, per essere considerato, ne ha almeno uno nella finestra.

### Ridurre l'errore e sommare interi
**Ridurre l'errore** (p. 61, informale): invece di 1 o 2 bucket per dimensione se ne ammettono $b-1$ o $b$ ($b>2$), tranne per la dimensione massima, di cui se ne possono avere fra 1 e $r$. L'errore diventa $O(1/r)$: scegliendo $r$ si bilanciano spazio ed errore.

**Somme di interi** (pp. 62-63). Se lo stream è di interi positivi e si vuole la somma degli ultimi $k$ (ad esempio il prezzo medio delle ultime $k$ vendite):
1. se ogni intero ha al più $m$ bit, si tratta ciascun bit come uno stream separato, si stima con DGIM il numero $c_i$ di 1 dell'$i$-esimo bit e si restituisce $\sum_{i=0}^{m-1}c_i2^i$;
2. oppure si usano bucket che tengono **somme parziali**: la somma in un bucket di dimensione $b$ è al più $2b$ (salvo un bucket con un solo intero).

Riepilogo del deck (p. 64): campione di proporzione fissa (cresce con lo stream), campione di dimensione fissa (reservoir sampling), conteggio degli 1 negli ultimi $k$ bit di una finestra di $N$ (DGIM), con l'estensione alle somme di interi.

> [!question] Domanda tipica d'esame
> Dimostra che contare esattamente gli 1 negli ultimi $k$ bit di una finestra di $N$ richiede $N$ bit. Descrivi DGIM (bucket, regole, aggiornamento, output) e dimostra che l'errore relativo è al più del 50% con spazio $O(\log^2N)$.

### Il problema del filtraggio
Secondo la registrazione della lezione 15, la lezione 14 si è chiusa con l'introduzione del **filtraggio** di uno stream (slide ch04_2_ABD_Andy_SLIDES, pp. 2-7: il programma del nuovo deck, cioè Bloom filter, Flajolet-Martin e AMS, il problema, gli esempi e la prima soluzione con un vettore di bit e una funzione hash). L'argomento è stato ripreso da capo nella lezione 15: vedi [05 - Data stream > Il problema del filtraggio](#Il%20problema%20del%20filtraggio).

### Prossimi passi
Nella lezione 15 si completa il filtraggio con il **Bloom filter** e si passa alla stima della frequenza di un elemento: [05 - Data stream > Bloom filter e stima delle frequenze](#Bloom%20filter%20e%20stima%20delle%20frequenze).
## Bloom filter e stima delle frequenze
Lezione 15 (24/11/2026), slide ch04-streams2_Andy_8_12_25 ("Further Tasks on Data Streams", adattamento di A. Clementi delle slide di mmds.org), pp. 12-24 (Bloom filter) e poi, "tornando indietro" al task 1, pp. 3-9 (campionamento e definizione del Count-Min), e note di Prezza (PREZZA_NOTES_V14_2025), sezione 5.3, pp. 90-92 (numeri di pagina del PDF; nelle slide ch04-streams2 il numero stampato coincide con quello del PDF fino alla p. 33, nelle note di Prezza è di uno più basso). Le stesse slide sul Bloom filter sono nel vecchio deck ch04_2_ABD_Andy_SLIDES alle pp. 3-15 (p. $k$ del vecchio deck = p. $k+9$ del nuovo), che però non contiene la parte sulle frequenze: dopo una digressione sulle dimostrazioni verificabili e l'uso dell'IA nella ricerca, si completa il **filtraggio** di uno stream con il **Bloom filter** (una funzione hash, poi $k$ funzioni hash in AND, scelta ottima di $k$), poi si passa alla **stima della frequenza** di un elemento: lo stimatore basato sul **campionamento** con rimpiazzo (non distorto, concentrazione con Chernoff additivo, dimensionamento $q=\Theta(\varepsilon^{-2}\log(1/\delta))$) e la definizione del **Count-Min sketch**, la cui analisi è rimandata a giovedì.

> [!info] Le lezioni precedenti
> Questa lezione si appoggia alle lezioni 12 (12/11), 13 (17/11) e 14 (19/11), senza registrazione e ricostruite dalle slide sulla base del diario del docente: [reservoir sampling](#Analisi%20del%20reservoir%20sampling), [triangoli](#Conteggio%20dei%20triangoli%20in%20uno%20stream%20di%20archi%20%28TRI%C3%88ST-BASE%29), [DGIM e introduzione al filtraggio](#Finestre%20scorrevoli%20e%20algoritmo%20DGIM). Il problema del filtraggio, introdotto il 19/11 con il *First-Cut Algorithm*, a lezione è stato ripreso da capo (vedi sotto).

### Digressione: dimostrazioni verificabili e IA
La registrazione comincia a digressione già avviata. Il docente sostiene che, con la diffusione degli strumenti di IA nella ricerca matematica, un risultato non dovrebbe poter essere **enunciato** finché non si ha in mano una dimostrazione **efficientemente verificabile**, e in particolare **umanamente** verificabile.
- **Lean** (un assistente di dimostrazione) verifica che una prova dimostra un certo enunciato *formalizzato*, ma non garantisce che gli enunciati formalizzati, lemma per lemma su centinaia di pagine, siano quelli che si intendeva dimostrare. Nel caso di una recente prova legata a **Navier-Stokes**, verificandola si è visto che alcuni lemmi formalizzati non erano quelli dichiarati: non che la prova fosse falsa, ma non si sa esattamente che cosa dimostri.
- Secondo il docente, chi afferma di aver dimostrato un grande risultato (l'esempio è l'ipotesi di Riemann, con un recente annuncio italiano in cui sono state trovate falle) deve sobbarcarsi il lavoro, anche un anno e mezzo, di riscrivere la prova in forma comprensibile, saperla spiegare, eliminare le parti inutili; una prova non verificabile umanamente non andrebbe pubblicata né riconosciuta.
- La sua esperienza (da settembre, con la versione a pagamento di ChatGPT): chiedere la dimostrazione intera (una trentina di pagine) non è il modo giusto; funziona invece un uso **interattivo**, da "copilota": lo schema della prova e i lemmi fondamentali li decidono i ricercatori, e all'IA si chiedono i singoli passaggi (circa 25 query mirate). Così hanno scritto in una settimana una prova di un limite inferiore che avrebbe richiesto mesi di calcoli (parametri, disuguaglianze, il Chernoff giusto), e sono in grado di raccontarla per intero, sapendo dove l'IA ha ottimizzato.
- Nelle conferenze teoriche (algoritmi, complessità, calcolo distribuito) le sottomissioni sono passate da 300-400 a circa **20.000**, a fronte di comitati di 10-12 persone con 3-4 mesi di tempo: la revisione finisce delegata all'IA, e secondo il docente il sistema dovrà cambiare.

### Il problema del filtraggio
Ripresa dalla lezione precedente (slide pp. 13-14). Gli elementi dello stream sono **tuple** $x=\langle\mathrm{key}_1,\dots,\mathrm{key}_k\rangle$; per semplicità si filtra sulla prima chiave. Sia $U$ l'universo dei valori possibili di $\mathrm{key}_1$ (enorme) e $S\subseteq U$ un sottoinsieme di **valori buoni**.

> [!quote] Problema (filtraggio di uno stream, slide p. 13)
> Dato $S\subseteq U$, per ogni elemento $x$ dello stream decidere se $\mathrm{key}_1(x)\in S$, cioè separare le tuple con chiave in $S$ da quelle con chiave fuori da $S$.

> [!example] Applicazioni (slide p. 14)
> - **Filtro antispam**: $U$ sono tutti gli indirizzi (IP o email), $S$ un miliardo di indirizzi buoni; un server di posta fa passare solo i messaggi il cui mittente è in $S$.
> - Sistemi **publish-subscribe**: arrivano molti messaggi (notizie) e ogni utente è interessato solo ad alcune parole chiave; per ogni messaggio va deciso se corrisponde agli interessi dell'utente.

La **soluzione banale**: memorizzare tutto $S$ in una tabella hash e, per ogni tupla, calcolare l'hash della chiave e cercarla nella lista di trabocco. Ma gli indirizzi sono grandi, la memoria per tutto $S$ può non esserci (le slide aggiungono che si possono avere milioni di filtri sullo stesso stream) e la struttura è difficile da gestire dinamicamente.

### Bloom filter con una funzione hash
L'idea: la tabella non contiene liste di trabocco con gli elementi di $S$, ma è un **vettore di bit**.

> [!quote] Algoritmo (filtro con una funzione hash, slide p. 15)
> **Fase 1, preprocessing** (prima di leggere lo stream, conoscendo solo l'insieme statico $S$):
> - si crea un array $B[1..n]$ di $n$ bit, tutti a 0;
> - si sceglie una funzione hash $h:U\to[n]$ da una [famiglia universale](04%20-%20Funzioni%20hash%20universali.md#Famiglie%20universali);
> - per ogni $s\in S$ si pone $B[h(s)]=1$.
>
> **Fase 2, online**: arriva $x=\langle x_1,\dots,x_k\rangle$; si calcola $h(x_1)$ e si accetta $x$ se e solo se $B[h(x_1)]=1$.

```pseudo
\begin{algorithm}
\caption{Filtro-1Hash($S$, stream)}
\begin{algorithmic}
\State $B[1..n] \gets 0$
\State scegli $h$ uniformemente in una famiglia universale $U \to [n]$ \Comment{fissata una volta per tutte}
\For{\textbf{each} $s \in S$}
	\State $B[h(s)] \gets 1$
\EndFor
\For{\textbf{each} $x = \langle x_1,\dots,x_k\rangle$ dello stream}
	\If{$B[h(x_1)] = 1$}
		\State accetta $x$ \Comment{forse $x_1 \in S$}
	\Else
		\State scarta $x$ \Comment{certamente $x_1 \notin S$}
	\EndIf
\EndFor
\end{algorithmic}
\end{algorithm}
```

Alla fine del preprocessing di $S$ resta solo un'informazione: $B[i]=1$ se e solo se esiste $s\in S$ con $h(s)=i$. La funzione hash universale minimizza le collisioni ma non le elimina: più elementi di $S$ possono finire sullo stesso bit.

> [!quote] Teorema (nessun falso negativo, slide p. 17)
> Se $x_1\in S$, il filtro accetta $x$ con probabilità 1.

**Dimostrazione.**
1. Nel preprocessing, poiché $x_1\in S$, si è posto $B[h(x_1)]=1$.
2. La funzione $h$ è scelta a caso una sola volta e poi resta **fissata**: nella fase online il calcolo di $h(x_1)$ è deterministico e dà lo stesso indice del preprocessing (calcolando 100.000 volte l'hash dello stesso elemento si finisce sempre sullo stesso bit).
3. Quindi la fase online legge $B[h(x_1)]=1$ e accetta. $\blacksquare$

Il docente sottolinea che è una proprietà importante: in molte applicazioni non si vogliono buttare via elementi buoni. Ci sono invece **falsi positivi**: arriva $y\notin S$ e $h(y)$ coincide con $h(s)$ per qualche $s\in S$; ogni collisione tra un elemento non buono e uno buono è un potenziale falso positivo (slide p. 16: l'elemento "potrebbe essere in $S$").

#### Analisi dei falsi positivi
Siano $|S|=m$ e $|B|=n$ (slide p. 17: ad esempio $m=10^9$ indirizzi e $n=8\cdot10^9$ bit, cioè 1 GB). Prima stima grossolana: per la proprietà di universalità, per ogni $x\neq y$, $\Pr_h[h(x)=h(y)]\leq\frac1n$; il carico atteso di ogni bit è $\frac mn$, e circa una frazione $\frac mn=\frac18$ dei bit è a 1. Un elemento fuori da $S$ finisce su un bit a 1 con probabilità circa $\frac mn$: questa è la probabilità di falso positivo. In realtà è **meno** di $\frac18$, perché più indirizzi possono finire sullo stesso bit.

> [!warning] "Carico massimo"
> A lezione si è parlato di "valore atteso del carico massimo" pari a $\frac mn$: quello che vale è che il carico atteso di **ciascun** bit è $\frac mn$. Il carico massimo è un'altra cosa (vedi [02 - Algoritmi randomizzati e probabilità > Bilanciamento del carico](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Bilanciamento%20del%20carico)). Per la stima dei falsi positivi serve solo il primo.

Analisi più accurata (slide pp. 18-20), con il modello **palline nei contenitori**:
- **Osservazione**: per un elemento $u\notin S$, la probabilità di colpire un bit a 1 è esattamente la **frazione di bit a 1** in $B$. Basta quindi contare quanti bit sono a 1.
- I contenitori sono i bit $0,\dots,n-1$; le palline sono i valori hash $h(s)$ degli $m$ elementi di $S$; ogni pallina colpisce un dato contenitore con probabilità $\frac1n$ (proprietà della funzione hash), e i lanci sono trattati come indipendenti.

1. Fissato un bit, un lancio **non** lo colpisce con probabilità $1-\frac1n$.
2. Con $m$ lanci indipendenti, il bit resta a 0 con probabilità $\left(1-\frac1n\right)^m$.
3. L'evento complementare, almeno una pallina sul bit, ha probabilità

$$\Pr[\mathrm{Err}]=1-\left(1-\frac1n\right)^m\simeq1-e^{-m/n}$$

usando l'approssimazione $(1-x)\simeq e^{-x}$ per $x$ piccolo.
4. Se $m\ll n$, dallo sviluppo di Taylor $e^{-x}\simeq1-x$ si ha $1-e^{-m/n}\simeq\frac mn$, che ritrova la stima grossolana.

> [!example] Esempio (slide p. 20)
> Con $m=10^9$ e $n=8\cdot10^9$: frazione di bit a 1, e quindi probabilità di falso positivo, $1-e^{-1/8}\approx0{,}1175$, contro la stima grossolana $\frac18=0{,}125$. Le due stime sono vicine.

Il limite di questa struttura: la probabilità di falso positivo si può ridurre solo **aumentando linearmente** la dimensione $n$ della tabella.

### Bloom filter con $k$ funzioni hash
L'idea è **parallelizzare**: usare più funzioni hash indipendenti e combinarle con un **AND** logico, come nella [struttura AND/OR del locality-sensitive hashing](03%20-%20Ricerca%20di%20oggetti%20simili.md#La%20tecnica%20delle%20bande).

> [!quote] Algoritmo (Bloom filter, slide p. 21)
> Siano $|S|=m$, $|B|=n$, e $h_1,\dots,h_k$ funzioni hash scelte **indipendentemente** dalla stessa famiglia universale ($\Pr[h_i(x)=h_i(y)]\leq\frac1n$ per $x\neq y$). Si usa **un solo** array $B$.
> - **Preprocessing**: $B$ tutto a 0; per ogni $s\in S$ e ogni $i=1,\dots,k$ si pone $B[h_i(s)]=1$.
> - **Online**: arriva un elemento di chiave $x$; se $B[h_i(x)]=1$ per **tutti** gli $i=1,\dots,k$ si dichiara $x\in S$ e lo si accetta, altrimenti lo si scarta.

```pseudo
\begin{algorithm}
\caption{Bloom-Filter($S$, $k$, stream)}
\begin{algorithmic}
\State $B[1..n] \gets 0$
\State scegli $h_1,\dots,h_k$ indipendenti e uniformi in una famiglia universale $U \to [n]$
\For{\textbf{each} $s \in S$}
	\For{$i \gets 1$ \textbf{to} $k$}
		\State $B[h_i(s)] \gets 1$
	\EndFor
\EndFor
\For{\textbf{each} chiave $x$ dello stream}
	\If{$B[h_i(x)] = 1$ \textbf{for all} $i = 1,\dots,k$}
		\State accetta $x$
	\Else
		\State scarta $x$ \Comment{basta un solo bit a 0}
	\EndIf
\EndFor
\end{algorithmic}
\end{algorithm}
```

Due effetti opposti:
- nel preprocessing si mettono **più 1**: per ogni elemento di $S$ fino a $k$ bit (non esattamente $k$, perché ad esempio $h_2(s)$ e $h_3(s)$ possono coincidere). Da solo questo **peggiora** le cose, come un OR: aumenta la probabilità che un elemento fuori da $S$ colpisca un 1;
- ma la condizione di accettazione è molto più **restrittiva**: non basta che $h_3(x)$ finisca su un 1, devono finirci $h_1(x),\dots,h_k(x)$ tutte. Basta un solo bit a 0 per scartare.

> [!quote] Proposizione (ancora nessun falso negativo)
> Se la chiave $x$ è in $S$, il Bloom filter la accetta con probabilità 1.

**Dimostrazione.** Nel preprocessing si sono messi a 1 tutti i bit $B[h_1(x)],\dots,B[h_k(x)]$. Le funzioni $h_1,\dots,h_k$ nella fase online sono le stesse del preprocessing, quindi i $k$ indici calcolati sono gli stessi e tutti i bit letti valgono 1: la condizione dell'AND è soddisfatta. $\blacksquare$

#### Probabilità di falso positivo
Oltre a $m$ e $n$ c'è un parametro in più, $k$ (slide p. 22).
1. Per ogni elemento di $S$ si lanciano $k$ palline: in tutto $k\cdot m$ palline su $n$ contenitori. Ripetendo il conto di prima con $km$ al posto di $m$, la frazione di bit a 1 è

$$1-e^{-km/n}\simeq\frac{km}n$$

2. Un elemento $x\notin S$ passa il test se **tutti** i suoi $k$ lanci, che sono **indipendenti** (le $h_i$ sono mutuamente indipendenti), trovano un 1. Quindi

$$\Pr[\text{falso positivo}]=\left(1-e^{-km/n}\right)^k$$

Il docente evidenzia i due ruoli di $k$: quello nell'esponente interno (più palline) fa **crescere** la probabilità, quello nell'esponente esterno (l'AND su $k$ prove indipendenti) la fa **diminuire**. Con $m$ e $n$ fissati (pensati come costanti), $k$ è la "manopola": la funzione non è monotona in $k$, quindi non basta prendere $k$ il più grande possibile né $k=1$. Ha un **minimo**, che si trova studiando la derivata:

$$k^*=\frac nm\ln2$$

*(Nostra aggiunta: un modo rapido di vederlo.)* Posto $p=e^{-km/n}$, cioè $k=-\frac nm\ln p$, si ha $\ln\left(1-e^{-km/n}\right)^k=-\frac nm\ln p\,\ln(1-p)$: l'espressione è simmetrica in $p\leftrightarrow1-p$ ed è minima per $p=\frac12$, cioè $e^{-km/n}=\frac12$, $k=\frac nm\ln2$. In quel punto metà dei bit è a 1 e la probabilità di falso positivo vale $\left(\frac12\right)^{k^*}$.

> [!example] Esempio (slide p. 23)
> Con $m=10^9$ e $n=8\cdot10^9$:
> - $k=1$: $1-e^{-1/8}\approx0{,}1175$;
> - $k=2$: $\left(1-e^{-1/4}\right)^2\approx0{,}049$;
> - ottimo: $k^*=8\ln2\approx5{,}54\approx6$;
> - $k=6$: $\left(1-e^{-6/8}\right)^6\approx0{,}0216$.
>
> Nel grafico della slide la probabilità decresce fino a $k=6$ e poi, quando gli 1 nella tabella diventano troppi, risale (circa $0{,}18$ a $k=20$). Passando da una a sei funzioni hash si scende da circa $0{,}11$ a circa $0{,}02$, un fattore circa 5.

> [!warning] Refuso nella slide p. 23
> La slide (uguale nel vecchio deck ch04_2, p. 14) scrive "Error at $k=6$: $(1-e^{-1/6})^2=0{,}0235$". La formula giusta è $\left(1-e^{-6/8}\right)^6\approx0{,}0216$ (nostro calcolo; anche il valore per $k=2$ viene $0{,}0489$ invece di $0{,}0493$). L'ordine di grandezza, circa $0{,}02$, è quello detto a lezione.

#### Spazio e varianti
Il $k$ ottimo dipende solo dal rapporto $\frac nm$, che normalmente si tiene **costante**: si vuole una struttura **lineare** nel numero $m$ di valori buoni, quindi $k$ è una costante (6 nell'esempio). Le strutture del corso possono essere al più $O(n\,\mathrm{polylog})$; qui basta una struttura lineare, e le funzioni hash universali si scelgono e si calcolano efficientemente, quindi tutta la struttura è molto efficiente. I Bloom filter sono ancora usati in moltissime applicazioni.

> [!info] Conclusioni delle slide (p. 24)
> - Niente falsi negativi e memoria limitata: ottimi come **preprocessing** prima di controlli più costosi.
> - Adatti all'implementazione **hardware**: il calcolo delle $k$ funzioni hash si parallelizza.
> - **Una** tabella grande o **$k$** tabelle piccole (una per funzione hash, di $n/k$ bit ciascuna)? È "lo stesso": $\left(1-e^{-km/n}\right)^k$ contro $\left(1-e^{-m/(n/k)}\right)^k$, e conta come spazio la somma delle tabelle; ma una sola tabella è più semplice. Il docente ha citato questa variante a voce.

> [!info] Nelle note di Prezza (pp. 56-59)
> La sezione 3.1 tratta i Bloom filter (Burton H. Bloom, 1970) nella variante *partitioned*, con spazio $\Theta(m\log(1/\delta))$ bit per probabilità di falso positivo $\delta$ e un esempio numerico con URL malevoli; la 3.2 i *counting* Bloom filter, che supportano le cancellazioni. Non visti a lezione.

> [!question] Domanda tipica d'esame
> Descrivi il Bloom filter con $k$ funzioni hash. Dimostra che non ci sono falsi negativi, ricava la probabilità di falso positivo $\left(1-e^{-km/n}\right)^k$ e spiega perché esiste un $k$ ottimo.
>
> *Traccia (esempio nostro).* $n=8$ bit, $k=2$, $S=\{a,b\}$ con $h_1(a)=1$, $h_2(a)=4$, $h_1(b)=4$, $h_2(b)=7$. Dopo il preprocessing $B=0\,1\,0\,0\,1\,0\,0\,1$ (bit $0,\dots,7$; a 1 i bit 1, 4, 7; il 4 è condiviso).
> - Arriva $a$: bit 1 e 4 a 1, accettato (corretto).
> - Arriva $c\notin S$ con $h_1(c)=7$, $h_2(c)=1$: entrambi a 1, accettato: **falso positivo**.
> - Arriva $d\notin S$ con $h_1(d)=4$, $h_2(d)=2$: il bit 2 è a 0, scartato. Con una sola funzione ($h_1$) $d$ sarebbe passato.
>
> Nella risposta: $km$ palline su $n$ contenitori, frazione di 1 pari a $1-e^{-km/n}$, AND su $k$ prove indipendenti, i due ruoli opposti di $k$, $k^*=\frac nm\ln2$.

### Stima della frequenza di un elemento
Si torna alle query sugli stream (le slide, ch04-streams1_Andy_11_26 p. 7, elencano tra i compiti la ricerca degli elementi frequenti). A lezione: "slides, ritorniamo indietro, qui adesso stiamo al task 1": nel deck ch04-streams2 l'indice (p. 2) elenca quattro task, (1) stima delle frequenze con campionamento e Count-Min, (2) filtraggio con i Bloom filter, (3) elementi distinti con Flajolet-Martin, (4) momenti con AMS, e la parte sulle frequenze (pp. 3-11, titolo "Sketches for Computing Item Frequencies") viene **prima** di quella sul filtraggio (pp. 12-24), che a lezione è stata fatta per prima. Lo stream è una sequenza di interi $x_1,x_2,\dots,x_m$ in un intervallo finito $[1,n]$, **con ripetizioni**. Non è una semplificazione: ogni elemento può essere una transazione, e il valore il codice dell'articolo venduto, il numero di un cliente, l'indirizzo del mittente di una email; tutto ciò che è digitale si mette in corrispondenza biunivoca con i naturali, cioè con etichette da 1 a $n$. Lo scopo è fare **statistiche** sullo stream.

Due query tipiche:
- il numero di elementi **distinti** visti fino al tempo $t$ (se sono arrivati $1,1,1,7,7,9,\dots$ gli elementi sono $t$, ma i distinti magari 6): sarà l'algoritmo di **Flajolet-Martin**, più avanti;
- la **frequenza** di un dato elemento, la prima che si studia: quante volte è stato comprato il prodotto 56, quante email ha mandato un certo indirizzo.

> [!quote] Problema (stima della frequenza, slide p. 4, Prezza p. 91)
> Stream $x_1,\dots,x_m$ con $x_i\in[1,n]$. Per $y\in[1,n]$ la **frequenza** di $y$ è
>
> $$f_y=\big|\{i:x_i=y\}\big|$$
>
> Data una query $y$, stimare $f_y$ con memoria molto più piccola di $n$ e di $m$.

L'**algoritmo banale** mantiene un contatore per ogni possibile valore e fa $+1$ a ogni arrivo: risponde esattamente, ma serve un vettore proporzionale a tutto l'universo.

*(Dalle note, Prezza p. 91.)* Le note inquadrano il problema nella stima di funzioni del vettore delle frequenze $(f_1,\dots,f_n)$, come i **momenti** $F_k=\sum_yf_y^k$: $F_0$ è il numero di elementi distinti, $F_1=m$ la lunghezza dello stream, $F_2$ il *surprise number*.

#### L'idea del campionamento
Il docente richiama il principio già usato per la stima del numero di triangoli: per contare gli 1 in una sequenza di bit si può contarli tutti, oppure **campionare** posizioni casuali e fare la statistica sul campione. Se in un campione di 10 bit la frazione di 1 è $\frac16$, su 100 bit ci si aspetta quella frazione moltiplicata per il fattore $\frac{100}{10}$: un campione piccolo ma rappresentativo basta, perché le posizioni sono scelte uniformemente.

> [!quote] Algoritmo (stima della frequenza per campionamento, *S-ALG*, slide p. 4, Prezza p. 91)
> Versione **statica**: lo stream è arrivato fino a $m$, e $m$ è noto.
> - Si scelgono $q$ posizioni $j_1,\dots,j_q$ **indipendenti e uniformi** in $[1,m]$, **con rimpiazzo**.
> - Lo **sketch** sono i valori $x_{j_1},\dots,x_{j_q}$.
> - Alla query $y$ si risponde
>
> $$\tilde f_y=\frac mq\sum_{k=1}^q\mathbb 1[x_{j_k}=y]$$
>
> cioè il numero di occorrenze di $y$ nel campione, moltiplicato per il fattore di normalizzazione $\frac mq$.

> [!info] Dalle slide (p. 4)
> Il titolo della slide rimanda esplicitamente a "Prezza Notes: 5.3". Notazione delle slide: $f(y)$ per $f_y$ e $F(y)$ per $\tilde f_y$; gli indici sono campionati "i.u.a.r." (indipendenti, uniformi a caso), senza dire esplicitamente "con rimpiazzo" (lo ha detto il docente a voce). Si assume $m$ noto, "se no si applica il **reservoir sampling**", introdotto "per fare campionamento a dimensione fissa sullo stream".

```pseudo
\begin{algorithm}
\caption{Freq-Sampling($x_1,\dots,x_m$, $q$, $y$)}
\begin{algorithmic}
\For{$k \gets 1$ \textbf{to} $q$}
	\State scegli $j_k$ uniformemente in $[1,m]$ \Comment{indipendente dalle altre, con rimpiazzo}
	\State $x'_k \gets x_{j_k}$
\EndFor
\State $c \gets |\{k : x'_k = y\}|$ \Comment{alla query $y$}
\State \Return $\frac{m}{q}\cdot c$
\end{algorithmic}
\end{algorithm}
```

**Con rimpiazzo** (il docente lo spiega con un'urna di biglietti numerati da 1 a $m$): si estrae un biglietto, si legge il numero e lo si **rimette** nell'urna; l'estrazione successiva è completamente indipendente dalla precedente. Senza rimpiazzo la distribuzione di ogni estrazione dipenderebbe dalle precedenti e gli indici non sarebbero indipendenti. Se lo stesso indice esce due volte, quel valore viene contato due volte.

Esempi di normalizzazione: con $q=1$ si moltiplica il conteggio per $m$; con $q=100$ per $\frac m{100}$.

I $j_k$ sono variabili aleatorie, quindi anche $x_{j_k}$, l'indicatrice $\mathbb 1[x_{j_k}=y]$, la somma delle indicatrici e $\tilde f_y$ (un fattore deterministico per una variabile aleatoria) sono variabili aleatorie. Invece $y$ è fissato, e $f_y$ è **incognito ma fissato**: una volta arrivato lo stream fino a $m$ è tutto determinato, e l'unica casualità è nella scelta degli indici.

#### Lo stimatore non è distorto
> [!quote] Lemma (Lemma 1, slide p. 5)
> Per ogni $y$ fissato e ogni $k=1,\dots,q$:
>
> $$\mathbb E\big[\mathbb 1[x_{j_k}=y]\big]=\frac{f_y}m$$

**Dimostrazione.**
1. L'indicatrice è binaria, quindi il suo valore atteso è la probabilità che valga 1, cioè $\Pr[x_{j_k}=y]$.
2. $j_k$ è uniforme sulle $m$ posizioni, e le posizioni che contengono $y$ sono esattamente $f_y$.
3. Casi favorevoli su casi possibili: $\Pr[x_{j_k}=y]=\frac{f_y}m$. $\blacksquare$

(Ad esempio, se $y$ compare in 3 posizioni, la probabilità è $\frac3m$.)

> [!quote] Teorema (stimatore non distorto, Lemma 2, slide p. 5)
>
> $$\mathbb E\big[\tilde f_y\big]=f_y$$

**Dimostrazione.**
1. Per la linearità del valore atteso e il lemma, poiché le $j_k$ sono identicamente distribuite:

$$\mathbb E\left[\sum_{k=1}^q\mathbb 1[x_{j_k}=y]\right]=\sum_{k=1}^q\frac{f_y}m=\frac qm\,f_y$$

2. Lo stimatore è questa somma moltiplicata per la costante $\frac mq$:

$$\mathbb E\big[\tilde f_y\big]=\frac mq\cdot\frac qm\,f_y=f_y\qquad\blacksquare$$

Come per il [min-hashing](03%20-%20Ricerca%20di%20oggetti%20simili.md#Uno%20stimatore%20non%20distorto), essere non distorto **non basta**: il teorema vale per ogni $q$, anche $q=1$. Con una sola posizione la stima è $m$ oppure 0: in media è corretta, ma come stima è terribile, con varianza enorme. Il ruolo di $q$ è **ridurre la varianza**, cioè aumentare la confidenza nella stima; poiché gli indici sono indipendenti, ci si aspetta una concentrazione molto alta, data da **Chernoff**.

#### Concentrazione con Chernoff
Si vuole limitare la probabilità che la stima si discosti dal vero valore di più di $\varepsilon m$ (slide p. 6): $\varepsilon$ è il parametro di qualità, e l'errore è **additivo** rispetto alla lunghezza dello stream.

> [!quote] Lemma 2.2.4 (Chernoff-Hoeffding, forma additiva, dalle note di Prezza p. 43)
> Siano $Y_1,\dots,Y_q$ variabili di Bernoulli $\mathrm{Be}(p)$ completamente indipendenti e $Y=\sum_iY_i$. Per ogni $t\geq0$:
>
> $$\Pr\big[|Y-\mathbb E[Y]|\geq t\big]\leq2e^{-t^2/(2q)}$$
>
> (le versioni a una coda sono senza il fattore 2).

È una forma diversa da quella moltiplicativa vista in [02 - Algoritmi randomizzati e probabilità > I bound di Chernoff](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#I%20bound%20di%20Chernoff). Il docente fa notare che $t$ compare **al quadrato** nell'esponente e al denominatore c'è il numero di variabili.

> [!quote] Teorema 5.3.2 (Prezza p. 92)
> Campionando $q=\left\lceil\frac2{\varepsilon^2}\ln\frac2\delta\right\rceil=\Theta\!\left(\frac1{\varepsilon^2}\log\frac1\delta\right)$ posizioni uniformi con rimpiazzo, per ogni $y\in[1,n]$:
>
> $$\Pr\big[|\tilde f_y-f_y|\geq\varepsilon m\big]\leq\delta$$

**Dimostrazione.**
1. Si moltiplicano entrambi i membri della disuguaglianza dentro la probabilità per $\frac qm$:

$$\Pr\big[|\tilde f_y-f_y|\geq\varepsilon m\big]=\Pr\left[\frac qm\big|\tilde f_y-f_y\big|\geq\varepsilon q\right]$$

2. Per definizione $\frac qm\tilde f_y=\sum_k\mathbb 1[x_{j_k}=y]$. Per il teorema precedente $f_y=\mathbb E[\tilde f_y]$, quindi $\frac qm f_y=\mathbb E\left[\sum_k\mathbb 1[x_{j_k}=y]\right]$. I fattori $\frac mq$ e $\frac qm$ si semplificano e la probabilità diventa

$$\Pr\left[\left|\sum_{k=1}^q\mathbb 1[x_{j_k}=y]-\mathbb E\left[\sum_{k=1}^q\mathbb 1[x_{j_k}=y]\right]\right|\geq\varepsilon q\right]$$

3. È la probabilità che una somma di $q$ variabili **binarie** e **indipendenti** (perché il campionamento è con rimpiazzo), identicamente distribuite, si allontani dal suo valore atteso: si applica Chernoff additivo con $t=\varepsilon q$:

$$\leq2e^{-(\varepsilon q)^2/(2q)}=2e^{-\varepsilon^2q/2}$$

($q^2$ al numeratore si semplifica con $q$ al denominatore).
4. Il "cliente" chiede che la probabilità di errore sia al più $\delta$: si impone $2e^{-\varepsilon^2q/2}\leq\delta$ e passando ai logaritmi si ottiene $q\geq\frac2{\varepsilon^2}\ln\frac2\delta$. $\blacksquare$

> [!warning] Costante nella slide p. 6
> La slide fa gli stessi passaggi (1)-(2) e arriva allo stesso bound $2\exp(-\varepsilon^2q/2)$, ma poi scrive "serve $q>\varepsilon^{-2}\log(2/\delta)$" e, nel teorema, spazio e tempo $O(\varepsilon^{-2}\log(2/\delta))$: imponendo $2e^{-\varepsilon^2q/2}<\delta$ si ottiene invece $q>\frac2{\varepsilon^2}\ln\frac2\delta$, con il fattore 2 delle note di Prezza *(nostro calcolo)*. Asintoticamente non cambia nulla, $q=\Theta(\varepsilon^{-2}\log(1/\delta))$, che è quanto detto a lezione ("1 su epsilon quadro per log di 1 su delta"). Il teorema della slide dice anche che S-ALG restituisce uno stimatore **non distorto** $F(y)$ con $|F(y)-f(y)|<\varepsilon m$ con probabilità almeno $1-\delta$, per ogni stream e ogni $y$.

Due parametri con ruoli molto diversi:
- $\varepsilon$ è l'**approssimazione**, quanto la stima può distare dal valore reale: si paga l'**inverso del quadrato**. Per $\varepsilon=\frac1{100}$ si paga un fattore $100^2$.
- $\delta$ è la **confidenza**, la probabilità con cui l'approssimazione deve valere (ad esempio un'approssimazione del 50% garantita con probabilità 0,9): si paga solo $\log\frac1\delta$. Anche chiedendo alta probabilità rispetto alla lunghezza dello stream, $\delta=\frac1m$, la dimensione cresce solo come $\log m$.

In sintesi: una stima molto vicina al valore esatto costa moltissimo, una confidenza molto alta costa poco.

*(Nostra aggiunta.)* Lo sketch occupa $q$ valori di $\log n$ bit ciascuno, cioè $O\!\left(\frac1{\varepsilon^2}\log\frac1\delta\log n\right)$ bit, contro gli $n$ contatori dell'algoritmo banale.

> [!info] Errore in entrambe le direzioni
> La stima per campionamento può essere sia in **eccesso** sia in **difetto**: non distorta significa che "in media azzecca", ma il singolo valore può essere più alto o più basso di $f_y$ (Prezza p. 92: *double-sided error*; slide p. 7: il "(Reservoir) Sampling Algorithm" è uno stimatore con errore a due lati, *double-size error* nella slide, per *double-sided*: la stima può essere più piccola, uguale o più grande di $f(y)$).

#### Il caso streaming: reservoir sampling
Finora si è assunto di conoscere $m$ e di campionare alla fine: non è un algoritmo online, perché in streaming $m$ non è noto e cresce indefinitamente. Per mantenere a ogni istante un campione uniforme di tutti gli elementi visti si usa il [reservoir sampling](#Reservoir%20sampling), richiamato velocemente: con un campione di dimensione $q$, i primi $q$ elementi entrano tutti; all'arrivo dell'$m$-esimo elemento lo si **tiene** con probabilità $\frac qm$ (altrimenti lo si scarta) e, se lo si tiene, sostituisce un elemento del campione scelto uniformemente. Il campione è uniforme sugli elementi visti, e l'analisi precedente si ripete sul campione mantenuto dal reservoir.

> [!warning] Da verificare
> - A lezione è stato detto "con probabilità $q/m$ lo buttate via": è un lapsus, con probabilità $\frac qm$ il nuovo elemento si **tiene** (slide ch04-streams1_Andy_11_26, p. 36).
> - *(Nostra aggiunta.)* Il reservoir sampling standard produce un campione **senza** rimpiazzo, mentre l'analisi con Chernoff usa l'indipendenza del campionamento **con** rimpiazzo. Le note di Prezza (Remark 5.3.1, p. 91) indicano la variante *reservoir sampling with replacement*; ad esempio si possono mantenere $q$ reservoir indipendenti di dimensione 1. Le slide ch04-streams2 (pp. 4 e 7) rimandano al reservoir sampling senza entrare in questo dettaglio, quindi non risolvono il punto.
> - Il docente osserva che al crescere di $m$, con $q$ fisso, la confidenza cala e bisogna far crescere anche $q$ (ad esempio va bene finché $m$ è dell'ordine di $q^2$). Il Teorema 5.3.2 però non dipende da $m$: con $q$ fisso resta garantito l'errore additivo $\varepsilon m$, che è l'errore **assoluto** a crescere con lo stream. Va chiarito che cosa intendesse.

> [!example] Esempio (nostro)
> Stream di $m=10$ elementi: $3,5,3,7,3,5,1,3,9,3$, con $f_3=5$. Con $q=4$:
> - indici estratti $2,4,4,8$ (il 4 due volte, con rimpiazzo): valori $5,7,7,3$, una occorrenza di 3, stima $\frac{10}4\cdot1=2{,}5$ (in difetto);
> - indici $1,3,5,8$: quattro occorrenze, stima $10$ (in eccesso).
>
> In media la stima è 5, ma con $q$ così piccolo la dispersione è grande.

> [!question] Domanda tipica d'esame
> Descrivi lo stimatore della frequenza basato sul campionamento con rimpiazzo, dimostra che non è distorto e che con $q=\Theta(\varepsilon^{-2}\log(1/\delta))$ campioni si ha $\Pr[|\tilde f_y-f_y|\geq\varepsilon m]\leq\delta$. Perché serve il rimpiazzo? Come si adatta allo streaming?
>
> *Traccia.* Lemma $\mathbb E[\mathbb 1[x_{j_k}=y]]=\frac{f_y}m$, linearità, fattore $\frac mq$; moltiplicare per $\frac qm$, riconoscere una somma di $q$ Bernoulliane indipendenti, Chernoff additivo con $t=\varepsilon q$, ottenere $2e^{-\varepsilon^2q/2}\leq\delta$; costo quadratico in $\frac1\varepsilon$ e logaritmico in $\frac1\delta$; reservoir sampling quando $m$ non è noto.

### Count-Min sketch
Un'altra struttura per lo **stesso problema**, basata sulle funzioni hash universali (ecco perché, dice il docente, ci si è soffermati tanto sulla loro definizione e costruzione). Stream $x_1,\dots,x_m$ su un alfabeto $[1,n]$, query $y$: stimare $f_y$.

> [!quote] Definizione (Count-Min sketch, slide p. 8, Prezza p. 92)
> Due parametri $t$ e $s$. Si scelgono $t$ funzioni hash **indipendenti** da una famiglia universale
>
> $$h_j:[1,n]\to[1,s],\qquad j=1,\dots,t$$
>
> e si mantengono $t$ tabelle di $s$ contatori, cioè una matrice $CM\in\mathbb N^{t\times s}$, inizialmente tutta a 0. $s$ è la dimensione del codominio di tutte le funzioni hash, $n$ l'universo delle chiavi, $t$ il numero di funzioni.
> - **Inserimento** di un elemento $x$ dello stream: per ogni $j=1,\dots,t$
>
> $$CM[j,h_j(x)]\gets CM[j,h_j(x)]+1$$
>
> cioè $t$ valutazioni di funzioni hash e $t$ incrementi.
> - **Query** $y$: si calcolano $h_1(y),\dots,h_t(y)$, si leggono i contatori e si restituisce il **minimo**:
>
> $$\tilde f_y=\min_{j=1,\dots,t}CM[j,h_j(y)]$$

```pseudo
\begin{algorithm}
\caption{Count-Min($t$, $s$)}
\begin{algorithmic}
\State scegli $h_1,\dots,h_t$ indipendenti e uniformi in una famiglia universale $[1,n] \to [1,s]$
\State $CM[1..t][1..s] \gets 0$
\Procedure{Insert}{$x$}
	\For{$j \gets 1$ \textbf{to} $t$}
		\State $CM[j][h_j(x)] \gets CM[j][h_j(x)] + 1$
	\EndFor
\EndProcedure
\Procedure{Query}{$y$}
	\State \Return $\min_{j=1,\dots,t} CM[j][h_j(y)]$
\EndProcedure
\end{algorithmic}
\end{algorithm}
```

Tenere $t$ vettori di $s$ contatori o una matrice $t\times s$ è la stessa cosa (a lezione è stata mostrata una figura con $t$ righe e $s$ colonne; nelle slide ch04-streams2, pp. 8-9, non c'è nessuna figura, e il docente parla della "tabella che ho scritto qua": probabilmente era un disegno a mano). Ad esempio, se i tre contatori letti per $y$ valgono 54, 42 e 36, la risposta è 36. Le $h_j$ sono fissate all'inizio: una query su $y$ fatta più tardi legge sempre gli stessi slot.

> [!info] Dalle slide (p. 8)
> Le slide chiamano la matrice $M\in\mathbb N^{t\times s}$ (qui $CM$, come Prezza), con $h_j:[n]\to[s]$, e scrivono la stima $F(y)$. La nota in fondo alla slide ripete che le $t$ funzioni hash universali sono **indipendenti** e che ciascuna distribuisce gli elementi sulle $s$ celle della riga $j$.

> [!warning] Refuso nella slide p. 8 (e p. 11)
> La query è scritta $F(y)=\min\{M(j,h_j(y)):j=1,\dots,y\}$: l'indice va da 1 a $t$, non a $y$.

#### Intuizione (l'analisi è rimandata)
(Slide p. 9, "Why does Count-Min work? (Informally)".)
- Su una **singola** tabella l'algoritmo sbaglia quando $y$ **collide** con un altro elemento $y'$ ($h_j(y)=h_j(y')$). L'errore può essere pessimo e soprattutto **permanente**: da quel momento tutte le occorrenze di $y$ e di $y'$ si sommano nello stesso contatore. Non è vero che "la collisione è rara e avviene ogni tanto": una volta avvenuta, avviene sempre.
- Prendendo il **minimo**, la stima è sbagliata solo se $y$ ha avuto una collisione in **tutte** le $t$ tabelle. Se in almeno una tabella $y$ non collide con nessun elemento dello stream, quel contatore conta solo le occorrenze di $y$ e la stima è **esatta**.
- La stima può essere solo in **eccesso**, mai in difetto: ogni contatore letto contiene tutte le occorrenze di $y$ più eventualmente quelle di chi collide, quindi $CM[j,h_j(y)]\geq f_y$ per ogni $j$, e anche il minimo è $\geq f_y$. È una differenza rispetto al campionamento, che sbaglia in entrambe le direzioni.

> [!warning] Fatto 1 nella slide p. 9
> La slide enuncia: (i) $M(j,h_j(y))\geq f(y)$, "non sottostima mai"; (ii) se $z\neq y$ e $h_j(y)=h_j(z)$, allora "$M(j,h_j(x))=f(y)+f(z)$". In (ii) va letto $h_j(y)$ al posto di $h_j(x)$, e l'uguaglianza vale solo se $z$ è l'**unico** elemento che collide con $y$ nella riga $j$; in generale $M(j,h_j(y))\geq f(y)+f(z)$ *(nostra osservazione)*.

Giovedì si stimerà la probabilità di collisione su tutte le $t$ tabelle e si vedrà quanto prendere grandi $s$ e $t$.

> [!example] Esempio (nostro)
> $t=2$, $s=3$ (colonne $0,1,2$), $h_1(a)=0$, $h_1(b)=h_1(c)=1$, $h_2(a)=h_2(c)=2$, $h_2(b)=0$. Stream $a,b,a,c,a,b$ ($f_a=3$, $f_b=2$, $f_c=1$). Alla fine:
> - riga 1: $[3,\ 3,\ 0]$ (colonna 1: $b$ e $c$ collidono);
> - riga 2: $[2,\ 0,\ 4]$ (colonna 2: $a$ e $c$ collidono).
>
> Query: $a\mapsto\min(3,4)=3$ esatto (non collide nella riga 1); $b\mapsto\min(3,2)=2$ esatto (riga 2); $c\mapsto\min(3,4)=3>1$, in eccesso perché collide in **entrambe** le righe.

> [!question] Domanda tipica d'esame
> Descrivi il Count-Min sketch (inserimento e query). Perché si prende il minimo? Perché la stima non è mai in difetto, e quando è esatta? Confrontalo con la stima per campionamento.

### Prossimi passi
Giovedì (26/11) l'analisi rigorosa del Count-Min sketch. *(Dalle note di Prezza, p. 93, per orientarsi.)* Fissata una riga, per l'universalità $\mathbb E\big[CM[j,h_j(y)]-f_y\big]\leq\frac ms$; con [Markov](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Disuguaglianza%20di%20Markov) e $s=\lceil2/\varepsilon\rceil$ la riga sbaglia di più di $\varepsilon m$ con probabilità al più $\frac12$; per l'indipendenza delle righe il minimo sbaglia con probabilità al più $\left(\frac12\right)^t$, quindi $t=\lceil\log_2(1/\delta)\rceil$ (Teorema 5.3.4: spazio $O(\varepsilon^{-1}\log(1/\delta))$ parole, contro $\varepsilon^{-2}$ del campionamento). La stessa analisi è nelle slide ch04-streams2, pp. 10-11. Più avanti il conteggio degli elementi distinti con **Flajolet-Martin** (slide ch04-streams2, pp. 25-35; ch04_2_ABD_Andy_SLIDES, pp. 16-26) e la stima dei momenti (slide ch04-streams2, pp. 36-47, e AMS_F2_estimator_slides_11_2026).
## Count-Min sketch, elementi distinti e momenti di frequenza
Lezione 16 (26/11/2026), slide ch04-streams2_Andy_8_12_25 ("Further Tasks on Data Streams", adattamento di A. Clementi delle slide di Leskovec, Rajaraman e Ullman), pp. 4-11 (ripresa del campionamento e analisi del Count-Min), 25-35 (Flajolet-Martin) e 36-41 (momenti e algoritmo AMS), più le **note di Prezza** (PREZZA_NOTES_V14_2025), §5.3.1-5.3.2, pp. 91-93 del PDF, per la stima delle frequenze; i numeri di pagina sono quelli del PDF, che nelle slide ch04-streams2 coincidono con quelli stampati in basso a destra fino alla p. 33 e poi sono di tre più bassi (la p. 34 è stampata 37, la p. 41 è stampata 44). Le stesse slide su Flajolet-Martin e AMS sono nel vecchio deck ch04_2_ABD_Andy_SLIDES alle pp. 16-32 (p. $k$ del vecchio = p. $k+9$ del nuovo), che non contiene invece la parte sulle frequenze. Le slide ch04-streams1_Andy_11_26 non contengono questi argomenti. Si chiude la **stima delle frequenze** iniziata nella lezione precedente: un riepilogo del campionamento e l'analisi completa del **Count-Min sketch**. Poi un nuovo problema, il conteggio degli **elementi distinti**, con l'algoritmo di **Flajolet-Martin** e la sua analisi; infine i **momenti di frequenza**, il **surprise number** e la definizione dell'algoritmo **AMS** (Alon-Matias-Szegedy) per stimarlo.
### Ripresa: la stima delle frequenze
Il problema (*frequency estimation*): lo stream è $x_1,x_2,\dots,x_m$, con ogni $x_j$ in un universo $[1,n]$ di valori possibili. Per ogni valore $y$ la **frequenza** è il numero di volte che $y$ compare nello stream:

$$f_y=|\{j:x_j=y\}|$$

(se il valore 5 compare 5 volte, $f_5=5$). Si vuole mantenere una struttura dati che, dato un qualunque $y$, **stimi** $f_y$, con spazio molto minore di quello necessario a tenere tutti i contatori.
#### Il campionamento
Il primo algoritmo visto (note di Prezza, §5.3.1, p. 91) si basa sul campionamento, cioè sul [reservoir sampling](#Reservoir%20sampling) (nella versione **con reimmissione**, osserva Prezza nel Remark 5.3.1): si scelgono $q$ posizioni $j_1,\dots,j_q$ indipendenti e uniformi tra le $m$ posizioni dello stream e si memorizzano solo i valori $x'_1=x_{j_1},\dots,x'_q=x_{j_q}$. Questo campione è lo sketch, di dimensione $q$. Alla query $y$ si restituisce il numero di occorrenze di $y$ nel campione, **normalizzato** per $\frac mq$:

$$\tilde f_y=\frac mq\sum_{i=1}^q\mathbf{1}_{x'_i=y}$$

Riassunto dei risultati della volta scorsa:
- è uno stimatore **non distorto** (*unbiased*): ogni $\mathbf{1}_{x'_i=y}$ è una Bernoulliana con $\mathbb{E}[\mathbf{1}_{x'_i=y}]=\frac{f_y}m$, quindi $\mathbb{E}[\tilde f_y]=f_y$;
- le $q$ indicatrici sono **indipendenti**, quindi si applica il [bound di Chernoff](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#I%20bound%20di%20Chernoff) e si ottiene una confidenza arbitrariamente alta.

I parametri sono due. $\varepsilon$ misura la **qualità** dell'approssimazione: si vuole $|\tilde f_y-f_y|<\varepsilon m$ (moltiplicando per $\frac qm$, la somma delle indicatrici si discosta dal suo valore atteso meno di $\varepsilon q$). $\delta$ è la **confidenza**: la probabilità di non avere quella qualità deve essere al più $\delta$.

> [!quote] Teorema 5.3.2 (campionamento, note di Prezza p. 92)
> Campionando $q=\left\lceil\frac2{\varepsilon^2}\ln\frac2\delta\right\rceil\in\Theta\!\left(\frac1{\varepsilon^2}\log\frac1\delta\right)$ valori uniformi dello stream, con reimmissione, per ogni $y\in[1,n]$:
>
> $$\Pr\big[|\tilde f_y-f_y|\geq\varepsilon m\big]\leq\delta$$

Infatti (dalle note, p. 92) Chernoff-Hoeffding nella forma additiva a due code dà $\Pr[|\tilde f_y-f_y|\geq\varepsilon m]\leq2e^{-\varepsilon^2q/2}$, e si impone $2e^{-\varepsilon^2q/2}=\delta$. A lezione il docente ha detto "$q\geq\frac1{\varepsilon^2}\log\frac2\delta$", senza il fattore 2 delle note: è quanto scritto nella slide ch04-streams2 p. 6 ($q>\varepsilon^{-2}\log(2/\delta)$), che però parte dallo stesso bound $2\exp(-\varepsilon^2q/2)$, da cui segue $q>\frac2{\varepsilon^2}\ln\frac2\delta$: la costante giusta è quella delle note *(nostro calcolo)*. In sostanza $q$ cresce come $\frac1{\varepsilon^2}$ rispetto alla qualità e come $\log\frac1\delta$ rispetto alla confidenza.

L'osservazione con cui si era chiusa la lezione precedente: l'errore di questo stimatore è **a due code**, si può sbagliare sia per difetto sia per eccesso (slide p. 7).
### Il Count-Min sketch
Un metodo più articolato, che usa (guarda caso) le [funzioni hash universali](04%20-%20Funzioni%20hash%20universali.md#Famiglie%20universali).

> [!quote] Count-Min sketch (slide p. 8, note di Prezza, §5.3.2, p. 92)
> È una matrice di contatori $CM\in\mathbb{N}^{t\times s}$, inizialmente tutti a zero, con due parametri:
> - $t$, il numero di **righe**: ogni riga è una tabella hash, gestita da una propria funzione hash universale $h_j:[1,n]\to[1,s]$, con $h_1,\dots,h_t$ **indipendenti**;
> - $s$, il numero di **colonne**, cioè la dimensione di ciascuna tabella.
>
> **Aggiornamento**: quando arriva l'elemento $x$, per ogni riga $j=1,\dots,t$ si incrementa il contatore $CM[j,h_j(x)]$.
> **Query**: per stimare $f_y$ si calcolano $h_1(y),\dots,h_t(y)$, si leggono i $t$ contatori corrispondenti e si restituisce il **minimo**:
>
> $$\tilde f_y=\min_{j=1,\dots,t}CM[j,h_j(y)]$$

```pseudo
\begin{algorithm}
\caption{Count-Min sketch($s, t$)}
\begin{algorithmic}
\State scegli $h_1, \dots, h_t$ indipendenti da una famiglia universale $[1,n] \to [1,s]$
\State $CM[j,k] \gets 0$ per ogni $j \in [1,t]$, $k \in [1,s]$
\Procedure{Update}{$x$}
	\For{$j \gets 1$ \textbf{to} $t$}
		\State $CM[j, h_j(x)] \gets CM[j, h_j(x)] + 1$
	\EndFor
\EndProcedure
\Procedure{Query}{$y$}
	\State \Return $\min\{CM[j, h_j(y)] : j = 1, \dots, t\}$
\EndProcedure
\end{algorithmic}
\end{algorithm}
```

Il docente fa notare che una volta scelta, una funzione hash manda un elemento **sempre nello stesso slot**: alla query si va a leggere esattamente il contatore che è stato incrementato a ogni occorrenza di $y$. Ad esempio, se i contatori di $y$ nelle varie righe valgono $25$, $40$ e $13$, la risposta è $13$.
#### Errore solo per eccesso
**Fatto deterministico** (Fatto 1.(i) della slide p. 9). Per ogni $y$ e ogni riga $j$, $CM[j,h_j(y)]\geq f_y$, quindi anche $\tilde f_y\geq f_y$: ogni volta che $y$ compare nello stream, il suo contatore viene incrementato in tutte le righe. Lo stimatore **non sbaglia mai per difetto**.

L'errore per eccesso viene dalle **collisioni**. Fissata una riga $j$, se un altro elemento $z\neq y$ ha $h_j(z)=h_j(y)$, ogni occorrenza di $z$ incrementa lo stesso contatore di $y$, che vale almeno $f_y+f_z$; se collide anche $z'$ si aggiunge $f_{z'}$, e così via. Una collisione non costa un errore di 1, ma l'intera frequenza dell'elemento che collide: la grandezza dell'errore è **arbitraria** e non si può controllare quando la collisione c'è. Quello che si può controllare è la **probabilità** delle collisioni, ed è proprio ciò che le funzioni hash universali minimizzano.

Il piano: stimare l'errore atteso su una singola funzione hash, e poi sfruttare il fatto che si restituisce il **minimo** su $t$ funzioni indipendenti (da cui il nome *Count-Min*).
#### Analisi su una riga
(Slide p. 10.) Si fissa una riga $j$. L'evento cattivo è la collisione: si definisce l'indicatrice

$$\mathbf{1}^j_{x,y}=1\iff h_j(x)=h_j(y)$$

e si indica con $S$ l'insieme degli elementi **distinti** che compaiono effettivamente nello stream (la slide: $1(j;x,y)$ e "$S=\{x$ appearing in $I\}$").

> [!quote] Lemma (errore atteso su una riga, slide p. 10, (3)-(4), note di Prezza p. 93)
> Per ogni $y$ e ogni riga $j$:
>
> $$\mathbb{E}\big[CM[j,h_j(y)]\big]\leq f_y+\frac ms$$

**Dimostrazione.**
1. Il contatore contiene le frequenze di tutti gli elementi che finiscono nello slot di $y$: $CM[j,h_j(y)]=\sum_{x\in S}f_x\cdot\mathbf{1}^j_{x,y}$.
2. Per $x=y$ l'indicatrice vale sempre 1. Il termine $f_y$ è **deterministico**: $y$ non è aleatorio, è la query, e le sue occorrenze sono sempre tutte lì. Quindi

$$\mathbb{E}\big[CM[j,h_j(y)]\big]=f_y+\mathbb{E}\Big[\sum_{x\in S,\,x\neq y}f_x\cdot\mathbf{1}^j_{x,y}\Big]$$

3. La sommatoria è una variabile aleatoria perché $h_j$ è aleatoria (lo stream no). Per la linearità del valore atteso, e perché le $f_x$ sono deterministiche:

$$=f_y+\sum_{x\in S,\,x\neq y}f_x\cdot\mathbb{E}\big[\mathbf{1}^j_{x,y}\big]$$

4. Il valore atteso di un'indicatrice è la probabilità che valga 1, cioè che $x$ e $y$ collidano. Per l'universalità di $h_j$, $\Pr[h_j(x)=h_j(y)]\leq\frac1s$ per $x\neq y$:

$$\leq f_y+\frac1s\sum_{x\in S,\,x\neq y}f_x\leq f_y+\frac ms$$

perché la somma delle frequenze degli altri elementi è al più la lunghezza $m$ dello stream. $\blacksquare$

Il termine $\frac ms$ è l'errore atteso. Per passare a una probabilità si usa la [disuguaglianza di Markov](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Disuguaglianza%20di%20Markov) sulla variabile $CM[j,h_j(y)]-f_y$, che è **non negativa** proprio per il fatto deterministico di prima (nostra aggiunta: è questo che rende lecito Markov) e ha valore atteso al più $\frac ms$:

$$\Pr\Big[CM[j,h_j(y)]-f_y\geq\frac{2m}s\Big]\leq\frac{m/s}{2m/s}=\frac12$$

"Applicazione banale di Markov". Ora $s$ è la nostra **manopola**: si sceglie in funzione della qualità $\varepsilon$ desiderata, ponendo $\frac{2m}s=\varepsilon m$.

> [!quote] Lemma 5.3.3 (note di Prezza p. 93; Lemma 1 della slide p. 11, e (6) della p. 10)
> Con $s=\left\lceil\frac2\varepsilon\right\rceil$ colonne, per ogni riga $j\in[1,t]$:
>
> $$\Pr\big[CM[j,h_j(y)]\geq f_y+\varepsilon m\big]\leq\frac12$$

Con una sola funzione hash la confidenza non è granché (probabilità $\frac12$ di superare l'errore $\varepsilon m$), ma la qualità $\varepsilon m$ è quella che di solito si chiede a questo livello.
#### Il minimo su $t$ righe
Si vuole una probabilità di fallimento $\delta>0$ molto più piccola di $\frac12$. Il minimo $\tilde f_y$ supera $f_y+\varepsilon m$ **solo se** tutti i $t$ contatori di $y$ lo superano; le funzioni hash sono indipendenti, quindi questi $t$ eventi cattivi sono indipendenti e, per il lemma:

$$\Pr\big[\tilde f_y\geq f_y+\varepsilon m\big]\leq\left(\frac12\right)^t$$

Basta porre $\left(\frac12\right)^t\leq\delta$, cioè $t\geq\log_2\frac1\delta$.

> [!quote] Teorema 5.3.4 (Count-Min sketch, note di Prezza p. 93; Theorem della slide p. 11)
> Fissati $\varepsilon>0$ e $\delta>0$, con $s=\left\lceil\frac2\varepsilon\right\rceil$ e $t=\left\lceil\log_2\frac1\delta\right\rceil$ il Count-Min sketch usa $O\!\left(\frac1\varepsilon\log\frac1\delta\right)$ parole di memoria e per ogni $y\in[1,n]$ restituisce $\tilde f_y$ con
> - $\tilde f_y\geq f_y$ (sempre);
> - $\Pr\big[\tilde f_y\leq f_y+\varepsilon m\big]\geq1-\delta$.
>
> Aggiornamenti e query costano $O\!\left(\log\frac1\delta\right)$, se ogni $h_j$ si valuta in tempo costante (dalle note e dalla slide p. 11).

> [!info] Dalle slide (pp. 10-11)
> La slide p. 10 scrive $s=2/\varepsilon$ e la p. 11 $t\geq\log(1/\delta)$, senza parti intere; il logaritmo va inteso in base 2, perché viene da $(\frac12)^t\leq\delta$. Nella dimostrazione la slide scrive "Prob[tutte le $t$ funzioni hash hanno $>\varepsilon m$ collisioni per $y$] $\leq(\frac12)^t$": si intende un **eccesso** di almeno $\varepsilon m$ nel contatore, cioè le frequenze degli elementi che collidono sommano ad almeno $\varepsilon m$, non un numero di collisioni *(nostra lettura)*. Sulla stessa slide la query è ancora scritta con $j=1,\dots,y$ invece di $j=1,\dots,t$.

> [!warning] Fate attenzione (il docente)
> I due parametri hanno ruoli separati. La dimensione $s$ delle tabelle (tutte uguali) determina la **qualità** $\varepsilon$, e deve crescere **linearmente** in $\frac1\varepsilon$. Il numero $t$ di tabelle, cioè di funzioni hash indipendenti, determina la **confidenza**: la probabilità di errore scende **esponenzialmente** in $t$.

**Confronto con il campionamento.** Lo spazio complessivo è righe per colonne, $O\!\left(\frac1\varepsilon\log\frac1\delta\right)$, contro $O\!\left(\frac1{\varepsilon^2}\log\frac1\delta\right)$ del campionamento, che in più sbaglia in entrambe le direzioni. Sembra poco, ma se si vuole una precisione dell'ordine di $\frac1n$, con il campionamento si paga $n^2$, con il Count-Min sketch $n$. (A lezione il docente ha detto "confidenza dell'ordine di $\frac1n$", ma il discorso riguarda $\varepsilon$, non $\delta$.)

> [!question] Domanda tipica d'esame
> Descrivi il Count-Min sketch (struttura, aggiornamento, query). Perché non sbaglia mai per difetto? Dimostra che su una riga $\mathbb{E}[CM[j,h_j(y)]]\leq f_y+\frac ms$ e ricava come scegliere $s$ e $t$ per avere errore $\varepsilon m$ con probabilità almeno $1-\delta$. Confronta lo spazio con quello del campionamento.
>
> *Traccia.* Il contatore di $y$ è $f_y$ più le frequenze degli elementi che collidono. Linearità e universalità ($\Pr[\text{collisione}]\leq\frac1s$) danno l'errore atteso $\frac ms$; Markov (la variabile errore è non negativa) dà $\Pr[\text{errore}\geq\frac{2m}s]\leq\frac12$, e con $s=\frac2\varepsilon$ l'errore è $\varepsilon m$. Il minimo fallisce solo se falliscono tutte le righe: $(\frac12)^t\leq\delta$ per $t=\log_2\frac1\delta$. Spazio $O(\frac1\varepsilon\log\frac1\delta)$ contro $O(\frac1{\varepsilon^2}\log\frac1\delta)$.
### Contare gli elementi distinti
Un riepilogo delle query viste finora sugli stream:
- **filtraggio**: dato un insieme $S$ di valori "buoni" (ad esempio indirizzi email), far passare solo gli elementi dello stream il cui valore sta in $S$. Si è usato il **filtro di Bloom** (problema introdotto nella lezione 14, non registrata; Bloom filter nella lezione 15; slide ch04-streams2 pp. 12-24), sempre con funzioni hash: i falsi negativi non ci sono, e i falsi positivi si controllano scegliendo in modo ottimo i parametri;
- **frequenze**: quante volte ho visto questa transazione, con il campionamento (anche via reservoir sampling) o meglio con il Count-Min sketch.

La nuova query: molti elementi dello stream si ripetono, e non interessano le frequenze ma il **numero di elementi distinti** visti finora (slide p. 26). Lo stream è una sequenza di elementi di un universo $U$ di dimensione $N$, e si vuole mantenere $d$, il numero di elementi distinti visti. Esempi dalle slide (p. 27): quante parole diverse ci sono nelle pagine web raccolte da un crawler su un sito (numeri insolitamente alti o bassi possono indicare pagine artificiali, spam); quante pagine diverse chiede ogni cliente in una settimana; quanti prodotti distinti sono stati venduti nell'ultima settimana.

**La soluzione banale.** Un vettore booleano lungo quanto l'universo: quando arriva un elemento si mette a 1 la sua cella e si aggiorna il numero di 1. Costo $O(N)$ bit (le slide propongono, equivalentemente, una tabella hash di tutti gli elementi distinti visti). C'è sempre un metodo semplice con una struttura dati molto grande, ma se l'universo è enorme e gli elementi distinti visti sono 5 non è ragionevole. Si vorrebbe una dipendenza **logaritmica** dall'universo, o anche dal numero effettivo di elementi.

La richiesta, come al solito (slide p. 28): si accetta che la risposta abbia un piccolo errore, ma si limita la probabilità che l'errore sia grande. È un **algoritmo probabilistico di approssimazione**.
### L'algoritmo di Flajolet-Martin
L'algoritmo "magico" di **Flajolet-Martin** dà una buona approssimazione di $d$ con spazio $O(\log\log N)$: non solo logaritmico, ma doppiamente logaritmico.

Si fissa una funzione hash $h:[N]\to\{0,1\}^s$ con $s\geq\log_2N$ bit, il minimo che serve per rappresentare gli elementi. Per ora la si pensi come una **codifica** degli elementi dell'universo in sequenze binarie di lunghezza minima, che però distribuisce gli elementi in modo **uniforme** su tutte le sequenze: ogni elemento finisce su una data sequenza con probabilità $\frac1N$ (ad esempio con $N=2^s$). Nell'analisi la si assume perfettamente casuale.

> [!quote] Algoritmo di Flajolet-Martin (slide p. 29)
> - Per ogni elemento $a$ dello stream si calcola $h(a)$ e il suo **rank** $r(a)$: la lunghezza della coda di zeri di $h(a)$, contando da destra, prima del primo 1.
> - Lo sketch è il **rank massimo** visto finora: $R=\max\{r(a):a\text{ visto finora}\}$.
> - Come stima del numero di elementi distinti si restituisce $m=2^R$.

```pseudo
\begin{algorithm}
\caption{Flajolet-Martin}
\begin{algorithmic}
\State scegli $h : [N] \to \{0,1\}^s$ uniforme, con $s \geq \log_2 N$
\State $R \gets 0$
\For{ogni elemento $a$ dello stream}
	\State $r(a) \gets$ numero di zeri finali di $h(a)$
	\State $R \gets \max(R, r(a))$
\EndFor
\State \Return $2^R$ \Comment{stima di $d$}
\end{algorithmic}
\end{algorithm}
```

> [!warning] Da verificare: zeri finali o posizione del primo 1?
> La slide p. 29 (identica nel vecchio deck, p. 20) definisce $r(a)$ come la *posizione del primo 1 contando da destra*, con l'esempio $h(a)=01100$ e $r(a)=3$; anche il docente ha detto che il rank di $01100$ è 3 e che si prende "il massimo numero di zeri più 1". Ma la stima $2^R$ e il Fatto 1 dell'analisi ($\Pr[r(a)\geq r]=2^{-r}$, slide p. 32) valgono se $r(a)$ è il **numero di zeri finali** (per $01100$, 2), come nella fonte citata dalle slide (Flaj_Martin_Algo_Analysis, p. 2) e nelle slide originali di mmds.org. Con la definizione "posizione" il Fatto 1 diventerebbe $2^{-(r-1)}$ e la stima cambierebbe di un fattore 2. Qui si usa il numero di zeri finali.

> [!example] Un aggiornamento
> Arriva un elemento con rank 2, poi uno con rank 1, poi uno con rank 4: $R$ diventa 4 e la stima è $2^4=16$ elementi distinti. Calcolare il rank è facilissimo: si scorre la sequenza da destra fino al primo 1.

"Sfido a dire che intuitivamente questa cosa funziona": non è affatto banale, e gli autori hanno avuto un'idea veramente importante.
#### Spazio
Si mantiene solo $R$. Il rank è al più il numero di bit della sequenza, $s=O(\log N)$, quindi $R$ è un indice su un vettore lungo $\log N$ e si rappresenta con $O(\log\log N)$ bit. In letteratura questi contatori si chiamano anche ***log-log counters***. Le slide (p. 33) precisano che, con alta probabilità, $R\leq\log d+c$ (dall'analisi più sotto), quindi lo spazio è $O(\log\log d)$ con alta probabilità.
#### Perché funziona: l'intuizione
Si ragiona come negli esperimenti "quanti tentativi servono prima che esca un certo evento" (la [distribuzione geometrica](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Distribuzione%20geometrica)). Siccome $h$ è uniforme, ogni nuovo elemento distinto è come il lancio di una sequenza casuale di $\log N$ bit.
- Rank almeno 1 significa ultimo bit a 0: metà delle sequenze, probabilità $\frac12$, come avere testa lanciando una moneta. In media servono **2 lanci**.
- Rank almeno 2: su $2^k$ sequenze di $k$ bit, quelle con gli ultimi 2 bit a 0 sono $2^{k-2}$, quindi la probabilità è $\frac{2^{k-2}}{2^k}=\frac1{2^2}$ e servono in media **4 lanci**.
- In generale per vedere una coda di $r$ zeri servono in media $2^r$ lanci. Se il rank massimo osservato è $R$, si sono "lanciati" in media circa $2^R$ elementi.

> [!warning] Lanci = elementi distinti
> Un lancio è un **elemento distinto**, non un elemento dello stream: se arriva di nuovo lo stesso elemento, finisce sulla stessa sequenza e ha lo stesso rank, come se l'esperimento non fosse stato fatto. Per questo le ripetizioni non alterano $R$ (slide p. 30), e la stima riguarda $d$ e non la lunghezza dello stream.

Le slide (p. 31) danno la stessa intuizione "molto molto grezza ed euristica": circa il 50% degli elementi ha hash che finisce con 0, circa il 25% con 00; se la coda più lunga è $R=2$ (hash che finisce in $100$) probabilmente si sono visti circa 4 elementi distinti. $2^R$ è il numero atteso di tentativi necessari e sufficienti per vedere una coda di $R$ zeri.

> [!info] Domanda: e se non si conosce $N$?
> Uno studente chiede se bisogna conoscere la dimensione $N$ dell'universo (non dello stream). Si può usare la tecnica del **raddoppio** (e del dimezzamento, se gli elementi vengono cancellati), come per le [tabelle hash dinamiche](04%20-%20Funzioni%20hash%20universali.md#Insiemi%20dinamici%20raddoppio%20e%20dimezzamento): si assume un universo piccolo e, quando non basta più, lo si raddoppia e si costruisce una nuova funzione hash. Ma è ragionevole assumere di conoscere l'alfabeto, e comunque lo sketch è il $\log\log$ di $N$: anche con $N$ di 20 miliardi è piccolissimo.
#### Combinare gli sketch
Il contatore è molto *friendly* (slide p. 30): oltre ad aggiornarsi facilmente, si **combina**. Se si hanno più stream sullo stesso universo, ciascuno con il suo sketch $R_1,R_2,\dots,R_k$, il numero di elementi distinti dello stream complessivo si stima con

$$\max\{R_1,R_2,\dots,R_k\}$$

senza tornare agli stream singoli. Secondo il docente non serve nemmeno usare la stessa funzione hash, purché tutte siano uniformi, e gli stream possono avere lunghezze diverse (20 elementi sul primo, 3 sul secondo): l'analisi dipende solo dal numero di elementi distinti, cioè dal numero di tentativi, e non dalla lunghezza.

> [!warning] Da verificare: funzioni hash diverse
> (Nostra aggiunta.) Con funzioni hash diverse, un elemento presente in due stream conta come due tentativi indipendenti, e il massimo stimerebbe il numero di coppie (elemento, stream) più che gli elementi distinti dell'unione. La fonte delle slide (Flaj_Martin_Algo_Analysis, p. 2) parla di sketch combinabili senza precisare; con la **stessa** $h$ il massimo è esattamente lo sketch dell'unione.
#### Analisi formale
(Slide p. 32, che rimanda a Flaj_Martin_Algo_Analysis, pp. 2-3.) Si assume $h:[N]\to\{0,1\}^s$, $s\geq\log N$, perfettamente casuale. Sia $d$ il numero **reale** di elementi distinti visti finora: è il bersaglio, e salta fuori dalle formule proprio perché $h$ è uniforme.

> [!quote] Fatto 1
> Per ogni elemento $a$ e ogni $r\geq0$: $\Pr[r(a)\geq r]=\frac1{2^r}$.

Le sequenze favorevoli sono quelle con gli ultimi $r$ bit a 0: $\frac{2^{s-r}}{2^s}=\frac1{2^r}$.

Si definisce la variabile binaria

$$X_r=1\iff\text{esiste un elemento }a\text{ dello stream con }r(a)\geq r$$

cioè, dopo aver elaborato tutti gli elementi visti, se il rank massimo $R$ è almeno $r$.

> [!quote] Fatto 2
>
> $$\Pr[X_r=0]=\left(1-2^{-r}\right)^d\qquad\Pr[X_r=1]=1-\left(1-2^{-r}\right)^d$$

**Dimostrazione.** Un singolo elemento **non** ha rank almeno $r$ con probabilità $1-2^{-r}$ (Fatto 1). $X_r=0$ se questo accade per tutti gli elementi; gli esperimenti che contano non sono tanti quanto lo stream, perché le ripetizioni danno lo stesso rank, ma tanti quanti gli elementi **distinti**, cioè $d$, e sono indipendenti. Quindi $\Pr[X_r=0]=(1-2^{-r})^d$, e $\Pr[X_r=1]$ è il complemento. $\blacksquare$

Ora si stima la probabilità che l'output $m=2^R$ sbagli di un fattore $2^c$, per $c>0$. Il fattore è scritto in forma esponenziale perché poi si passa ai logaritmi.

> [!quote] Teorema (errore di Flajolet-Martin, slide p. 32)
> Per ogni $c>0$:
>
> $$\Pr\big[m>2^c\,d\big]\leq2^{-c}\qquad\Pr\big[m<2^{-c}\,d\big]\leq e^{-2^{c-1}}$$

**Dimostrazione (sovrastima).**
1. Passando ai logaritmi in base 2: $m=2^R>2^cd$ se e solo se $R>\log d+c$.
2. Se il rank massimo supera $\log d+c$, almeno un elemento ha rank almeno $\log d+c$: l'evento implica $X_{\log d+c}=1$.
3. Per il Fatto 2, $\Pr[X_{\log d+c}=1]=1-(1-2^{-(\log d+c)})^d$.
4. Si usa la disuguaglianza $(1-x)^d\geq1-xd$ (nota dall'analisi, per $|xd|<1$): $(1-2^{-(\log d+c)})^d\geq1-\frac d{2^{\log d+c}}$, quindi sottraendo da 1 gli 1 se ne vanno e resta

$$\Pr[m>2^cd]\leq\frac d{2^{\log d+c}}=\frac d{d\cdot2^c}=2^{-c}\qquad\blacksquare$$

**Dimostrazione (sottostima).** L'errore può essere anche per difetto: qual è la probabilità che $m<2^{-c}d$? Nella slide (p. 32, uguale nel vecchio deck) è stampato $2^c$ e $X_{\log d+c}$: il docente corregge a voce, deve essere un valore in difetto, quindi $2^{-c}$.
1. $m<2^{-c}d$ significa $R<\log d-c$: nessun elemento ha rank almeno $\log d-c$, cioè $X_{\log d-c}=0$.
2. Per il Fatto 2, $\Pr[X_{\log d-c}=0]=(1-2^{-(\log d-c)})^d=\left(1-\frac{2^c}d\right)^d$.
3. Si usa l'altra disuguaglianza, $1-x\leq e^{-x}$:

$$\left(1-\frac{2^c}d\right)^d\leq e^{-\frac{2^c}d\cdot d}=e^{-2^c}\leq e^{-2^{c-1}}\qquad\blacksquare$$

Il passaggio intermedio $e^{-2^c}$ è una nostra aggiunta: la slide e la fonte riportano direttamente $e^{-2^{c-1}}$, perché la fonte lavora con $\lceil\lg d\rceil$ al posto di $\log d$ e perde un fattore 2.

> [!example] $c=2$ (slide p. 32)
> $\Pr[m>4d]\leq\frac14$ e $\Pr[m<\frac d4]\leq e^{-2}$. Quindi con probabilità almeno $\frac23$ (slide) la stima cade nell'intervallo
>
> $$\frac d4\leq m\leq4d$$
>
> La slide parla di **8-approssimazione**.

> [!warning] Da verificare: 8 o 4?
> A lezione il docente ha rifatto il conto e ha concluso che il rapporto $\frac md$ sta tra $\frac14$ e $4$, quindi l'approssimazione è di un fattore 4: "penso che si siano sbagliati, questo è un 4". Lo stesso "8-apx" compare anche nella slide ch04-streams2 p. 32 e nella fonte (Flaj_Martin_Algo_Analysis, p. 3). (Nostra aggiunta.) Anche il "$\geq\frac23$" è un po' ottimista, perché $e^{-2}\approx0{,}135$ e $1-\frac14-0{,}135\approx0{,}61$; la fonte usa $e^{-2}\leq\frac18$, che è falso di poco.
#### Il valore atteso di $2^R$ non esiste
(Slide p. 34.) Si vorrebbe ripetere con più funzioni hash e fare la media. Ma $\mathbb{E}[2^R]$ è **infinito**: passando da $R$ a $R+1$ la probabilità si dimezza ma il valore raddoppia, e la serie non converge. Con un'esponenziazione basta **un** valore molto sbagliato perché l'errore sia enorme. Non si può dire che sia uno stimatore non distorto.

In pratica si usano $k$ funzioni hash indipendenti per lo stesso stream (ad esempio 100), con altrettanti sketch $R_i$. Come combinarli?
- La **media** aritmetica non va: è troppo sensibile ai valori $2^{R_i}$ molto sbagliati.
- La **mediana** da sola neanche: le stime sono tutte potenze di 2 (4, 8, 16, ...).
- **Soluzione in pratica**: si dividono gli sketch in piccoli gruppi, si prende la **mediana** di ogni gruppo e poi la **media** delle mediane. La mediana mitiga gli eccessi (toglie gli *outlier*, si dice in statistica), e la media delle mediane non è più vincolata alle potenze di 2.

Il docente avverte che questa è una ricetta **empirica**, usata nella pratica. (Nostra osservazione: l'ordine è opposto a quello della slide p. 46 per AMS e del mean+median trick della lezione 17, dove si fa prima la **media** dei gruppi e poi la **mediana** delle medie.)

> [!info] Un miglioramento (slide p. 35)
> In un lavoro del 2004, **Bar-Yossef, Jayram, Kumar, Sivakumar e Trevisan** raffinano l'algoritmo e ottengono una $(1\pm\varepsilon)$-approssimazione di $d$ con alta probabilità usando memoria $O\!\left(\varepsilon^{-2}\log\frac1\varepsilon\right)+2\lg\lg n$. È "un po' complicatino" e non si fa; è descritto nel file Flaj_Martin_Algo_Analysis (pp. 4-5). Le note di Prezza (§5.4.2, p. 96) presentano invece una versione idealizzata diversa di Flajolet-Martin, basata sul minimo di hash in $[0,1]$, non vista a lezione.

> [!question] Domanda tipica d'esame
> Descrivi l'algoritmo di Flajolet-Martin e il suo spazio. Perché le ripetizioni non contano? Dimostra che $\Pr[2^R>2^cd]\leq2^{-c}$ e $\Pr[2^R<2^{-c}d]\leq e^{-2^{c-1}}$. Perché non si può semplicemente fare la media di più stime?
>
> *Traccia.* $R$ è il massimo numero di zeri finali; spazio $O(\log\log N)$. $\Pr[r(a)\geq r]=2^{-r}$; $X_r=1$ se qualche elemento ha rank $\geq r$, con $\Pr[X_r=0]=(1-2^{-r})^d$ su $d$ tentativi indipendenti (gli elementi distinti). Sovrastima: $R>\log d+c\Rightarrow X_{\log d+c}=1$, e $(1-x)^d\geq1-xd$ dà $2^{-c}$. Sottostima: $X_{\log d-c}=0$, e $1-x\leq e^{-x}$. $\mathbb{E}[2^R]=\infty$: mediane di gruppi, poi media.
### Momenti di frequenza
Finora: dato un elemento, stimarne la frequenza; contare gli elementi distinti. Ci sono altri **indici statistici** sulle distribuzioni che arrivano in stream. Da qui in poi lo stream $x_1,\dots,x_m$, con $x_j$ in un universo $A$ di $N$ valori, si vede come il **vettore delle frequenze**: un vettore lungo $N$ con una cella per ogni possibile valore, che contiene la sua frequenza. Allineandosi alla notazione delle slide, la frequenza del valore $i$ si chiama $m_i$ (non più $f_i$). Dividendo per la lunghezza $m$ dello stream si ottiene una **distribuzione di probabilità** su $A$, perché $\sum_i\frac{m_i}m=1$: $\frac{m_i}m$ è la probabilità che l'elemento in una posizione $j$ scelta a caso sia $i$.

> [!quote] Definizione (momento $k$-esimo, slide p. 37)
> Se $m_i$ è il numero di occorrenze del valore $i$ nello stream, il **momento $k$-esimo** è
>
> $$F_k=\sum_{i\in A}(m_i)^k$$

- $k=0$, con la convenzione $0^0=0$ ("non state in analisi"): un valore mai visto contribuisce $0$, uno visto almeno una volta contribuisce $1$. $F_0$ è il **numero di elementi distinti**, il problema di [Flajolet-Martin](#L%27algoritmo%20di%20Flajolet-Martin).
- $k=1$: $F_1=m$, la lunghezza dello stream contando le ripetizioni. Banale.
- $k=2$: il **surprise number** $S=\sum_im_i^2$ (slide p. 38), una misura di quanto la distribuzione è **sbilanciata**.

Il surprise number è basso quando la distribuzione è vicina a quella **uniforme** ed è alto quando è concentrata su pochi elementi.

> [!example] Surprise number (slide p. 39)
> Stream di lunghezza 100 con 11 valori distinti.
> - Frequenze $10,9,9,9,9,9,9,9,9,9,9$: $S=10^2+10\cdot9^2=910$.
> - Frequenze $90,1,1,1,1,1,1,1,1,1,1$: $S=90^2+10\cdot1^2=8110$.
>
> Nella trascrizione i valori detti a lezione risultano 110 e 8100: i conti corretti sono quelli della slide.

**A cosa serve.** Lo stream delle operazioni che arrivano a un insieme di server o processori: non interessa sapere le singole frequenze, né quale processore è sovraccarico (è una seconda domanda), ma capire rapidamente **se il carico è distribuito bene**, cioè se la distribuzione delle frequenze è vicina a quella uniforme. Uno sketch che stimi il surprise number risponde. Calcolarlo esattamente richiede tutto il vettore delle frequenze; la sfida, come sempre, è uno sketch di dimensione logaritmica, o comunque polilogaritmica, con una buona approssimazione.

> [!info] Domanda: che differenza c'è con la varianza?
> Il secondo momento non si chiama così per caso: è strettamente legato alla **varianza** (il capitolo di Mitzenmacher-Upfal sulla varianza si chiama analisi del secondo momento; vedi [02 - Algoritmi randomizzati e probabilità > Varianza](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Varianza)). Non sono però la stessa cosa: la varianza è lo scostamento quadratico dal valore **medio**, qui invece si elevano al quadrato le frequenze senza togliere la media, quindi i valori numerici sono diversi. Ma se cresce uno cresce anche l'altro. (Nostra aggiunta: con $N$ valori e lunghezza $m$ fissati, la varianza delle frequenze è $\frac SN-\left(\frac mN\right)^2$.)
### L'algoritmo AMS
L'algoritmo è dovuto ad **Alon, Matias e Szegedy** (AMS; slide p. 40). Secondo le slide funziona per tutti i momenti e dà una stima **non distorta**; oggi si stima il secondo momento $S$. L'idea è simile al campionamento: si scelgono $k$ posizioni dello stream indipendenti e uniformi, e per ognuna si mantiene una variabile $X$ con due campi:
- $X.el$: il **valore** osservato in quella posizione;
- $X.val$: il numero di occorrenze di quel valore **da quella posizione in poi**.

Non si torna indietro: non serve sapere cosa è successo a quel valore prima. Ad esempio, se la posizione scelta è la 24 e lì c'è il valore 46, da quel momento si contano le occorrenze di 46. Serve un contatore in memoria per ogni variabile, quindi $k$ va limitato; più $k$ è grande, migliore è l'approssimazione.

Per ora l'algoritmo è pensato come se l'intero stream di lunghezza $L$ fosse già noto (si rilassa più avanti):

> [!quote] Algoritmo AMS per il secondo momento (slide p. 41)
> **Input**: lo stream $I=I[1,\dots,L]$, di lunghezza $L$.
> Per ogni variabile $X$:
> 1. si sceglie un istante $t$ uniformemente a caso in $[1,L]$;
> 2. $X.el\gets i$, dove $i=I[t]$;
> 3. $X.val\gets c$, il numero di occorrenze di $i$ nel sotto-stream $I[t,\dots,L]$.
>
> **Output**: la stima di $S=\sum_im_i^2$ data da una variabile è
>
> $$f(X)=L\cdot(2c-1)$$
>
> Si calcolano $k$ variabili indipendenti $X_1,\dots,X_k$ e la stima finale è la media
>
> $$\tilde S=\frac1k\sum_{j=1}^kf(X_j)$$

```pseudo
\begin{algorithm}
\caption{AMS-$F_2$($I[1..L], k$)}
\begin{algorithmic}
\For{$j \gets 1$ \textbf{to} $k$}
	\State scegli $t$ uniformemente in $\{1, \dots, L\}$
	\State $X_j.el \gets I[t]$
	\State $X_j.val \gets |\{u \geq t : I[u] = I[t]\}|$
\EndFor
\State \Return $\frac{1}{k} \sum_{j=1}^{k} L \cdot (2 \cdot X_j.val - 1)$
\end{algorithmic}
\end{algorithm}
```

La slide stampa $1\leq t<L$; a lezione il docente ha detto "tra 1 e $L$", e qui si usa $[1,L]$ (anche l'analisi delle slide, p. 42, somma su tutte le posizioni da 1 a $L$).

Il docente avverte: per ora non bisogna capire **perché** funziona, che non è banale, ma solo **come** funziona. $L$ è noto (la lunghezza totale), $c$ è quanto contato a partire dalla posizione scelta, e la formula è facilissima.

> [!question] Domanda tipica d'esame
> Definisci i momenti di frequenza $F_k$ e interpreta $F_0$, $F_1$ e $F_2$. Cos'è il surprise number e a cosa serve? Descrivi l'algoritmo AMS per stimarlo.
>
> *Traccia.* $F_k=\sum_im_i^k$; $F_0$ è il numero di distinti (con $0^0=0$), $F_1$ la lunghezza, $F_2$ misura lo sbilanciamento (910 contro 8110 nell'esempio). AMS: $k$ posizioni uniformi $t$, per ognuna valore $I[t]$ e numero $c$ di occorrenze da $t$ in poi, stima $L(2c-1)$, media sulle $k$ variabili.
### Prossimi passi
La prossima volta si dimostra con calma che ogni $f(X)=L(2c-1)$ è uno stimatore **non distorto** del surprise number, $\mathbb{E}[f(X)]=\sum_im_i^2$ (slide pp. 42-44: raggruppando le posizioni per valore, i contatori di un valore $a$ assumono i valori $m_a,m_a-1,\dots,1$ e $\sum_{c=1}^{m_a}(2c-1)=m_a^2$). Le slide proseguono con la generalizzazione ai momenti di ordine $k$ (p. 45, stima $L(c^k-(c-1)^k)$), la combinazione pratica delle stime (p. 46: medie a gruppi, poi mediana delle medie) e il caso di stream senza fine, in cui $L$ non è noto e le posizioni si scelgono con il [reservoir sampling](#Reservoir%20sampling) (p. 47). Tra le slide di quest'anno c'è anche AMS_F2_estimator_slides_11_2026, sullo sketch AMS nella versione *tug of war*.
## Il secondo momento: AMS e la tecnica mean+median
Lezione 17 (01/12/2026), slide ch04-streams2_Andy_8_12_25, pp. 39-44 (ripresa del surprise number, prima versione dell'algoritmo AMS e sua analisi; i numeri di pagina sono quelli del PDF, stampati in fondo come 42-47; le stesse slide sono nel vecchio deck ch04_2_ABD_Andy_SLIDES alle pp. 30-35), poi AMS_F2_estimator_slides_11_2026, pp. 1-12 (problema, garanzia di approssimazione, tecnica **mean+median**, funzioni hash $k$-wise indipendenti): si riprende il **secondo momento** $F_2$ introdotto la volta scorsa, si dimostra che la prima variante dell'algoritmo di **Alon, Matias e Szegedy** (AMS) è uno stimatore non distorto, e si prepara la seconda variante, basata su funzioni hash, introducendo in generale il **mean+median trick** e la **4-wise independence**. Le slide AMS, dice il docente, le ha preparate "con il grande aiuto dell'AI"; il riferimento consigliato sono le note di Prezza (sez. 5.6.1 e corollario 2.2.10). Il docente avverte che quest'anno farà meno argomenti rispetto all'anno scorso, ma più in profondità.
### Ripresa: i momenti di frequenza
Lo stream è $x_1,\dots,x_m$, con ogni elemento in un universo fissato di $n$ valori ($n$ grande); gli elementi si ripetono. Per ogni valore $i$ dell'universo, $m_i$ è la sua **frequenza** (quante volte compare fino al tempo $m$) e il momento $k$-esimo è

$$F_k=\sum_{i=1}^n m_i^k$$

- $F_0$ è il numero di elementi **distinti**, per cui è già stato visto uno sketch;
- $F_1$ è la lunghezza dello stream, banale da calcolare;
- $F_2$ è il **surprise number**, legato alla varianza della distribuzione delle frequenze: una distribuzione piatta ha surprise number molto più piccolo di una concentrata su pochi elementi.

> [!example] Surprise number (dalle slide ch04-streams2, p. 39, già visto la volta scorsa)
> Stream di lunghezza 100 con 11 valori distinti. Con frequenze $10,9,9,\dots,9$ si ha $F_2=100+10\cdot81=910$; con frequenze $90,1,\dots,1$ si ha $F_2=8100+10=8110$.

Il docente sottolinea la differenza con lo sketch visto per la frequenza di un **singolo** elemento (dato un elemento, stimarne la frequenza): $F_2$ è un indice **globale** della distribuzione, e lo sketch deve funzionare per qualunque stream.
### La prima variante dell'algoritmo AMS
> [!quote] Algoritmo AMS, prima variante (slide ch04-streams2, pp. 40-41)
> Lo stream $I=I[1,\dots,L]$ ha lunghezza $L$ nota (l'ipotesi si rilassa in seguito). Si mantengono $k$ variabili aleatorie indipendenti e identicamente distribuite $X_1,\dots,X_k$; ciascuna $X$ ha due campi:
> - si sceglie un istante $t$ **uniformemente a caso** tra le posizioni dello stream, cioè ogni posizione con probabilità $\frac1L$;
> - $X.el:=i$ dove $i=I[t]$, l'elemento che si trova in quella posizione;
> - $X.val:=c$, il numero di occorrenze di $i$ nel sotto-stream $I[t,\dots,L]$, cioè dalla posizione $t$ (inclusa) in poi: le occorrenze **future**.
>
> **Output** per una singola variabile: $S=f(X)=L\,(2c-1)$. Con $k$ variabili si restituisce la media $S=\frac1k\sum_{j=1}^kf(X_j)$.

Ad esempio, se viene scelta la posizione 36 e $x_{36}=4$, da lì in poi si conta ogni occorrenza di 4. Ogni $X_j$ richiede un **contatore** in memoria, quindi il numero $k$ va limitato (slide p. 40). Se due posizioni scelte contengono lo stesso elemento, i due contatori contano lo stesso valore ma a partire da istanti diversi, quindi sono sicuramente diversi.

Il valore $c$ è una variabile aleatoria generata dall'algoritmo: dipende in modo deterministico dalla posizione casuale scelta.

```pseudo
\begin{algorithm}
\caption{AMS-F2-Posizioni($I[1..L], k$)}
\begin{algorithmic}
\For{$j \gets 1$ \textbf{to} $k$}
	\State scegli $t_j$ uniformemente in $\{1,\dots,L\}$ \Comment{scelte indipendenti}
	\State $X_j.val \gets 0$
\EndFor
\For{$t \gets 1$ \textbf{to} $L$}
	\For{$j \gets 1$ \textbf{to} $k$}
		\If{$t = t_j$}
			\State $X_j.el \gets I[t]$
		\EndIf
		\If{$t \geq t_j$ \textbf{and} $I[t] = X_j.el$}
			\State $X_j.val \gets X_j.val + 1$
		\EndIf
	\EndFor
\EndFor
\State \Return $\frac1k\sum_{j=1}^{k} L\,(2\,X_j.val - 1)$
\end{algorithmic}
\end{algorithm}
```
(Lo pseudocodice è una nostra formalizzazione della descrizione a parole delle slide.)

> [!warning] Da verificare: l'intervallo di $t$
> La slide p. 41 (uguale nel vecchio deck) scrive $1\leq t<L$, ma l'analisi (p. 42) usa la probabilità $\frac1L$ su tutte le posizioni $1,\dots,L$: va letto $1\leq t\leq L$ *(nostra aggiunta)*.

#### Lo stimatore è non distorto
> [!quote] Teorema (slide ch04-streams2, pp. 42-44)
>
> $$\mathbb{E}[S]=\mathbb{E}\big[L\,(2c-1)\big]=\sum_i m_i^2=F_2$$

**Dimostrazione.**
1. Ogni posizione $t$ è scelta con probabilità $\frac1L$; se $c(t)$ è il contatore che si ottiene scegliendo $t$, per definizione di valore atteso

$$\mathbb{E}\big[L\,(2c-1)\big]=\sum_{t=1}^L\frac1L\cdot L\,\big(2c(t)-1\big)=\sum_{t=1}^L\big(2c(t)-1\big)\qquad(*)$$

Ora $c(t)$ è una funzione deterministica di $t$: resta solo da **contare**.
2. Si fissa un valore $a$ dell'universo e siano $j(1)<j(2)<\dots<j(m_a)$ le posizioni in cui $a$ compare nello stream. Scegliendo la prima occorrenza si contano tutte le occorrenze di $a$, scegliendo la seconda tutte tranne una, e così via:

$$c\big(j(1)\big)=m_a,\quad c\big(j(2)\big)=m_a-1,\quad\dots,\quad c\big(j(m_a)\big)=1\qquad(**)$$

3. La somma $(*)$ è ordinata per **tempo**: somma il contributo del primo elemento dello stream, poi del secondo, chiunque sia ($a$, $b$, $c$, …). Per la proprietà commutativa la si può riordinare per **valore**: fissato $a$, si raccolgono tutti gli addendi dovuti alle occorrenze di $a$, poi quelli di $b$, e così via. I valori che non compaiono contribuiscono 0. Usando $(**)$, i contributi delle occorrenze di $a$, dall'ultima alla prima, sono $1,3,5,\dots,2m_a-1$:

$$(*)=\sum_a\sum_{z=1}^{m_a}(2z-1)$$

4. La somma interna è la somma dei primi $m_a$ dispari:

$$\sum_{z=1}^{m_a}(2z-1)=2\cdot\frac{m_a(m_a+1)}2-m_a=m_a^2$$

quindi $\mathbb{E}[S]=\sum_am_a^2=F_2$. $\blacksquare$

Con $k$ copie la media ha lo stesso valore atteso, per la [linearità](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Linearit%C3%A0%20del%20valore%20atteso).

> [!warning] Refusi nelle slide (p. 42)
> - Nella seconda riga di $(*)$ la slide lascia la $L$ davanti a $(2c(i)-1)$: il docente fa notare che $\frac1L$ ed $L$ si semplificano e chiede di correggerla.
> - Nella somma $\sum_{z=1}^{m_a}(2j-1)$ l'indice è scritto una volta $z$ e una volta $j$: sono la stessa cosa, chiamateli entrambi $z$ o entrambi $j$.
> - Nelle slide pp. 43-44 la lunghezza dello stream si chiama $n$ invece di $L$ (lo dice la nota a margine: *we are assuming stream has length $n$*).
>
> A lezione la somma del punto 4 è stata chiamata "serie armonica" e poi "serie geometrica": è la somma dei primi $m_a$ numeri dispari, calcolata con la formula di Gauss *(nostra aggiunta)*.

Il docente insiste sulle **due idee** della dimostrazione: contare gli addendi non più rispetto al tempo ma rispetto ai **valori**, e osservare che l'$i$-esima occorrenza di $a$ contribuisce con le occorrenze rimaste ($m_a$, $m_a-1$, …, 1). Se lo stimatore fosse solo $c$ si sommerebbero gli $m_a$ decrescenti; il $2$ e il $-1$ servono a far tornare il quadrato.

Su domanda di uno studente, il docente ha ripreso il disegno della slide p. 43: nello stream $a\,a\,b\,b\,b\,a\,b\,\dots\,a$ le occorrenze di $a$ sono nelle posizioni 1, 2, 6, …, e $c_1=m_a$, $c_2=m_a-1$, $c_3=m_b$.

> [!info] Dalle slide ch04-streams2 (pp. 45-47; non visto a lezione)
> Lo stesso algoritmo stima $F_k$ cambiando solo la funzione dell'output: $n\,(c^k-(c-1)^k)$, perché la somma telescopica $\sum_{c=1}^m\big(c^k-(c-1)^k\big)=m^k$. Per $k=2$ si ritrova $2c-1=c^2-(c-1)^2$; per $k=3$ si usa $n\,(3c^2-3c+1)$ (p. 45). La p. 46 osserva che in pratica si prendono quante più copie indipendenti entrano in memoria, se ne fanno medie a gruppi e poi la mediana delle medie (è il mean+median più sotto; per Flajolet-Martin la p. 34 indicava l'ordine opposto, mediane dei gruppi e poi media), e pone il problema che gli stream reali non finiscono ($L$ non è noto). La p. 47 lo risolve così: (1) $L$ si tiene a parte e in ogni $X$ si mantiene solo il contatore; (2) se si possono tenere solo $k$ contatori, si usa il campionamento a dimensione fissa (il reservoir sampling): le prime $k$ posizioni si prendono tutte, la $L$-esima ($L>k$) si sceglie con probabilità $\frac kL$ e, se scelta, sostituisce una variabile $X$ scelta uniformemente, così che ogni istante iniziale sia selezionato con probabilità $\frac kL$.

Un solo stimatore non distorto non basta: in media va bene, ma la probabilità che una singola esecuzione sia lontanissima dal valore cercato può essere grande (la varianza può essere enorme). Si prendono allora $k$ posizioni indipendenti e se ne fa la media. Per capire **quante** copie servono si passa alla seconda variante dell'algoritmo, con funzioni hash, e a due strumenti generali: il mean+median trick e le funzioni 4-wise indipendenti.

> [!question] Domanda tipica d'esame
> Descrivi la prima variante dell'algoritmo AMS e dimostra che $\mathbb{E}[L(2c-1)]=F_2$. Traccia: nello stream $a,b,a,a$ ($L=4$, $m_a=3$, $m_b=1$, $F_2=10$) i contatori per $t=1,2,3,4$ sono $c=3,1,2,1$ e gli output $L(2c-1)$ sono $20,4,12,4$; la media sui quattro casi equiprobabili è $\frac{40}4=10=F_2$. Raggruppando per valore: $a$ contribuisce $5+3+1=9=3^2$, $b$ contribuisce $1=1^2$. *(esempio nostro)*
### Il problema e la garanzia di approssimazione
Le slide AMS usano quasi la stessa notazione (slide p. 3): stream $x_1,\dots,x_m$ di elementi dell'universo $[n]=\{1,\dots,n\}$, e per ogni $y\in[n]$

$$f_y=\sum_{i=1}^m\mathbb{1}_{\{x_i=y\}},\qquad\mathbf f=(f_1,\dots,f_n),\qquad F_p=\sum_{y=1}^nf_y^p\ (p>0)$$

quindi $f_y$ corrisponde a $m_i$ della prima parte e $m$ alla lunghezza $L$.

Il **vettore delle frequenze** $\mathbf f$ non dipende dall'**ordine** in cui arrivano gli elementi: le sue componenti seguono l'ordine dell'universo, non quello dello stream. Il docente raccomanda di non confondere i due ordini. Fissato $m$, stream e vettore delle frequenze determinano gli stessi $F_p$, e il docente ne parla in modo intercambiabile.

$F_2=\sum_yf_y^2=\|\mathbf f\|_2^2$ è il quadrato della norma $L_2$ (la norma euclidea è $\sqrt{F_2}$, slide p. 3). Senza vincoli di spazio basta mantenere tutto il vettore, aggiornandolo a ogni elemento: un contatore per ogni elemento dell'universo, ciascuno al più $m$, cioè $O(n\log(m+1))$ bit. È lo spazio **deterministico** per calcolare $F_p$ esattamente; l'obiettivo è stimare $F_2$ in una sola passata senza memorizzare il vettore.
#### $F_2$ e $\widehat F_2$: chi è aleatorio
Il docente avverte che queste domande le farà **all'orale**, e vanno risposte subito (i conti si possono sbagliare, i ruoli no): leggendo algoritmi ed enunciati bisogna sapere chi sono $\varepsilon$, $\delta$, $F_2$ e $\widehat F_2$. Saper distinguere il ruolo di ogni variabile è "il cuore del corso", dal min-hashing all'ultimo stimatore (vedi anche [02 - Algoritmi randomizzati e probabilità > Variabili aleatorie e valori deterministici](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Variabili%20aleatorie%20e%20valori%20deterministici)).
- $F_2$ è il **target**: fissata l'istanza (lo stream), è un valore **deterministico**, sconosciuto, che dipende solo dall'input. Nell'analisi lo si tratta come noto, ma l'algoritmo non lo conosce (come un algoritmo per il minimo albero ricoprente non può basarsi sul conoscerlo già).
- $\widehat F_2$ è l'**output** dell'algoritmo: se l'algoritmo usa casualità è una **variabile aleatoria**, che dipende dalle scelte casuali. Fissati tutti i bit casuali di un'esecuzione diventa anch'esso un numero.

Della distribuzione di $\widehat F_2$ interessano due cose: il **valore medio** (lo stimatore è *unbiased* se $\mathbb{E}[\widehat F_2]=F_2$, ed è il primo passo da fare con un nuovo stimatore) e la **varianza**.

> [!quote] Garanzia di approssimazione (slide p. 4)
> Dati $0<\varepsilon<1$ e $0<\delta<1$, si cerca una variabile aleatoria $\widehat F_2$ tale che
>
> $$\Pr\big(|\widehat F_2-F_2|>\varepsilon F_2\big)\leq\delta$$
>
> cioè, con probabilità almeno $1-\delta$, $(1-\varepsilon)F_2\leq\widehat F_2\leq(1+\varepsilon)F_2$.
> - $\varepsilon$ è l'**errore relativo** tollerato;
> - $\delta$ è la massima **probabilità di fallimento**;
> - lo stream è fissato indipendentemente dalla casualità dello sketch; se è vuoto si restituisce 0.

Entrambi i parametri li sceglie l'utente. Ad esempio con $\varepsilon=\delta=\frac13$ si chiede che lo stimatore non superi il valore vero di più di un terzo né scenda sotto di più di un terzo, con probabilità di fallire al più un terzo. Più l'utente è esigente (più $\varepsilon$ e $\delta$ sono piccoli), più cresce il numero $k$ di **copie indipendenti** dello stimatore, e con esso lo spazio dello sketch (oltre al tempo). La domanda fondamentale è: quanto grande deve essere $k$, in funzione di $\varepsilon$ e $\delta$?
### La tecnica mean+median
Lo strumento è la [disuguaglianza di Chebyshev](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Disuguaglianza%20di%20Chebyshev), che però richiede, oltre al valore atteso, un **bound sulla varianza**: senza limitare la varianza non si dimostra nessun risultato di concentrazione. Uno studente chiede del [bound di Chernoff](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#I%20bound%20di%20Chernoff): verrà usato, ma richiede ipotesi troppo forti, cioè variabili **completamente indipendenti**, che a volte costa troppo ottenere. Ci si accontenta allora, ad esempio, della 4-wise independence, che basta a limitare la varianza e ad applicare Chebyshev. Nella tecnica si usano entrambi:
- nella **media aritmetica**, la varianza e Chebyshev (con indipendenza a coppie o a quattro);
- nella **mediana** delle medie, Chernoff.

La tecnica è **generale**: si applica a qualunque stimatore non distorto di cui si sappiano dare il valore medio $\mu$ e un bound sulla varianza.
#### Da uno stimatore a una buona approssimazione
> [!quote] Ipotesi (slide p. 5)
> $X$ è uno stimatore di una quantità $\mu>0$ con
>
> $$\mathbb{E}[X]=\mu,\qquad\mathrm{Var}(X)\leq C\mu^2$$
>
> per una costante nota $C>0$. La prima proprietà è la non distorsione; la seconda controlla la dispersione rispetto alla scala di $\mu$: la varianza cresce, ma al più **quadraticamente** nel valore atteso.

Per Chebyshev, con $a=\varepsilon\mu$:

$$\Pr\big(|X-\mu|>\varepsilon\mu\big)\leq\frac{\mathrm{Var}(X)}{\varepsilon^2\mu^2}\leq\frac{C\mu^2}{\varepsilon^2\mu^2}=\frac C{\varepsilon^2}$$

L'ipotesi sulla varianza è scelta apposta: Chebyshev divide per $\mu^2$, e il $\mu^2$ della varianza si semplifica. Resta $\frac C{\varepsilon^2}$, che dipende solo da una costante assoluta e da $\varepsilon$: è il "$\delta$" che si ottiene. Ma con **una sola copia** il bound è inutile: con $\varepsilon=\frac1{10}$ e, ad esempio, $C=20$, si ottiene $\frac{20}{1/100}=2000$, una "probabilità" maggiore di 1 che non dice niente.
#### Mean trick: ridurre la varianza
Si prendono $s$ copie **indipendenti** $X_1,\dots,X_s$ di $X$ e la loro media

$$Y=\frac1s\sum_{i=1}^sX_i$$
> [!quote] Mean trick (slide pp. 6-7)
> Per la linearità del valore atteso e l'indipendenza delle copie:
>
> $$\mathbb{E}[Y]=\frac1s\sum_{i=1}^s\mathbb{E}[X_i]=\mu,\qquad\mathrm{Var}(Y)=\frac1{s^2}\sum_{i=1}^s\mathrm{Var}(X_i)=\frac{\mathrm{Var}(X)}s\leq\frac{C\mu^2}s$$
>
> e quindi, per Chebyshev,
>
> $$\Pr\big(|Y-\mu|>\varepsilon\mu\big)\leq\frac{\mathrm{Var}(Y)}{\varepsilon^2\mu^2}\leq\frac C{s\varepsilon^2}$$
>
> Con $s=\max\{1,\lceil3C/\varepsilon^2\rceil\}$ si ha $\Pr(|Y-\mu|>\varepsilon\mu)\leq\frac13$: bastano $O(\varepsilon^{-2})$ copie per avere successo con probabilità almeno $\frac23$.

Passo per passo:
1. La media resta non distorta: il valore medio della somma è la somma dei valori medi, diviso $s$.
2. Per la varianza si usa che la varianza di una somma di variabili **indipendenti** è la somma delle varianze ([02 - Algoritmi randomizzati e probabilità > Varianza](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Varianza); basta l'indipendenza a coppie) e che $\mathrm{Var}(aX)=a^2\mathrm{Var}(X)$, da cui il fattore $\frac1{s^2}$.
3. Le $X_i$ sono identicamente distribuite, quindi ogni varianza è $\mathrm{Var}(X)\leq C\mu^2$.

È la stessa idea della [legge dei grandi numeri](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Media%20di%20pi%C3%B9%20campioni%20e%20legge%20dei%20grandi%20numeri): la media conserva il valore atteso e **riduce la varianza di un fattore $s$**, che diventa una "manopola" dell'algoritmo. L'esempio del docente: per stimare la frazione di 1 in una sequenza di bit indipendenti con probabilità $\frac12$, un elemento a caso è già uno stimatore non distorto; per avere più fiducia se ne prendono $k$ e si divide per $k$ il numero di 1 visti.

> [!warning] Perché non basta la media (slide p. 7)
> Per avere direttamente probabilità di fallimento $\delta$ con Chebyshev serve $\frac C{s\varepsilon^2}\leq\delta$, cioè $s=O\!\left(\frac1{\varepsilon^2\delta}\right)$: la dipendenza da $\frac1\delta$ è **lineare**. Se al posto di $\frac13$ si vuole $\frac14$ servono il quadruplo di $\frac1{\varepsilon^2}$ copie, e così via. Questo perché non si sta sfruttando l'indipendenza completa delle copie. La mediana migliora la dipendenza da $\delta$.

Chernoff non si può applicare direttamente alla media aritmetica: i bound visti sono per variabili **binarie**, mentre qui le $X_i$ sono valori reali. Con valori reali gli **outlier** (valori che sbagliano di moltissimo) possono spostare la media in modo devastante. La mediana, invece, ordinati i valori, resta al centro anche se gli estremi sono lontanissimi, purché molti valori siano vicini.
#### Median trick: amplificare la probabilità di successo
Si costruiscono $r$ medie indipendenti $Y_1,\dots,Y_r$, **$r$ dispari**, ciascuna su $s$ copie **nuove** di $X$, e si restituisce la mediana:

$$\widehat\mu=\mathrm{med}(Y_1,\dots,Y_r),\qquad I=\big[(1-\varepsilon)\mu,\,(1+\varepsilon)\mu\big]$$

Le copie formano una **matrice** con $r$ righe e $s$ colonne di campioni tutti indipendenti: su ogni riga si fa la media, $Y_j=\frac1s\sum_{i=1}^sX_{j,i}$, e delle $r$ medie si prende la mediana (non la media, altrimenti si tornerebbe a una media unica). In totale l'algoritmo fa $k=rs$ copie indipendenti. Ordinate le medie in modo non decrescente, $Y_{(1)}\leq\dots\leq Y_{(r)}$, la mediana è quella centrale, in posizione $\frac{r+1}2$ (a lezione scritta "$\frac r2+1$").

L'intervallo $I$ è quello **buono** (*good*): un esperimento (una riga) va bene se la sua media cade in $I$, e male (*bad*) se cade a sinistra o a destra. Se **più della metà** delle medie sta in $I$, anche la mediana sta in $I$ (slide p. 8).

> [!example] Mediana e outlier (slide p. 8)
> Con $\varepsilon=0{,}1$ e medie ordinate $0{,}2\mu,\ 0{,}98\mu,\ \mu,\ 1{,}03\mu,\ 4\mu$: la prima e l'ultima sono fuori da $I=[0{,}9\mu,1{,}1\mu]$, le tre centrali dentro. La mediana è $\mu$, anche se l'outlier $4\mu$ è lontanissimo (la media dei cinque valori sarebbe $1{,}442\mu$, fuori da $I$, *nostra aggiunta*).

> [!quote] Median trick (slide p. 9)
> Se ogni $Y_j$ soddisfa $\Pr(Y_j\notin I)\leq\frac13$ e le $Y_j$ sono indipendenti, allora
>
> $$\Pr(\widehat\mu\notin I)\leq e^{-r/18}$$
>
> e scegliendo $r$ come il più piccolo intero dispari positivo con $r\geq18\ln(1/\delta)$ si ha $\Pr(\widehat\mu\notin I)\leq\delta$.

**Dimostrazione.**
1. Per ogni riga $j$ si definisce l'indicatrice $B_j=\mathbb{1}_{\{Y_j\notin I\}}$, che vale 1 quando la $j$-esima media "va male". Per il mean trick $\Pr(B_j=1)\leq\frac13$: ogni riga è come una moneta che ha successo con probabilità almeno $\frac23$. Le $B_j$ sono **indipendenti** perché le righe usano copie indipendenti.
2. Sia $B=\sum_{j=1}^rB_j$ il numero di righe cattive: $\mathbb{E}[B]\leq\frac r3$.
3. Se la mediana è fuori da $I$, per esempio a sinistra, allora la mediana e tutte le medie più piccole, cioè almeno metà delle righe, sono a sinistra di $I$ (lo stesso a destra). Quindi $\widehat\mu\notin I$ implica $B\geq\frac r2$.
4. Siccome $\mathbb{E}[B]\leq\frac r3$, l'evento $B\geq\frac r2$ implica $B-\mathbb{E}[B]\geq\frac r2-\frac r3=\frac r6$. Per la disuguaglianza di **Hoeffding** (forma additiva del bound di Chernoff per indicatrici indipendenti, $\Pr(B-\mathbb{E}[B]\geq t)\leq e^{-2t^2/r}$):

$$\Pr(\widehat\mu\notin I)\leq\Pr\left(B\geq\frac r2\right)\leq\Pr\left(B-\mathbb{E}[B]\geq\frac r6\right)\leq\exp\left(-\frac{2(r/6)^2}r\right)=e^{-r/18}$$

5. $e^{-r/18}\leq\delta$ equivale a $r\geq18\ln(1/\delta)$. $\blacksquare$

> [!warning] Da verificare: il passaggio "un terzo alla $r$"
> A lezione il docente, a voce, ha detto che la probabilità che almeno metà degli esperimenti vada male è "minore o uguale di un terzo alla $r$". Non è corretto così: $\left(\frac13\right)^r$ maggiora la probabilità che falliscano **tutte** le righe, non almeno metà. Il bound giusto è quello di Chernoff-Hoeffding della slide, $e^{-r/18}$, comunque esponenziale in $r$ *(nostra aggiunta)*. Il docente ha poi concluso proprio con Chernoff.

> [!info] Costanti diverse nelle note di Prezza *(nostra aggiunta)*
> Il teorema 2.2.9 delle note di Prezza (median trick) usa la forma $e^{-k^2/(2t)}$ del bound additivo e ottiene $e^{-t/72}$, cioè $t=72\ln(1/\delta)$ medie; la slide, con Hoeffding, ottiene $e^{-r/18}$. Cambia solo la costante: in entrambi i casi il numero di righe è $O(\log(1/\delta))$.

Il guadagno: con la sola media il numero di copie cresceva come $\frac1\delta$; con la mediana il numero di **righe**, l'unica dimensione che dipende da $\delta$, cresce come $\log\frac1\delta$. Le colonne restano $O(\varepsilon^{-2})$. In sintesi: **la media concentra rispetto a $\varepsilon$ grazie a Chebyshev, la mediana elimina gli outlier grazie a Chernoff.**
#### Il risultato generale
> [!quote] Principio mean+median (slide p. 10, cfr. corollario 2.2.10 delle note di Prezza)
> Se $\mathbb{E}[X]=\mu>0$ e $\mathrm{Var}(X)\leq C\mu^2$ con $C$ costante, la mediana di $r$ medie di $s$ copie indipendenti di $X$ è un'approssimazione $(1\pm\varepsilon)$ di $\mu$ con probabilità almeno $1-\delta$:
>
> $$\underbrace{X_{j,1},\dots,X_{j,s}}_{\text{copie indipendenti}}\longrightarrow Y_j=\frac1s\sum_{i=1}^sX_{j,i}\quad(j=1,\dots,r),\qquad Y_1,\dots,Y_r\longrightarrow\mathrm{med}(Y_1,\dots,Y_r)$$
>
> Numero totale di copie: $sr=O\big(\varepsilon^{-2}(1+\ln(1/\delta))\big)$, che per $\delta\leq\frac12$ si scrive di solito $O(\varepsilon^{-2}\log(1/\delta))$.

Tutta l'analisi usa **solo** le due proprietà dello stimatore, valore medio e bound sulla varianza: ogni volta che valgono, "un bravo statistico" sa di poter applicare questo strumento. Il docente lo contrappone ai "pseudo data scientist" che non sanno calcolare la varianza e scelgono il numero di copie a occhio ("20, 60…"). Il docente lo paragona al min-hashing, dove pure c'erano due parametri (presumibilmente le $b$ bande di $r$ righe della [tecnica delle bande](03%20-%20Ricerca%20di%20oggetti%20simili.md#La%20tecnica%20delle%20bande); il riferimento a lezione è poco chiaro nella registrazione).

Su domanda di uno studente: $s$ e $r$ si fissano **prima** dell'esecuzione, appena l'utente fornisce $\varepsilon$ e $\delta$; da lì l'algoritmo ha tutti i parametri, e il bound $\mathbb{E}[B]\leq\frac r3$ dell'analisi vale perché $s$ è noto. Nella prima variante di AMS, ad esempio, il programmatore chiede all'utente $\varepsilon$ e $\delta$: il numero di posizioni da campionare è una costante per $\frac1{\varepsilon^2}$ (con $\varepsilon=\frac1{40}$, dell'ordine di $40^2$) per $\log\frac1\delta$ (con $\delta=\frac18$, $\log 8$). Le $k$ posizioni, che nell'algoritmo erano tenute come un **vettore**, vanno riorganizzate in una **matrice**: media sulle righe, mediana tra le righe.

> [!question] Domanda tipica d'esame
> Enuncia il mean+median trick e dimostralo: perché la media riduce la varianza di un fattore $s$, quanto vale $s$ per avere errore $\leq\frac13$, perché la mediana fallisce solo se almeno metà delle medie fallisce, e come si ottiene $e^{-r/18}$. Traccia numerica *(nostra)*: con $C=3$, $\varepsilon=0{,}1$ si prende $s=\lceil3C/\varepsilon^2\rceil=900$. Con $\delta=10^{-6}$, $r\geq18\ln10^6\approx248{,}7$, quindi $r=249$: in tutto $sr=224\,100$ copie. Con la sola media servirebbe $s\geq\frac C{\varepsilon^2\delta}=3\cdot10^8$. (Per $\delta$ non piccolo le costanti pesano: con $\delta=0{,}01$ la sola media chiede $30\,000$ copie, il mean+median $900\cdot83=74\,700$.)
### Funzioni hash $k$-wise indipendenti
Il secondo strumento serve per la versione con hashing dell'algoritmo AMS, più efficiente. La nozione di variabili aleatorie $k$-wise indipendenti è già stata vista; ora la si istanzia per una famiglia di funzioni hash con codominio $\{-1,+1\}$: a ogni elemento dell'universo $[n]$ la funzione assegna un **segno** (ad esempio $-1$ all'elemento 27, $+1$ al 47). La nozione si può dare per qualunque codominio. Secondo il docente queste famiglie sono famiglie universali con una proprietà in più, più forte dell'universalità (vedi [04 - Funzioni hash universali > Famiglie universali](04%20-%20Funzioni%20hash%20universali.md#Famiglie%20universali) e l'indipendenza a coppie della [retta casuale](04%20-%20Funzioni%20hash%20universali.md#Seconda%20costruzione%20una%20retta%20casuale)).

**L'intuizione.** Si sceglie $h$ uniformemente nella famiglia e si osserva, ad esempio, $h(a)=+1$. Questo condiziona il valore di $h(b)$ per $b\neq a$? Se la famiglia è $k$-wise indipendente, finché si sono osservati al più $k-1$ valori, il valore su un qualunque altro elemento resta uniforme e indipendente da quelli osservati. Se $h$ fosse **completamente** indipendente si potrebbero fissare tutti gli altri valori del dominio e quello restante resterebbe comunque indipendente.

**Perché non la piena indipendenza.** La famiglia di **tutte** le funzioni da $[n]$ a $\{-1,+1\}$, cioè tutti i $2^n$ vettori di segni, con una scelta uniforme, ha l'indipendenza massima: è come scegliere ogni segno con una moneta indipendente di probabilità $\frac12$. Ma per calcolare $h(a)$ bisogna tenere la tabella: un vettore casuale **incomprimibile** di $n$ bit. Con spazio lineare in $n$ si poteva già tenere il vettore delle frequenze e calcolare $F_2$ esattamente, quindi non si è risolto nulla (lo stesso problema della [funzione perfettamente casuale](04%20-%20Funzioni%20hash%20universali.md#La%20funzione%20perfettamente%20casuale)). La speranza è che una famiglia **4-wise** indipendente si possa rappresentare in molto meno di $O(n)$ spazio.

> [!quote] Definizione (famiglia $k$-wise indipendente, slide p. 11)
> Una famiglia $\mathcal H$ di funzioni da $[n]$ a $\{-1,+1\}$ è **$k$-wise indipendente** se, scelta $h$ uniformemente in $\mathcal H$, per ogni $1\leq t\leq k$, ogni insieme di $t$ chiavi **distinte** $a_1,\dots,a_t$ e ogni $b_1,\dots,b_t\in\{-1,+1\}$:
>
> $$\Pr\big(h(a_1)=b_1,\dots,h(a_t)=b_t\big)=2^{-t}$$
>
> - Per $k=2$ si parla di indipendenza **a coppie** (*pairwise*).
> - Per $k=4$ ogni gruppo di al più quattro chiavi distinte riceve segni uniformi e mutuamente indipendenti.
> - Non si richiede l'indipendenza congiunta di tutti gli $n$ segni.

La forza della definizione sta nei quantificatori universali: **comunque** si scelgano $t\leq k$ chiavi distinte e **comunque** si scelga la sequenza di segni (anche con ripetizioni, ad esempio $+1,+1,-1$ per $t=3$), la probabilità è esattamente $\frac1{2^t}$, come se ogni chiave lanciasse una moneta indipendente. Una funzione completamente casuale soddisfa la condizione per ogni $t$ fino a $n$; qui ci si restringe a $t\leq k$.
#### Identità utili per i segni casuali
> [!quote] Proprietà (slide p. 12)
> Per ogni $a\in[n]$:
>
> $$\mathbb{E}[h(a)]=\tfrac12(+1)+\tfrac12(-1)=0,\qquad h(a)^2=h(a)^4=1$$
>
> Per $a\neq b$, l'indipendenza a coppie dà
>
> $$\mathbb{E}[h(a)h(b)]=\mathbb{E}[h(a)]\,\mathbb{E}[h(b)]=0$$
>
> Più in generale, con la 4-wise independence, se $a_1,\dots,a_t$ sono distinte e $1\leq t\leq4$:
>
> $$\mathbb{E}\left[\prod_{i=1}^th(a_i)\right]=\prod_{i=1}^t\mathbb{E}[h(a_i)]=0$$

- Il valore atteso è 0 perché ogni chiave va in $+1$ o $-1$ con probabilità $\frac12$.
- Il docente si corregge a lezione: $h(a)^2=1$ e $h(a)^4=1$ non solo in media ma **deterministicamente**, per ogni scelta di $h$, perché ogni potenza pari di $\pm1$ vale 1.
- Per il prodotto di due chiavi distinte si usa il fatto (prima parte del corso, [02 - Algoritmi randomizzati e probabilità > Varianza](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Varianza)) che per variabili indipendenti il valore atteso del prodotto è il prodotto dei valori attesi; la linearità invece vale sempre. Qui basta l'indipendenza a coppie, e il risultato è $0\cdot0=0$.
- Per prodotti fino a 4 chiavi distinte con la 4-wise independence si porta fuori la produttoria: ogni fattore ha media 0, e il prodotto vale 0.

Uno studente chiede se con la sola indipendenza a coppie si possa fattorizzare anche il prodotto di tre segni. No: osservati due valori, il terzo può essere fortemente correlato a essi, e non si può portare fuori il valore atteso. Con le coppie invece osservare un valore non dice nulla sull'altro.

> [!warning] Chiavi uguali (slide p. 12)
> Due occorrenze della **stessa** chiave hanno lo **stesso** segno, non due segni indipendenti: le identità sui prodotti valgono per chiavi **distinte**. Se nel prodotto una chiave compare due volte, il suo fattore vale $h(a)^2=1$.

> [!question] Domanda tipica d'esame
> Definisci una famiglia $k$-wise indipendente da $[n]$ a $\{-1,+1\}$. Perché non si usa una funzione completamente casuale? Calcola $\mathbb{E}[h(a)]$, $h(a)^2$, $\mathbb{E}[h(a)h(b)]$ per $a\neq b$ e $\mathbb{E}[h(a)h(b)h(c)h(d)]$ per chiavi distinte, dicendo che tipo di indipendenza serve in ciascun caso.
### Prossimi passi
Giovedì (03/12/2026) si riprende dalla slide p. 13: esistono famiglie 4-wise indipendenti molto efficienti (polinomi di grado 3 su un campo finito, $O(\log n)$ bit per funzione e valutazione in tempo costante), di cui si darà solo l'enunciato, senza dimostrazione, come già fatto per le [funzioni hash universali](04%20-%20Funzioni%20hash%20universali.md). Poi la seconda variante dell'algoritmo AMS (*tug of war*, pp. 15-17): un contatore $z\gets z+h(x_i)$ e lo stimatore $z^2$, con la dimostrazione che $\mathbb{E}[z^2]=F_2$ (lemma 5.6.1, basta l'indipendenza a coppie) e l'analisi della varianza $\mathrm{Var}(z^2)\leq3F_2^2$ (lemma 5.6.2, dove serve la 4-wise independence), che permette di applicare il mean+median trick con $C=3$ (pp. 18-32).
## AMS con funzioni hash 4-wise indipendenti
Lezione 18 (03/12/2026), slide AMS_F2_estimator_slides_11_2026, pp. 13-34: la seconda variante dell'algoritmo AMS (**AMS2**, nelle note di Prezza *tug of war*), che stima $F_2$ con un solo contatore $z=\sum_ih(x_i)$ e una funzione hash $h:[n]\to\{-1,+1\}$ **4-wise indipendente**. Si dimostra che $z^2$ è uno stimatore non distorto di $F_2$ e che $\mathrm{Var}(z^2)\leq3F_2^2$, si applica il **mean+median trick** con $C=3$, si analizzano spazio e tempo, e si passa dalla stima di $F_2$ a quella della **norma euclidea** $\|\mathbf f\|_2$.

> [!warning] Ricostruita dalle slide
> Di questa lezione non c'è registrazione. Argomenti e data sono **certi**: vengono dal diario ufficiale del docente (nuova versione AMS2 con hash 4-wise indipendenti, stimatore *unbiased*, "sketch della prova" del bound sulla varianza, performance nel modello statico e online per la norma euclidea con means+median). Il contenuto è ricostruito dalle slide, dalla p. 13, da cui il docente aveva detto che avrebbe ripreso. Manca ciò che ha detto a voce: commenti, domande, quali passaggi ha davvero svolto. Del bound sulla varianza il diario dice solo "sketch"; le slide pp. 21-28 lo dimostrano per intero, e qui è riportato completo.

La notazione è quella della [lezione 17](#Il%20problema%20e%20la%20garanzia%20di%20approssimazione): stream $x_1,\dots,x_m$ su $[n]$, frequenze $f_y$, $F_p=\sum_yf_y^p$.
### Le funzioni hash 4-wise indipendenti esistono e costano poco
La definizione e le identità sui segni sono in [05 - Data stream > Funzioni hash $k$-wise indipendenti](#Funzioni%20hash%20k%20-wise%20indipendenti). Restava da sapere se una famiglia 4-wise indipendente si può rappresentare in spazio molto minore di $n$. La risposta è sì, e le slide la danno senza dimostrazione.

> [!quote] Risultato standard: hashing polinomiale (slide p. 13)
> Per ogni $n\geq2$ esiste una famiglia di funzioni $h:[n]\to\{-1,+1\}$ che è 4-wise indipendente, si rappresenta con $O(\log n)$ bit per funzione e si valuta con $O(1)$ operazioni su un campo finito di dimensione $2^{\lceil\log_2n\rceil}$.
>
> **Costruzione.** Si scelgono quattro coefficienti $c_0,c_1,c_2,c_3$ uniformi e indipendenti nel campo $K=\mathbb F_{2^{\lceil\log_2n\rceil}}$ e si pone
>
> $$P(u)=c_0+c_1u+c_2u^2+c_3u^3,\qquad h(y)=(-1)^{L(P(\iota(y)))}$$
>
> dove $\iota:[n]\hookrightarrow K$ è un'iniezione fissata e $L:K\to\mathbb F_2$ è un funzionale lineare non nullo (ad esempio, un bit della rappresentazione).

Non serve quindi memorizzare una tabella di $n$ segni: bastano i quattro coefficienti.

**Costo** (slide p. 14):
- **spazio**: quattro elementi del campo da $\lceil\log_2n\rceil$ bit ciascuno, in tutto $O(\log n)$ bit, compresa la descrizione del campo;
- **valutazione**: con la regola di Horner, $P(u)=c_0+u\,(c_1+u\,(c_2+u\,c_3))$, tre moltiplicazioni e tre somme nel campo, più l'estrazione di un bit;
- **tempo**: $O(1)$ se le operazioni nel campo hanno costo unitario; $O(\log^2n)$ operazioni sui bit con l'aritmetica binaria elementare.

Per $n=1$ basta un solo segno casuale.

> [!info] Perché funziona, in breve *(nostra aggiunta: le slide dicono che per l'analisi di AMS non serve)*
> Fissate $t\leq4$ chiavi distinte, la mappa $(c_0,\dots,c_3)\mapsto(P(u_1),\dots,P(u_t))$ è lineare e suriettiva, perché per $t$ punti distinti passa sempre un polinomio di grado al più $t-1\leq3$. Coefficienti uniformi danno quindi $t$ valori uniformi e indipendenti in $K$. Un funzionale lineare non nullo vale 0 su metà di $K$ e 1 sull'altra metà, quindi i $t$ segni sono uniformi e indipendenti. È la generalizzazione della [retta casuale](04%20-%20Funzioni%20hash%20universali.md#Seconda%20costruzione%20una%20retta%20casuale): grado 1 per l'indipendenza a coppie, grado 3 per quella a quattro.
### L'algoritmo AMS2
> [!quote] Algoritmo AMS2 (slide p. 15; Algorithm 10, *Tug of war*, nelle note di Prezza)
> - **Inizializzazione**: si estrae $h:[n]\to\{-1,+1\}$ da una famiglia 4-wise indipendente e si pone $z\gets0$.
> - **Aggiornamento**: per ogni elemento $x_i$, $z\gets z+h(x_i)$.
> - **Risposta** alla fine dello stream: $X=z^2$.
>
> Si memorizzano solo la funzione hash e un contatore intero **con segno**. La **stessa** $h$ si usa per tutta la passata.

```pseudo
\begin{algorithm}
\caption{AMS2($x_1,\dots,x_m$)}
\begin{algorithmic}
\State estrai $h : [n] \to \{-1,+1\}$ da una famiglia 4-wise indipendente
\State $z \gets 0$
\For{$i \gets 1$ \textbf{to} $m$}
	\State $z \gets z + h(x_i)$
\EndFor
\State \Return $z^2$
\end{algorithmic}
\end{algorithm}
```

L'immagine del tiro alla fune *(nostra aggiunta)*: $h$ assegna ogni chiave a una delle due squadre, e ogni occorrenza della chiave tira di 1 dalla parte della sua squadra. $z$ è la posizione finale della corda.

Rispetto alla [prima variante](#La%20prima%20variante%20dell%27algoritmo%20AMS) la casualità non sta più nella **posizione** campionata ma nei **segni** assegnati alle chiavi: non serve conoscere la lunghezza dello stream, e ogni elemento contribuisce allo sketch *(nostra aggiunta)*.
#### L'invariante dello sketch
> [!quote] Invariante (slide p. 16)
> Dopo aver letto $j$ elementi il contatore vale
>
> $$z_j=\sum_{i=1}^jh(x_i)=\sum_{y=1}^nf_y^{(j)}h(y)$$
>
> dove $f_y^{(j)}$ è la frequenza della chiave $y$ nel prefisso di lunghezza $j$.

**Dimostrazione** (per induzione su $j$).
1. **Base**: $z_0=0$ e tutte le frequenze iniziali sono 0.
2. **Passo**: arriva la chiave $x_j$. Cambia solo la sua frequenza, $f_{x_j}^{(j)}=f_{x_j}^{(j-1)}+1$, quindi la somma a destra cresce di $h(x_j)$, che è proprio ciò che l'algoritmo aggiunge a $z$. $\blacksquare$

Alla fine dello stream, raggruppando le occorrenze per chiave:

$$z=\sum_{i=1}^mh(x_i)=\sum_{y=1}^nf_y\,h(y)\qquad(\star)$$

È di nuovo il passaggio dal **tempo** ai **valori** usato per la prima variante. Funziona perché due occorrenze della stessa chiave hanno lo stesso segno. Lo sketch è **lineare** nel vettore delle frequenze (slide p. 33).

> [!example] Esempio svolto (slide p. 17)
> Stream $(2,1,2,3,2,1)$, $n=3$, $\mathbf f=(2,3,1)$, $F_2=4+9+1=14$. La funzione estratta assegna $h(1)=+1$, $h(2)=-1$, $h(3)=+1$.
>
> | $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
> |---|---|---|---|---|---|---|---|
> | $x_i$ | – | 2 | 1 | 2 | 3 | 2 | 1 |
> | $h(x_i)$ | – | $-1$ | $+1$ | $-1$ | $+1$ | $-1$ | $+1$ |
> | $z_i$ | 0 | $-1$ | 0 | $-1$ | 0 | $-1$ | 0 |
>
> Questa esecuzione restituisce $z^2=0$, lontano da 14. Non vuol dire che lo stimatore sia distorto: il valore atteso è giusto, ma servono più copie per ridurre la varianza.
### Lo stimatore è non distorto
> [!quote] Lemma 5.6.1 di Prezza (slide p. 18)
>
> $$\mathbb{E}[z^2]=F_2$$
>
> Per questo lemma basta una famiglia **2-wise** indipendente.

**Dimostrazione** (slide pp. 19-20).
1. Da $(\star)$, si sviluppa il quadrato e si separano i termini diagonali ($a=b$) da quelli misti ($a\neq b$):

$$z^2=\left(\sum_{a=1}^nf_ah(a)\right)\left(\sum_{b=1}^nf_bh(b)\right)=\sum_{a=1}^nf_a^2\,h(a)^2+2\sum_{1\leq a<b\leq n}f_af_b\,h(a)h(b)$$

Il fattore 2 c'è perché ogni coppia non ordinata compare due volte nel prodotto, come $(a,b)$ e come $(b,a)$.
2. Le frequenze sono **fissate** (dipendono dall'input, non da $h$), quindi per linearità escono dal valore atteso:

$$\mathbb{E}[z^2]=\sum_{a=1}^nf_a^2\,\mathbb{E}[h(a)^2]+2\sum_{a<b}f_af_b\,\mathbb{E}[h(a)h(b)]$$

3. **Termini diagonali**: $h(a)^2=1$ per ogni scelta di $h$, quindi la prima somma vale $\sum_af_a^2=F_2$.
4. **Termini misti**: per $a\neq b$ i segni $h(a)$ e $h(b)$ sono indipendenti e hanno media 0, quindi $\mathbb{E}[h(a)h(b)]=\mathbb{E}[h(a)]\,\mathbb{E}[h(b)]=0$.
5. Sostituendo, $\mathbb{E}[z^2]=F_2+2\sum_{a<b}f_af_b\cdot0=F_2$. $\blacksquare$
### Il bound sulla varianza
> [!quote] Lemma 5.6.2 di Prezza (slide p. 21)
>
> $$\mathrm{Var}(z^2)\leq3\,\mathbb{E}[z^2]^2=3F_2^2$$

È l'ipotesi $\mathrm{Var}(X)\leq C\mu^2$ del [mean+median trick](#Da%20uno%20stimatore%20a%20una%20buona%20approssimazione), con $\mu=F_2$ e $C=3$.

**Dimostrazione** (slide pp. 21-28).
1. **Riduzione al momento quarto.** Per definizione di varianza e per il lemma precedente

$$\mathrm{Var}(z^2)=\mathbb{E}[z^4]-\mathbb{E}[z^2]^2=\mathbb{E}[z^4]-F_2^2\leq\mathbb{E}[z^4]$$

quindi basta mostrare $\mathbb{E}[z^4]\leq3F_2^2$.
2. **Sviluppo.** Da $(\star)$ e per linearità

$$\mathbb{E}[z^4]=\mathbb{E}\left[\left(\sum_{y=1}^nf_yh(y)\right)^4\right]=\sum_{a,b,c,d\in[n]}f_af_bf_cf_d\,\mathbb{E}[h(a)h(b)h(c)h(d)]$$

La somma è sulle quadruple **ordinate**, con ripetizioni ammesse. Si classificano secondo quante volte compare ogni indice (slide p. 22):

| Molteplicità | Esempio | Valore atteso del prodotto |
|---|---|---|
| $1+1+1+1$ | $a,b,c,d$ distinti | 0 |
| $2+1+1$ | $a,a,b,c$ | 0 |
| $3+1$ | $a,a,a,b$ | 0 |
| $4$ | $a,a,a,a$ | 1 |
| $2+2$ | $a,a,b,b$ | 1 |

I casi sono tutti, perché queste sono le cinque partizioni dell'intero 4 *(nostra aggiunta)*.

3. **Caso 1: almeno un indice compare esattamente una volta** (slide pp. 23-24). Per simmetria sia $a$ diverso da $b,c,d$. Le altre chiavi distinte sono al più tre, quindi per la 4-wise independence $h(a)$ è indipendente dal vettore dei loro segni, e in particolare dal prodotto $h(b)h(c)h(d)$, anche se alcuni di quegli indici coincidono:

$$\mathbb{E}[h(a)h(b)h(c)h(d)]=\mathbb{E}[h(a)]\,\mathbb{E}[h(b)h(c)h(d)]=0$$

Verifica esplicita dei tre tipi, con indici distinti in ogni riga:

$$\begin{aligned}\mathbb{E}[h(a)h(b)h(c)h(d)]&=\mathbb{E}[h(a)]\,\mathbb{E}[h(b)]\,\mathbb{E}[h(c)]\,\mathbb{E}[h(d)]=0\\\mathbb{E}[h(a)^2h(b)h(c)]&=\mathbb{E}[h(b)h(c)]=0\\\mathbb{E}[h(a)^3h(b)]&=\mathbb{E}[h(a)h(b)]=0\end{aligned}$$

Nella seconda e nella terza riga si usano $h(a)^2=1$, $h(a)^3=h(a)$ e la sola indipendenza a coppie.
4. **Caso 2: quattro indici uguali** (slide p. 25). $h(a)^4=1$ deterministicamente, e per ogni chiave $a$ c'è una sola quadrupla $(a,a,a,a)$. Il contributo totale è $\sum_af_a^4=F_4$.
5. **Caso 3: due coppie di indici uguali** (slide p. 26). Fissate due chiavi $a<b$, ogni disposizione contribuisce $f_a^2f_b^2\,\mathbb{E}[h(a)^2h(b)^2]=f_a^2f_b^2$. Le disposizioni sono $\binom42=6$ (si scelgono le due posizioni di $a$): $aabb,\ abab,\ abba,\ baab,\ baba,\ bbaa$. Il contributo totale è

$$6\sum_{1\leq a<b\leq n}f_a^2f_b^2$$

6. **Somma dei casi** (slide p. 27):

$$\mathbb{E}[z^4]=F_4+6\sum_{a<b}f_a^2f_b^2$$

7. **La stessa somma compare in $F_2^2$**:

$$F_2^2=\left(\sum_{a=1}^nf_a^2\right)^2=\sum_{a=1}^nf_a^4+2\sum_{a<b}f_a^2f_b^2=F_4+2\sum_{a<b}f_a^2f_b^2$$

da cui $2\sum_{a<b}f_a^2f_b^2=F_2^2-F_4$.
8. **Conclusione** (slide p. 28). Sostituendo, e usando $F_4\geq0$:

$$\mathbb{E}[z^4]=F_4+3\,(F_2^2-F_4)=3F_2^2-2F_4\leq3F_2^2$$

e quindi $\mathrm{Var}(z^2)\leq\mathbb{E}[z^4]\leq3F_2^2$. $\blacksquare$

> [!info] La varianza esatta (slide p. 28)
> Sottraendo $\mathbb{E}[z^2]^2=F_2^2$ invece di trascurarlo si ottiene un'uguaglianza:
>
> $$\mathrm{Var}(z^2)=2F_2^2-2F_4\leq2F_2^2$$
>
> Il bound vale quindi anche con $C=2$; le slide proseguono con $C=3$. Se nello stream c'è una sola chiave, $F_4=F_2^2$ e la varianza è 0: infatti $z=\pm m$ e $z^2=m^2$ sempre *(nostra aggiunta)*.

#### Dove serve la 4-wise independence
Solo quando le quattro chiavi sono **tutte distinte**, per fattorizzare il valore atteso del prodotto di quattro segni (slide p. 24). In tutti gli altri casi, e nel lemma sul valore atteso, basta l'indipendenza a coppie.

> [!example] Con la sola indipendenza a coppie il bound può fallire *(esempio nostro, verificato al calcolatore)*
> Si prende $n=8$, uno stream in cui ogni chiave compare una volta ($F_2=8$, $F_4=8$) e la costruzione polinomiale su $\mathbb F_8$, enumerando tutti i coefficienti:
> - **grado 3** (4-wise): $\mathbb{E}[z^2]=8$ e $\mathrm{Var}(z^2)=112=2\cdot64-2\cdot8$, come da formula;
> - **grado 1** (solo a coppie): $\mathbb{E}[z^2]=8$ è ancora giusto, ma $\mathrm{Var}(z^2)=448>3F_2^2=192$.
>
> Con il grado 1, se $c_1=0$ (probabilità $\frac18$) tutte le chiavi hanno lo stesso segno e $z^2=64$, altrimenti $z=0$: la media torna, la concentrazione no.

> [!example] Verifica sull'esempio della slide p. 17 *(nostra aggiunta)*
> Con $\mathbf f=(2,3,1)$ e segni completamente casuali, $z=\pm2\pm3\pm1$ dà $z^2\in\{36,16,4,0\}$, ciascuno con probabilità $\frac14$.
> - $\mathbb{E}[z^2]=\frac{36+16+4+0}4=14=F_2$.
> - $\mathbb{E}[z^4]=\frac{1296+256+16+0}4=392$, e con $F_4=16+81+1=98$ la formula dà $3\cdot196-2\cdot98=392$.
> - $\mathrm{Var}(z^2)=392-196=196=2\cdot196-2\cdot98$, sotto il bound $3F_2^2=588$.
>
> La deviazione standard è 14, quanto il valore da stimare: una sola copia non basta.

> [!warning] Refusi nelle note di Prezza (sez. 5.6.1), corretti dalle slide (p. 34)
> - Nelle note le somme con i fattori 2 e 6 sono scritte su $a\neq b$, che letto come coppie **ordinate** conterebbe tutto due volte: vanno intese su $a<b$.
> - In un passaggio le note scrivono $\mathrm{Var}[z^4]\leq\mathbb{E}[z^4]$: la varianza da limitare è $\mathrm{Var}(z^2)$.
### AMS2 con mean+median
I due lemmi sono le ipotesi del [principio mean+median](#Il%20risultato%20generale) con $X=z^2$, $\mu=F_2$, $C=3$ (slide p. 29). I parametri sono

$$s=\left\lceil\frac{3C}{\varepsilon^2}\right\rceil=\left\lceil\frac9{\varepsilon^2}\right\rceil,\qquad r=\text{il più piccolo intero dispari positivo con }r\geq18\ln\frac1\delta$$

```pseudo
\begin{algorithm}
\caption{AMS2-MeanMedian($x_1,\dots,x_m,\varepsilon,\delta$)}
\begin{algorithmic}
\State $s \gets \lceil 9/\varepsilon^2 \rceil$
\State $r \gets$ il più piccolo intero dispari positivo con $r \geq 18\ln(1/\delta)$
\For{$j \gets 1$ \textbf{to} $r$}
	\For{$i \gets 1$ \textbf{to} $s$}
		\State estrai $h_{j,i}$ da una famiglia 4-wise indipendente \Comment{estrazioni indipendenti}
		\State $z_{j,i} \gets 0$
	\EndFor
\EndFor
\For{ogni elemento $x$ dello stream}
	\State $z_{j,i} \gets z_{j,i} + h_{j,i}(x)$ per ogni $j,i$ \Comment{update}
\EndFor
\State $Y_j \gets \frac{1}{s}\sum_{i=1}^{s} z_{j,i}^2$ per ogni $j$ \Comment{query}
\State \Return $\widehat F_2 = \mathrm{med}(Y_1,\dots,Y_r)$
\end{algorithmic}
\end{algorithm}
```

> [!quote] Corollario 5.6.3 di Prezza (slide p. 30)
>
> $$\Pr\big(|\widehat F_2-F_2|>\varepsilon F_2\big)\leq e^{-r/18}\leq\delta$$
>
> con una sola passata e $sr=O(\varepsilon^{-2}\log(1/\delta))$ copie, per $\delta\leq\frac12$.

**Dimostrazione.**
1. In ogni gruppo le copie sono indipendenti, quindi $\mathbb{E}[Y_j]=F_2$ e $\mathrm{Var}(Y_j)\leq\frac{3F_2^2}s$ ([mean trick](#Mean%20trick%20ridurre%20la%20varianza)).
2. Per Chebyshev, e per la scelta $s\geq\frac9{\varepsilon^2}$:

$$\Pr\big(|Y_j-F_2|>\varepsilon F_2\big)\leq\frac{3F_2^2}{s\,\varepsilon^2F_2^2}=\frac3{s\varepsilon^2}\leq\frac13$$

3. Anche i gruppi sono indipendenti tra loro, quindi il [median trick](#Median%20trick%20amplificare%20la%20probabilit%C3%A0%20di%20successo) dà $\Pr(|\widehat F_2-F_2|>\varepsilon F_2)\leq e^{-r/18}\leq\delta$. $\blacksquare$

> [!warning] Due indipendenze diverse *(nostra aggiunta)*
> **Dentro** una copia i segni $h(1),\dots,h(n)$ sono solo 4-wise indipendenti, e basta per la varianza. **Tra** le copie le funzioni $h_{j,i}$ sono estratte in modo completamente indipendente: serve per sommare le varianze e per applicare Chernoff-Hoeffding alla mediana.
### Spazio e tempo
> [!quote] Spazio (slide p. 31)
> In ogni copia $|z_{j,i}|\leq m$, perché ogni elemento sposta il contatore di 1: il contatore richiede $O(\log(m+1))$ bit e la funzione hash $O(\log(n+1))$ bit. In tutto
>
> $$O\left(\frac{1+\log(1/\delta)}{\varepsilon^2}\,\big(\log(n+1)+\log(m+1)\big)\right)\text{ bit}$$

Nel modello word-RAM, con parole abbastanza grandi per contatori, semi e somme dei gruppi, sono $O(sr)$ **parole**. Con $\varepsilon$ e $\delta$ fissati lo spazio cresce solo **logaritmicamente** con l'universo e con la lunghezza dello stream (slide p. 33), contro gli $O(n\log(m+1))$ bit del vettore delle frequenze esatto.

**Tempo** (slide p. 31, con aritmetica a costo unitario):
- **update**: $O(sr)$ valutazioni di hash e somme per ogni elemento, quindi tempo $O(sr)$;
- **query**: $O(sr)$ operazioni per quadrati e somme, più $O(r)$ per la mediana con la selezione in tempo lineare;
- le somme intere dei gruppi si possono confrontare **prima** di dividere per $s$, quindi non serve l'aritmetica in virgola mobile.
#### Modello statico e modello online
Il diario parla di performance "sul modello statico ed online", ma le slide non usano questi termini: danno solo i costi di update e query. La lettura seguente è *nostra*.

| | Statico | Online |
|---|---|---|
| Input | tutto lo stream è disponibile, si risponde una volta alla fine | gli elementi arrivano uno alla volta, una query può arrivare in ogni momento |
| Tempo | $O(m\cdot sr)$ in totale, con una sola passata, più $O(sr)$ per la risposta | $O(sr)$ per ogni update e $O(sr)$ per ogni query |
| Spazio di lavoro | $O(sr)$ parole | $O(sr)$ parole |

Con $\varepsilon$ e $\delta$ costanti, $sr$ è una costante: tempo lineare in $m$ nel caso statico, costante per update e per query nel caso online. L'online funziona perché l'invariante vale per **ogni prefisso**: dopo $j$ elementi $z_j^2$ stima l'$F_2$ del prefisso, e non serve conoscere $m$ in anticipo.

> [!warning] Che cosa garantisce $\delta$ nell'online *(nostra aggiunta)*
> La garanzia vale per ogni **singolo** prefisso fissato, non per tutti insieme. Per avere tutte le $m$ risposte corrette con probabilità almeno $1-\delta$ si può usare lo [union bound](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Richiami%20di%20probabilit%C3%A0) con $\delta'=\frac\delta m$, cioè $r\geq18\ln\frac m\delta$ righe.

> [!info] Aggiornamenti multipli e unione di sketch (note di Prezza, sez. 5.6.1; non nelle slide)
> Dalla linearità seguono due proprietà. Un aggiornamento $f_y\gets f_y+\Delta$ si fa con $z\gets z+\Delta\,h(y)$. Lo sketch della concatenazione di due stream è la **somma** dei due contatori, purché calcolati con la stessa $h$ (Prezza lo lascia come esercizio): $\sum_yf_yh(y)+\sum_yg_yh(y)=\sum_y(f_y+g_y)h(y)$.
### Dalla stima di $F_2$ alla norma euclidea
Siccome $\|\mathbf f\|_2=\sqrt{F_2}$, lo stimatore naturale della norma è $\widehat L=\sqrt{\widehat F_2}$.

> [!quote] Proposizione (slide p. 32)
> Se $\widehat F_2$ soddisfa la garanzia di errore relativo $\varepsilon$, con $0<\varepsilon<1$, allora $\widehat L=\sqrt{\widehat F_2}$ è un'approssimazione $(1\pm\varepsilon)$ di $\|\mathbf f\|_2$, con la **stessa** probabilità di successo.

**Dimostrazione.**
1. Con probabilità almeno $1-\delta$ si ha $(1-\varepsilon)F_2\leq\widehat F_2\leq(1+\varepsilon)F_2$. La radice è crescente, quindi

$$\sqrt{1-\varepsilon}\,\|\mathbf f\|_2\leq\sqrt{\widehat F_2}\leq\sqrt{1+\varepsilon}\,\|\mathbf f\|_2$$

2. Per $0<\varepsilon<1$ vale $\sqrt{1-\varepsilon}\geq1-\varepsilon$, perché la radice di un numero in $(0,1)$ è maggiore del numero, e $\sqrt{1+\varepsilon}\leq1+\varepsilon$, perché la radice di un numero maggiore di 1 è minore del numero (le due motivazioni sono *nostra aggiunta*).
3. Quindi $(1-\varepsilon)\|\mathbf f\|_2\leq\widehat L\leq(1+\varepsilon)\|\mathbf f\|_2$. $\blacksquare$

> [!warning] $\widehat L$ non è uno stimatore non distorto *(nostra aggiunta)*
> $\mathbb{E}[z^2]=F_2$ non implica $\mathbb{E}[|z|]=\sqrt{F_2}$. Nell'esempio con $\mathbf f=(2,3,1)$, $|z|\in\{6,4,2,0\}$ ha media 3, mentre $\|\mathbf f\|_2=\sqrt{14}\approx3{,}74$. Per questo la radice si prende **alla fine**, su $\widehat F_2$: si trasferisce la garanzia di approssimazione, non la non distorsione.

### Riepilogo
| Passo | Risultato | Che cosa serve |
|---|---|---|
| Sketch lineare | $z=\sum_yf_yh(y)$ | stessa $h$ per tutta la passata |
| Valore atteso | $\mathbb{E}[z^2]=F_2$ | indipendenza a coppie |
| Varianza | $\mathrm{Var}(z^2)\leq3F_2^2$ | 4-wise independence |
| Mean+median | $\Pr(\lvert\widehat F_2-F_2\rvert>\varepsilon F_2)\leq\delta$ | copie indipendenti |

(slide p. 33; la terza colonna è completata da noi)

> [!question] Domanda tipica d'esame
> Descrivi AMS2, dimostra che $z^2$ è uno stimatore non distorto di $F_2$ con varianza al più $3F_2^2$, e ricava spazio e tempo per un'approssimazione $(1\pm\varepsilon)$ della norma euclidea con probabilità almeno $1-\delta$. Traccia *(nostra)*:
> 1. $z=\sum_yf_yh(y)$, raggruppando per chiave.
> 2. Quadrato: la diagonale dà $F_2$, i termini misti si annullano (basta l'indipendenza a coppie).
> 3. Quarta potenza: sopravvivono solo $aaaa$ (contributo $F_4$) e le 6 disposizioni di $aabb$; con $2\sum_{a<b}f_a^2f_b^2=F_2^2-F_4$ si ottiene $3F_2^2-2F_4$. Di' **dove** serve la 4-wise independence: nel caso di quattro chiavi distinte.
> 4. Mean+median con $C=3$: $s=\lceil9/\varepsilon^2\rceil$, $r\geq18\ln(1/\delta)$ dispari.
> 5. Costi: $O(sr)$ parole, $O(sr)$ per update e per query; poi la radice.
>
> Numeri: con $\varepsilon=0{,}1$ e $\delta=0{,}01$ si ha $s=900$, $r=83$, cioè $74\,700$ contatori, indipendentemente da $n$ e $m$ (che entrano solo nei bit per contatore e per seme).
### Prossimi passi
Con AMS2 si chiude il deck sul secondo momento. Dalla lezione 19 (10/12/2026) si passa al graph mining e alla link analysis: il problema del Web Information Retrieval e l'algoritmo PageRank, in [06 - PageRank](06%20-%20PageRank.md).
