---
tags:
  - algoritmi-big-data
  - pagerank
  - link-analysis
  - grafi
slide:
  - "ch05-linkanalysis_andy_30-11-23.pdf"
  - "ch05-linkanalysis_andy_II-11-12-23.pdf"
---
# PageRank
## Il web come grafo e l'algoritmo PageRank
Lezione 19 (10/12/2026), slide ch05-linkanalysis_andy_30-11-23 (adattamento di A. Clementi delle slide di Leskovec, Rajaraman e Ullman, mmds.org), pp. 2-42 e 49-70 (saltate le pp. 43-48 sulle catene di Markov; le pp. 72-79 non sono state raggiunte): comincia la **link analysis**, l'analisi dei dati strutturati come **grafo**. Si vedono perché la ricerca sul web basata sul solo contenuto delle pagine è fallita, l'idea di Brin e Page di leggere il web come un grafo diretto in cui un link è una raccomandazione, le equazioni di flusso e la loro forma matriciale $r=Mr$, il **power method**, l'interpretazione con la passeggiata aleatoria, i problemi dei *dead end* e delle *spider trap*, il **teletrasporto** con l'equazione di PageRank e il motivo per cui ogni iterazione costa tempo lineare. I numeri di pagina sono quelli del PDF: dalla p. 49 in poi differiscono da quelli stampati (la p. 63 del PDF è stampata 55).

> [!warning] Da verificare: la versione delle slide
> Le slide che abbiamo sono quelle del 2023. Ordine, esempi e formule coincidono con ciò che si sente nella registrazione, ma il file proiettato potrebbe essere più recente. Differenze notate: nell'esempio delle pagine collegate (pp. 8-9) la slide parla di un corso "on Networks" nel "Gates building" di Stanford, il docente lo racconta con il corso *Algorithms for Big Data* e con il dipartimento di Matematica; la matrice di Google, che nelle slide è $A$, a voce sembra chiamata una volta "$H$".

Il docente avverte che questo argomento è trattato in modo **meno analitico** degli altri: la matematica che c'è dietro (catene di Markov, autovalori, autovettori, convergenza) chiederebbe più tempo e più preparazione, quindi viene accennata, usando alcuni teoremi come scatole nere. La registrazione comincia a frase già iniziata.
### Dati a forma di grafo
Nella mappa dei temi del corso (p. 2) si passa alla colonna *graph data*. Esempi di grafi reali (pp. 3-6):
- le **reti sociali**: i nodi sono le persone, un arco indica un'amicizia (la figura è del grafo di Facebook, 2011);
- i **blog politici**: i nodi sono i blog, un arco è un link da uno all'altro; guardando solo la struttura si vede la **polarizzazione** tra democratici e repubblicani;
- le **citazioni** tra articoli scientifici: senza leggere un solo articolo si vedono dei **cluster**, uno per area scientifica, con nodi che fanno da ponte (*hub*) tra aree diverse; le aree più affini hanno più connessioni tra loro;
- la rete Internet.

Studiare la struttura di questi grafi per estrarne informazione è il **graph mining**. L'obiettivo qui è l'**information retrieval**.

> [!info] Dalle slide, non visto a lezione
> La p. 7 ricorda i sette ponti di Königsberg (Eulero, 1735): tornare al punto di partenza percorrendo ogni arco del grafo una e una sola volta.
### Information retrieval, prima e dopo il web
Il problema è quello delle basi di dati: c'è un insieme enorme di documenti, l'utente fa una **query** ("pannelli solari") che ha un livello logico più alto dei documenti, e il sistema deve restituire i documenti più attinenti. Per farlo ogni pagina non è trattata come una sequenza di caratteri, ma è rappresentata da un insieme di **parole chiave**.

La struttura classica è l'**indice inverso** (*reverse index*), come l'indice analitico in fondo a un libro: per ogni parola chiave, i documenti che ne parlano.

Fino agli anni '90 (pp. 11-12) funzionava, perché i sistemi erano **centralizzati** e abbastanza **statici**: una sola autorità codificava tutti i documenti nello stesso formato, e gli aggiornamenti erano pochi. Il web cambia tutto:

| | Basi di dati classiche | Web |
|---|---|---|
| Dimensione | grande | miliardi di pagine |
| Controllo | un'autorità centrale | nessuno: chiunque pubblica e collega ciò che vuole |
| Formato | omogeneo | nessuna regola comune |
| Evoluzione | qualche aggiornamento al giorno o alla settimana | pagine e link nascono e muoiono ogni secondo |
| Struttura | record | collegamenti ipertestuali |

L'utente si aspetta in meno di un secondo una lista **ordinata**: conta soprattutto l'ordine, perché dopo i primi 10 link quasi nessuno guarda. Il compito (p. 14): dato un insieme $S$ di parole, trovare le pagine web **più rilevanti** per $S$. La difficoltà sta tutta in "più rilevanti": quali sono le prime poche tra milioni?

I primi tentativi (p. 13) sono falliti:
1. le **directory curate a mano** (Yahoo e simili), che classificavano le pagine per contenuto: diventavano subito obsolete;
2. la ricerca basata sulle tecniche standard dell'information retrieval, pensate per collezioni piccole e **affidabili**.

> [!example] Web spam
> Quando sul web arriva il commercio, attirare visite vale denaro. Chi vende magliette può scrivere sulla propria pagina cento volte "covid", magari in testo **trasparente**, durante la pandemia: un motore basato solo sul contenuto mette la pagina in cima ai risultati, e chi cercava notizie sul covid trova magliette a 12 euro. Ogni motore di ricerca basato **solo sul contenuto** è fallito così, tanto che per un periodo si pensò che l'informazione sul web fosse inutilizzabile.
### Com'è fatto un motore di ricerca
Lo schema (p. 15, da Langville e Meyer, 2006) ha questi moduli:
- i **crawler**, agenti che navigano il web, trovano le pagine nuove e segnalano quelle obsolete;
- l'**indexer**, che traduce ogni pagina in una rappresentazione compatta (una firma, uno **sketch** con le parole chiave e il loro peso) e tiene aggiornato l'**indice**: dentro non ci sono le pagine vere;
- il **query engine** (o *query module*), che traduce la richiesta dell'utente in una forma confrontabile con l'indice e ne ricava l'insieme $P$ delle pagine rilevanti per i termini $T$ (p. 17);
- il **ranking module**, che riceve $P$, assegna a ogni pagina un punteggio complessivo e restituisce la lista ordinata (p. 18).

> [!quote] I due punteggi (slide p. 18)
> Il punteggio complessivo di una pagina $p$ combina:
> - il **content score**, che dipende dal contenuto: quante volte vi compaiono le parole della query, se compaiono nel titolo o in grassetto;
> - il **popularity score**, che dipende solo dall'analisi dei link, cioè dalla struttura del grafo diretto del web.

Il content score è manipolabile da chi scrive la pagina ("sono il più bello del mondo, ho battuto tutti i record"). Il popularity score no, perché non è deciso da chi scrive la pagina ma dall'attenzione che le danno le **altre** pagine. Serve soprattutto quando le pagine rilevanti sono migliaia: prima si selezionano le pagine attinenti alla query, poi le si ordina con il popularity score. Una pagina popolarissima che non c'entra con la query non deve comparire.

> [!question] Domanda tipica d'esame
> Quali sono i moduli di un motore di ricerca? Che differenza c'è tra content score e popularity score, e perché il primo da solo non basta sul web?
>
> *Traccia (nostra).* Crawler, indexer e indice, query module, ranking module. Il content score dipende dal testo della pagina, il popularity score solo dal grafo dei link. Il testo lo controlla l'autore, che può barare (parole ripetute in trasparente); i link entranti dipendono dalle altre pagine.
### L'idea di Brin e Page
> [!quote] Definizione (il web come grafo diretto, slide pp. 8-10)
> Il **grafo del web** ha per nodi le pagine e un arco diretto $i\to j$ se la pagina $i$ contiene un link alla pagina $j$.

L'idea arriva nel 1998 da due studenti di Stanford, Sergey Brin e Larry Page. Pagine incomparabili tra loro (in inglese, in arabo, su qualunque argomento) diventano nodi di un unico oggetto matematico. L'importanza di una pagina si ricava dal grafo in tre passi (pp. 20-22 e 26).

1. **Un link è una raccomandazione.** Se la mia pagina punta alla tua, sto votando per te. È plausibile anche psicologicamente: se cerco informazioni sui pannelli solari e trovo una pagina falsa, difficilmente la linkerò. Contano quindi gli archi **entranti**: la pagina di Stanford ne ha 23.400, quella di "Pinco Pallino" (www.joe-schmoe.com nelle slide) uno solo. Allo stesso modo si distinguono il New York Times e il giornaletto di un paese sperduto.
2. **Le raccomandazioni non sono tutte uguali.** In un concorso, la lettera di un premio Turing vale più di quella di uno sconosciuto. Il voto va pesato con l'importanza di chi vota.
3. **Chi raccomanda tutti vale meno.** Se quel premio Turing è generoso e ha scritto 20.000 lettere, il suo peso va **diviso** tra tutte: ciascuna porta $\frac1{20\,000}$ della sua importanza. (La slide 21 fa lo stesso esempio con Obama e 40.000 raccomandazioni.)

> [!quote] Idea di PageRank (slide p. 22)
> Una pagina web è importante se è puntata da altre pagine importanti.

La definizione è **circolare**. L'algebra lineare e la probabilità permettono di darle un senso e di calcolarla. È lo stesso concetto anticipato alla prima lezione ([01 - Introduzione al corso e al data mining > Page ranking](01%20-%20Introduzione%20al%20corso%20e%20al%20data%20mining.md#Page%20ranking)).

> [!example] Punteggi di PageRank (slide p. 27)
> Grafo con 11 nodi, punteggi in percentuale: B 38.4, C 34.3, E 8.1, D 3.9, F 3.9, A 3.3, e cinque nodi piccoli con 1.6 ciascuno.
>
> Il punteggio non è solo una questione di grado entrante. **C** ha un solo arco entrante, ma viene da B, che è molto importante e punta **solo** a C: gli passa quasi tutto il suo punteggio. E, che ha più archi entranti di C, vale molto meno, perché i suoi vengono da nodi poco importanti.

> [!info] Un errore nella figura (nostra aggiunta)
> Nella figura i due nodi piccoli a destra puntano a F. Abbiamo ricalcolato i punteggi con $\beta=0.85$ (il significato di $\beta$ è più avanti) e teletrasporto dai nodi senza uscite: con gli archi disegnati verrebbero E 6.2 e F 6.1. I valori stampati si ottengono esattamente se quei due nodi puntano a **E**. Il messaggio dell'esempio non cambia.
### Le equazioni di flusso
Sia $r_j$ il **rank** (l'importanza) della pagina $j$ e $d_i$ il **grado uscente** della pagina $i$. La pagina $i$ divide il suo rank in parti uguali tra i suoi $d_i$ archi uscenti, e ogni pagina somma i voti che riceve.

> [!quote] Definizione (equazioni di flusso, slide pp. 28-29)
>
> $$r_j=\sum_{i\to j}\frac{r_i}{d_i}\qquad\text{per ogni pagina }j$$

Ad esempio (p. 28), se $j$ è puntato da $i$, che ha 3 archi uscenti, e da $k$, che ne ha 4, allora $r_j=\frac{r_i}3+\frac{r_k}4$. Si ottiene un sistema lineare con un'equazione e un'incognita per ogni pagina.

> [!example] Tre pagine (slide pp. 29-30)
> Archi: $y\to y$, $y\to a$, $a\to y$, $a\to m$, $m\to a$. Le equazioni sono
>
> $$r_y=\frac{r_y}2+\frac{r_a}2\qquad r_a=\frac{r_y}2+r_m\qquad r_m=\frac{r_a}2$$
>
> Non ci sono termini noti, quindi le soluzioni sono infinite, uguali a meno di un fattore di scala. Si aggiunge il vincolo di **normalizzazione** $r_y+r_a+r_m=1$. Dalla prima $r_y=r_a$, dalla terza $r_m=\frac{r_a}2$, quindi $\frac52r_a=1$ e
>
> $$r_y=\frac25,\qquad r_a=\frac25,\qquad r_m=\frac15$$
>
> È ragionevole: $y$ e $a$ ricevono due archi ciascuno, $m$ uno solo, che porta metà del rank di $a$.

Con la normalizzazione la massa totale è 1, e i rank si possono leggere come **probabilità**. L'eliminazione di Gauss risolve gli esempi piccoli, ma sul web ci sono un miliardo di equazioni in un miliardo di incognite: serve un'altra formulazione.
### La forma matriciale
> [!quote] Definizione (matrice stocastica di adiacenza, slide p. 32)
> $M$ è la matrice $N\times N$, con $N$ numero di pagine, dove
>
> $$M_{ji}=\begin{cases}\dfrac1{d_i}&\text{se }i\to j\\[4pt]0&\text{altrimenti}\end{cases}$$
>
> La **riga** $j$ è la destinazione, la **colonna** $i$ è l'origine. Se ogni pagina ha almeno un arco uscente ogni colonna somma a 1: $M$ è **stocastica per colonne** (*column stochastic*).

A voce il docente dice "l'arco che va da $j$ a $i$": con questa convenzione l'arco va da $i$ (colonna) a $j$ (riga), come nella slide.

Raccolti i rank nel vettore colonna $r=(r_1,\dots,r_N)^T$, con $\sum_ir_i=1$, le equazioni di flusso diventano

$$r=M\cdot r$$

perché la componente $j$ del prodotto riga per colonna è $\sum_iM_{ji}r_i=\sum_{i\to j}\frac{r_i}{d_i}$.

> [!example] La matrice dell'esempio (slide p. 35)
> Con le righe e le colonne nell'ordine $y,a,m$:
>
> $$M=\begin{pmatrix}\frac12&\frac12&0\\ \frac12&0&1\\ 0&\frac12&0\end{pmatrix}$$

> [!quote] Il rank è un autovettore (slide p. 34)
> $r=Mr$ significa che $r$ è un **autovettore** di $M$ con **autovalore** $\lambda=1$ (un vettore $x\neq0$ è autovettore di $A$ con autovalore $\lambda$ se $Ax=\lambda x$). Poiché $M$ ha elementi non negativi e colonne che sommano a 1, il suo autovalore massimo è proprio 1: $r$ è l'autovettore **principale**.

Il motivo dato nella slide è che la norma non può crescere: con $\lVert x\rVert_1=\sum_i|x_i|$,

$$\lVert Mx\rVert_1\leq\sum_j\sum_iM_{ji}|x_i|=\sum_i|x_i|\sum_jM_{ji}=\lVert x\rVert_1$$

quindi se $Mx=\lambda x$ si ha $|\lambda|\leq1$.

> [!info] Quando 1 è l'unico autovalore dominante
> Il docente cita, senza dimostrarlo ("non è argomento di questo corso"), un risultato di teoria spettrale dei grafi: se il grafo è **fortemente connesso** l'autovalore 1 ha molteplicità 1, e il secondo autovalore è strettamente minore di 1. Precisazione (nostra aggiunta): la connessione forte dà la molteplicità 1, ma perché tutti gli altri autovalori abbiano **modulo** strettamente minore di 1 serve anche l'aperiodicità. Il ciclo $a\leftrightarrow b$ è fortemente connesso e ha autovalori $1$ e $-1$. La condizione completa è nella [lezione 20](#Quando%20la%20stazionaria%20esiste%20ed%20%C3%A8%20unica).
### Il power method
Per trovare $r$ non si risolve il sistema: si parte da un vettore qualunque e si continua a moltiplicare per $M$ finché non cambia quasi più.

```pseudo
\begin{algorithm}
\caption{Power-Iteration($M, \varepsilon$)}
\begin{algorithmic}
\State $r^{(0)} \gets (1/N, \dots, 1/N)^T$ \Comment{partenza uniforme}
\State $t \gets 0$
\Repeat
	\State $r^{(t+1)} \gets M \cdot r^{(t)}$ \Comment{cioè $r_j^{(t+1)} = \sum_{i \to j} r_i^{(t)} / d_i$}
	\State $t \gets t + 1$
\Until{$\lVert r^{(t)} - r^{(t-1)} \rVert_1 < \varepsilon$}
\State \Return $r^{(t)}$
\end{algorithmic}
\end{algorithm}
```

Non ci si ferma quando si è trovato esattamente l'autovettore, cosa che potrebbe richiedere moltissimi passi, ma quando un'altra moltiplicazione sposta il vettore meno di $\varepsilon$: si è "quasi" in un punto fisso (p. 36). Al posto della norma $L_1$ va bene un'altra norma, ad esempio quella euclidea.

> [!example] Le iterazioni sull'esempio (slide pp. 37-38)
>
> | | $t=0$ | $t=1$ | $t=2$ | $t=3$ | ... | limite |
> |---|---|---|---|---|---|---|
> | $r_y$ | $1/3$ | $1/3$ | $5/12$ | $9/24$ | ... | $6/15$ |
> | $r_a$ | $1/3$ | $3/6$ | $1/3$ | $11/24$ | ... | $6/15$ |
> | $r_m$ | $1/3$ | $1/6$ | $3/12$ | $1/6$ | ... | $3/15$ |
>
> Il primo passo: $r_y=\frac16+\frac16=\frac13$, $r_a=\frac16+\frac13=\frac12$, $r_m=\frac16$. Il limite è la soluzione $\left(\frac25,\frac25,\frac15\right)$ trovata prima.
#### Perché converge
Si chiama *power* perché, srotolando la ricorrenza, si applicano le potenze di $M$ al vettore iniziale:

$$r^{(t)}=M\,r^{(t-1)}=M\big(M\,r^{(t-2)}\big)=M^2r^{(t-2)}=\dots=M^t\,r^{(0)}$$

> [!quote] Proposizione (slide pp. 39-41)
> Sotto opportune ipotesi su $M$, la sequenza $Mr^{(0)},M^2r^{(0)},\dots,M^kr^{(0)},\dots$ tende all'autovettore dominante di $M$.

**Dimostrazione** (traccia). Si assume che $M$ abbia $n$ autovettori linearmente indipendenti $x_1,\dots,x_n$, con autovalori $\lambda_1,\dots,\lambda_n$ e $\lambda_1$ strettamente dominante: $|\lambda_1|>|\lambda_i|$ per ogni $i\geq2$.
1. Gli autovettori formano una base di $\mathbb R^n$, quindi il vettore iniziale è una loro combinazione lineare:

$$r^{(0)}=c_1x_1+c_2x_2+\dots+c_nx_n$$

2. Si applica $M$. Per linearità, e perché $Mx_i=\lambda_ix_i$:

$$Mr^{(0)}=c_1Mx_1+\dots+c_nMx_n=c_1\lambda_1x_1+\dots+c_n\lambda_nx_n$$

3. Ripetendo $k$ volte cambiano solo le potenze degli autovalori:

$$M^kr^{(0)}=c_1\lambda_1^kx_1+c_2\lambda_2^kx_2+\dots+c_n\lambda_n^kx_n=\lambda_1^k\left[c_1x_1+c_2\left(\frac{\lambda_2}{\lambda_1}\right)^kx_2+\dots+c_n\left(\frac{\lambda_n}{\lambda_1}\right)^kx_n\right]$$

4. Per $i\geq2$ si ha $\left|\frac{\lambda_i}{\lambda_1}\right|<1$, quindi $\left(\frac{\lambda_i}{\lambda_1}\right)^k\to0$ **esponenzialmente** in $k$. Resta solo la componente principale:

$$M^kr^{(0)}\approx c_1\lambda_1^kx_1$$

5. Nel nostro caso $\lambda_1=1$, quindi $M^kr^{(0)}\to c_1x_1$, che è un multiplo dell'autovettore principale. Con la normalizzazione a somma 1 è il vettore dei rank. $\blacksquare$

Serve $c_1\neq0$: il vettore iniziale deve avere una componente lungo $x_1$ (nota della p. 41).

**Velocità di convergenza.** Dipende dal **gap** tra $\lambda_1=1$ e il secondo autovalore: più $|\lambda_2|$ è lontano da 1, più in fretta spariscono le altre componenti.

> [!warning] Precisazioni sulla dimostrazione (nostra aggiunta)
> - A lezione il docente parla di base **ortonormale** di autovettori e di matrice semidefinita positiva. Questo vale per le matrici simmetriche; $M$ in generale non lo è. Qui basta l'ipotesi della slide: $n$ autovettori linearmente **indipendenti**. Per le matrici stocastiche la convergenza vale anche senza questa ipotesi, con i teoremi sulle catene di Markov.
> - La slide 40 ordina gli autovalori come $\lambda_1>\lambda_2>\dots$: vanno confrontati i **moduli**, altrimenti il caso $\lambda=-1$ sfugge.
> - Nella slide 41 l'ultimo termine è stampato $c_n\left(\frac{\lambda_2}{\lambda_1}\right)^kx_n$: è un refuso per $\lambda_n$.

> [!question] Domanda tipica d'esame
> Scrivi le equazioni di flusso e la loro forma matriciale. Perché il vettore dei rank è un autovettore di $M$ con autovalore 1? Descrivi il power method e spiega perché converge all'autovettore dominante.
>
> *Traccia (nostra).* $r_j=\sum_{i\to j}r_i/d_i$, cioè $r=Mr$ con $M_{ji}=1/d_i$: è la definizione di autovettore con $\lambda=1$. Si itera $r\gets Mr$ finché $\lVert r^{new}-r^{old}\rVert_1<\varepsilon$. Si scrive $r^{(0)}=\sum_ic_ix_i$, quindi $M^kr^{(0)}=\sum_ic_i\lambda_i^kx_i$: con $\lambda_1=1$ e $|\lambda_i|<1$ per $i\geq2$ resta $c_1x_1$, se $c_1\neq0$. Esempio: tre pagine, limite $\left(\frac25,\frac25,\frac15\right)$.
### Il random surfer
C'è un'altra lettura del power method (pp. 42 e 49). Si immagina un **random surfer**, "una rana che sta su un nodo":
- al tempo $t$ è su una pagina $i$;
- al tempo $t+1$ segue uno degli archi uscenti di $i$, scelto **uniformemente** a caso;
- ripete all'infinito.

Dove si troverà al tempo $t$ non si può dire, perché il processo è randomizzato; si può però calcolare la **distribuzione** della sua posizione. Sia $p(t)$ il vettore con $p_i(t)=\Pr[\text{surfer su }i\text{ al tempo }t]$, che somma a 1. La probabilità di trovarsi in $j$ è la somma, sui nodi $i$ che puntano a $j$, della probabilità di essere in $i$ per la probabilità di andare da $i$ a $j$:

$$p_j(t+1)=\sum_{i\to j}p_i(t)\cdot\frac1{d_i}\qquad\text{cioè}\qquad p(t+1)=M\cdot p(t)$$

È esattamente il power method: se la posizione iniziale è uniforme, $p(t)=M^t\,p(0)$.

> [!quote] Definizione (distribuzione stazionaria, slide p. 49)
> Se $p(t+1)=M\,p(t)=p(t)$, allora $p(t)$ è una **distribuzione stazionaria** della passeggiata aleatoria. Il vettore dei rank soddisfa $r=Mr$, quindi è una distribuzione stazionaria.

Il rank di una pagina è dunque la probabilità che, a regime, il surfer si trovi su quella pagina. Se il grafo è "abbastanza buono" (**ergodico**), dopo un certo numero di passi (il **mixing time**, cioè il tempo di convergenza del power method) la distribuzione non cambia più e **non dipende dal punto di partenza** (pp. 50-52).

> [!example] Grafi regolari e irregolari
> - Se tutti i nodi hanno lo stesso grado $d$, entrante e uscente, a regime la distribuzione è **uniforme**. Verifica: con $r_i=\frac1N$ si ha $\sum_{i\to j}\frac1{N\,d}=\frac d{N\,d}=\frac1N$.
> - Nel grafo di p. 27, molto irregolare, il surfer si troverà quasi sempre in B o in C (insieme fanno $38.4+34.3=72.7\%$): da qualunque punto si tende a tornare lì.

> [!info] Le pagine sulle catene di Markov (pp. 43-48, non viste a lezione)
> Il docente ha detto di saltare la parte sulle catene di Markov. Le slide contengono:
> - la definizione (p. 43): una **catena di Markov** è una sequenza $X_1,X_2,\dots$ di variabili aleatorie in cui la distribuzione di $X_{n+1}$, dato tutto il passato, dipende solo dallo stato presente $X_n$. Con un numero finito di stati è descritta dalla matrice $P_{ij}=\Pr[X_{n+1}=j\mid X_n=i]$, le cui **righe** sommano a 1: è la trasposta di $M$, $P=M^T$;
> - il richiamo alla legge della probabilità totale (p. 44), già vista in [02 - Algoritmi randomizzati e probabilità > Probabilità totale e legge di Bayes](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Probabilit%C3%A0%20totale%20e%20legge%20di%20Bayes);
> - un esempio a mano con due stati, 0 = suscettibile e 1 = infetto (pp. 45-48): si passa da 0 a 1 con probabilità $p$ e da 1 a 0 con probabilità $q$. La distribuzione stazionaria è $\pi=\left(\frac q{p+q},\frac p{p+q}\right)$;
> - la nota di p. 31: l'algebra lineare e le catene di Markov sono trattate bene nel file `1B-Google_slides.pdf`, su Teams nella cartella "materiale mining massive data".
>
> **Attenzione** (nostra correzione): negli appunti a mano la matrice ha le righe che sommano a 1, $P=\begin{pmatrix}1-p&p\\q&1-q\end{pmatrix}$, ma viene moltiplicata per un vettore **colonna**, $P\cdot\pi$. Con quella convenzione va usata la trasposta: $P^T\pi=\pi$. Infatti la prima componente di $P^T\pi$ è $\frac{(1-p)q+qp}{p+q}=\frac q{p+q}$, mentre quella di $P\pi$ sarebbe $\frac{(1-p)q+p^2}{p+q}$, che in generale è diversa. Anche la nota a mano di p. 49 ($M(i,j)=\frac{r_i}{d_i}$) va letta $M_{ji}=\frac1{d_i}$.

> [!info] Catena ergodica (slide pp. 51-52)
> Informalmente una catena è **ergodica** se c'è un cammino da ogni stato a ogni altro e gli stati non si dividono in gruppi visitati ciclicamente. Formalmente: da qualunque stato si parta, dopo un tempo finito $T_0$ la probabilità di essere in un qualsiasi stato, a ogni tempo fissato $T>T_0$, è non nulla. Per ogni catena ergodica esiste un'unica frequenza di visita a lungo termine per ogni stato, che non dipende dalla partenza: è il punteggio di popolarità cercato. Una catena non ergodica può comunque avere una distribuzione stazionaria.
### Tre domande sulla convergenza
Le domande da farsi (p. 54): il processo **converge**? Converge a **quello che vogliamo**? I risultati sono **ragionevoli**, cioè premiano davvero le pagine più affidabili? Sul grafo del web, così com'è, la risposta è no: il grafo non è ergodico.

> [!example] Non converge (slide p. 55)
> Due nodi, $a\to b$ e $b\to a$. Partendo da $(1,0)$ si ottiene $(0,1)$, poi $(1,0)$, e così via. Il grafo è **bipartito**: la distribuzione salta da una parte all'altra e non si ferma mai.

> [!example] Converge, ma a un vettore senza senso (slide p. 56)
> Solo $a\to b$. Partendo da $(1,0)$ si ottiene $(0,1)$ e poi $(0,0)$: tutta la massa è sparita.

> [!quote] I due problemi (slide p. 57)
> 1. **Dead end** (pozzi): pagine **senza archi uscenti**. Il surfer non sa dove andare, e l'importanza "esce" dal sistema.
> 2. **Spider trap**: gruppi di pagine i cui archi uscenti restano tutti **dentro il gruppo**. Il surfer entra e non esce più, e alla lunga il gruppo assorbe tutta l'importanza.

> [!example] Spider trap (slide p. 58)
> Come nell'esempio delle tre pagine, ma ora $m$ punta solo a **se stessa**:
>
> | | $t=0$ | $t=1$ | $t=2$ | $t=3$ | ... | limite |
> |---|---|---|---|---|---|---|
> | $r_y$ | $1/3$ | $2/6$ | $3/12$ | $5/24$ | ... | $0$ |
> | $r_a$ | $1/3$ | $1/6$ | $2/12$ | $3/24$ | ... | $0$ |
> | $r_m$ | $1/3$ | $3/6$ | $7/12$ | $16/24$ | ... | $1$ |
>
> Tutto il rank finisce in $m$, risultato inaccettabile guardando il grafo. Si potrebbero creare apposta delle cricche per accumulare popolarità.

> [!example] Dead end (slide p. 60)
> Ora $m$ non ha archi uscenti, e la sua colonna in $M$ è tutta nulla:
>
> | | $t=0$ | $t=1$ | $t=2$ | $t=3$ | ... | limite |
> |---|---|---|---|---|---|---|
> | $r_y$ | $1/3$ | $2/6$ | $3/12$ | $5/24$ | ... | $0$ |
> | $r_a$ | $1/3$ | $1/6$ | $2/12$ | $3/24$ | ... | $0$ |
> | $r_m$ | $1/3$ | $1/6$ | $1/12$ | $2/24$ | ... | $0$ |
>
> La somma scende: $1,\ \frac23,\ \frac12,\ \frac5{12},\dots$ e va a zero, perché $M$ non è più stocastica.

A lezione il docente dice che con un solo pozzo il vettore converge a tutti 0 con un unico 1 nel pozzo. È il comportamento della **spider trap** (il nodo con un arco su se stesso); in un vero dead end anche quella massa si perde e il limite è il vettore nullo, come nella tabella e come lui stesso precisa nella lezione 20.
### Il teletrasporto
La soluzione di Brin e Page (pp. 59 e 63) è aggiungere un po' di caso. A ogni passo il surfer ha due possibilità:
- con probabilità $\beta$ segue un arco uscente a caso, come prima;
- con probabilità $1-\beta$ fa il **teletrasporto**: salta su una pagina qualunque del web, scelta uniformemente.

Così esce da ogni spider trap in pochi passi. Da un **dead end** il teletrasporto avviene con probabilità **1** (p. 61): nella matrice la colonna nulla di $m$ diventa $\left(\frac13,\frac13,\frac13\right)^T$, e $M$ torna stocastica.

> [!warning] Da verificare
> Su questo punto la registrazione riporta "lancio con probabilità 0.1", seguito da "però perché c'era un 1? no, va bene". La slide 61 dice "with probability 1.0 from dead-ends": probabilmente il docente ha letto 1.0 come 0.1. Il valore corretto è 1.

Perché i due casi sono diversi (dalle slide, p. 62): le spider trap non violano le ipotesi matematiche, ma danno punteggi che non vogliamo; i dead end invece rendono $M$ non stocastica, quindi le ipotesi di partenza non valgono più.

> [!quote] Equazione di PageRank (Brin e Page, 1998, slide p. 63)
>
> $$r_j=\sum_{i\to j}\beta\,\frac{r_i}{d_i}+(1-\beta)\,\frac1N$$
>
> Questa forma assume che $M$ **non abbia dead end**: o si eliminano prima, oppure da essi ci si teletrasporta con probabilità 1.

I due termini: il primo segue la **struttura** del grafo e dipende dagli archi entranti; il secondo dice che in ogni nodo $j$ si può arrivare da qualunque posizione, con probabilità $\frac{1-\beta}N$.

> [!quote] La matrice di Google (slide p. 64)
>
> $$A=\beta M+(1-\beta)\left[\frac1N\right]_{N\times N}\qquad r=A\cdot r$$
>
> dove $\left[\frac1N\right]_{N\times N}$ è la matrice con tutti gli elementi uguali a $\frac1N$.

**Perché funziona.** $A$ è stocastica per colonne: ogni colonna somma a $\beta\cdot1+(1-\beta)\cdot N\cdot\frac1N=1$. Inoltre tutti i suoi elementi sono strettamente positivi: da ogni pagina si può andare in ogni altra (e restare dove si è) in un solo passo. La catena è quindi ergodica, ha un'**unica** distribuzione stazionaria, e il power method vi converge **sempre**, da qualunque partenza.

> [!warning] "Doppiamente stocastica"
> A lezione il docente dice che $M$ e $A$ sono "doppiamente stocastiche". Sono stocastiche solo per **colonne**. Se lo fossero anche per righe la distribuzione stazionaria sarebbe uniforme e tutte le pagine avrebbero lo stesso rank. Allo stesso modo, la matrice del teletrasporto è quella **costante** $\frac1N$, non l'identità.

> [!info] Quanto è veloce (nostra aggiunta)
> Per due distribuzioni $p,q$ il teletrasporto si cancella nella differenza: $A(p-q)=\beta M(p-q)$, quindi $\lVert A(p-q)\rVert_1\leq\beta\lVert p-q\rVert_1$. A ogni iterazione la distanza dalla stazionaria si riduce almeno di un fattore $\beta$, indipendentemente dal grafo: bastano $O\big(\log(1/\varepsilon)\big)$ iterazioni, con $\beta$ costante. È anche una dimostrazione diretta dell'unicità.

> [!example] Teletrasporto con $\beta=0.8$ (slide p. 65)
> Sul grafo con la spider trap $m$:
>
> $$A=0.8\begin{pmatrix}\frac12&\frac12&0\\ \frac12&0&0\\ 0&\frac12&1\end{pmatrix}+0.2\begin{pmatrix}\frac13&\frac13&\frac13\\ \frac13&\frac13&\frac13\\ \frac13&\frac13&\frac13\end{pmatrix}=\begin{pmatrix}\frac7{15}&\frac7{15}&\frac1{15}\\ \frac7{15}&\frac1{15}&\frac1{15}\\ \frac1{15}&\frac7{15}&\frac{13}{15}\end{pmatrix}$$
>
> Ad esempio $0.8\cdot\frac12+0.2\cdot\frac13=\frac7{15}$ e $0.8+0.2\cdot\frac13=\frac{13}{15}$.
>
> | | $t=0$ | $t=1$ | $t=2$ | $t=3$ | ... | limite |
> |---|---|---|---|---|---|---|
> | $r_y$ | $0.33$ | $0.33$ | $0.28$ | $0.26$ | ... | $7/33$ |
> | $r_a$ | $0.33$ | $0.20$ | $0.20$ | $0.18$ | ... | $5/33$ |
> | $r_m$ | $0.33$ | $0.47$ | $0.52$ | $0.56$ | ... | $21/33$ |
>
> $m$ resta la pagina più importante, ma non assorbe più tutto: il rank riflette ancora la struttura del grafo. (La slide riporta $r_y=0.24$ al passo 2: il valore esatto è $\frac7{25}=0.28$, e infatti la colonna deve sommare a 1. Il $0.46$ di $r_m$ al passo 1 è $\frac7{15}$ troncato.)
#### Come scegliere $\beta$
È un compromesso:
- $\beta$ **grande**: si segue fedelmente la topologia, quindi si distinguono bene pagine importanti e non, ma si resta più a lungo nelle trappole;
- $\beta$ **piccolo**: più teletrasporto, meno rischi, ma si dà peso anche a pagine che non lo meritano.

Nella pratica si guarda quante situazioni pericolose ci sono: se sono poche si può tenere $\beta$ molto alto. I valori tipici sono tra $0.8$ e $0.9$ (dalle slide, pp. 59 e 64): con $\beta=0.8$ il surfer fa in media $\frac1{1-\beta}=5$ passi tra un teletrasporto e l'altro.

> [!question] Domanda tipica d'esame
> Cosa sono dead end e spider trap, e cosa succede al power method in ciascun caso? Scrivi l'equazione di PageRank con il teletrasporto e la matrice di Google, e spiega perché ora il power method converge sempre a un'unica distribuzione. Come influisce $\beta$?
>
> *Traccia (nostra).* Dead end: nessun arco uscente, colonna nulla, la massa si perde e $r\to0$. Spider trap: gruppo senza uscite, assorbe tutta la massa. $A=\beta M+(1-\beta)\left[\frac1N\right]_{N\times N}$ ha tutti gli elementi positivi, quindi la catena è ergodica. $\beta$ grande è fedele al grafo ma resta di più nelle trappole; $\beta$ piccolo appiattisce i punteggi. Esempio con $\beta=0.8$: da $(0,0,1)$ a $\left(\frac7{33},\frac5{33},\frac{21}{33}\right)$.
### Calcolare PageRank in modo efficiente
Finita la parte algebrica bisogna "diventare algoritmisti". Il grafo del web lo mantiene e lo elabora una sola grande azienda, e a ogni iterazione si deve fare un prodotto matrice per vettore. Con $N=10^9$ pagine la matrice $A$ ha $N^2=10^{18}$ elementi, tutti non nulli: $10^{18}$ operazioni per iterazione sono improponibili (p. 67). I due vettori invece sono piccoli: $2\cdot10^9$ elementi da 4 byte, circa 8 GB.

L'osservazione decisiva è che $A$ è **densa**, ma solo per colpa di un termine costante.

> [!quote] Forma sparsa dell'equazione (slide pp. 69-70)
> Se $M$ non ha dead end e $\sum_ir_i=1$,
>
> $$r=A\cdot r\iff r=\beta M\cdot r+\left[\frac{1-\beta}N\right]_N$$
>
> dove $[x]_N$ è il vettore di lunghezza $N$ con tutte le componenti uguali a $x$.

**Dimostrazione.** Poiché $A_{ji}=\beta M_{ji}+\frac{1-\beta}N$,

$$r_j=\sum_{i=1}^N\left(\beta M_{ji}+\frac{1-\beta}N\right)r_i=\sum_{i=1}^N\beta M_{ji}r_i+\frac{1-\beta}N\sum_{i=1}^Nr_i=\sum_{i=1}^N\beta M_{ji}r_i+\frac{1-\beta}N$$

perché $\sum_ir_i=1$. $\blacksquare$

Interpretazione (p. 68): il teletrasporto equivale ad aggiungere da ogni pagina un arco verso tutte le altre con probabilità $\frac{1-\beta}N$ e a ridurre la probabilità di ogni arco vero da $\frac1{d_i}$ a $\frac\beta{d_i}$. È come **tassare** ogni pagina di una frazione $1-\beta$ del suo punteggio e ridistribuirla in parti uguali "urbi et orbi".

Ora ogni iterazione fa due cose:
1. calcola $\beta M\cdot r^{old}$, con $M$ **sparsa**;
2. somma la costante $\frac{1-\beta}N$ a ogni componente.

Il grafo del web ha miliardi di nodi, ma a parte qualche hub ogni pagina ha un numero di link che si può considerare costante (circa 10 nella slide 70), quindi $M$ ha circa $10N$ elementi non nulli. Il passo 1 costa $O(N)$, il passo 2 anche.

> [!quote] Costo di un'iterazione
>
> $$O(N)+O(N)=O(N)\qquad\text{invece di }O(N^2)$$

Il docente insiste su questo punto: senza un'iterazione lineare la bella idea algebrica sarebbe rimasta inutilizzabile. Se ci sono dead end le componenti sommano a meno di 1 e il vettore va rinormalizzato (p. 70): è l'algoritmo completo, visto nella [lezione 20](#L%27algoritmo%20completo).

> [!question] Domanda tipica d'esame
> La matrice di Google è densa: perché un'iterazione di PageRank costa comunque $O(N)$? Ricava la forma $r=\beta Mr+\left[\frac{1-\beta}N\right]_N$ indicando dove si usano le ipotesi.
>
> *Traccia (nostra).* Si sostituisce $A_{ji}=\beta M_{ji}+\frac{1-\beta}N$ in $r_j=\sum_iA_{ji}r_i$ e si usa $\sum_ir_i=1$ per il termine costante; senza dead end $M$ conserva la massa, quindi la somma resta 1. $M$ ha circa $10N$ elementi non nulli: prodotto sparso $O(N)$ più somma di una costante $O(N)$.
#### Quando la memoria non basta (pp. 72-78, non visto a lezione)
> [!info] Dalle slide, non visto a lezione
> - **Codifica sparsa** (p. 72): per ogni nodo sorgente si memorizzano il grado e la lista delle destinazioni. Con circa $10N$ link da 4 byte sono $4\cdot10\cdot10^9$ byte, cioè 40 GB: non stanno in memoria, ma su disco sì.
> - **Algoritmo di base** (pp. 73-74): $r^{new}$ sta in RAM, $r^{old}$ e $M$ su disco. Si inizializza $r^{new}$ a $\frac{1-\beta}N$; per ogni pagina $i$ si leggono $d_i$, le destinazioni e $r^{old}_i$, e si aggiunge $\beta\,\frac{r^{old}_i}{d_i}$ a ogni destinazione. Costo per iterazione: $2|r|+|M|$ letture e scritture.
> - **Aggiornamento a blocchi** (pp. 75-76): se nemmeno $r^{new}$ sta in memoria, lo si divide in $k$ blocchi e si scandiscono $M$ e $r^{old}$ una volta per blocco (come un *nested-loop join*). Costo: $k(|M|+|r|)+|r|=k|M|+(k+1)|r|$. Il difetto è rileggere $k$ volte $M$, che è 10-20 volte più grande di $r$.
> - **Block-stripe** (pp. 77-78): si divide anche $M$ in $k$ strisce, ciascuna con le sole destinazioni del blocco corrispondente (ripetendo sorgente e grado). Costo: $|M|(1+\varepsilon)+(k+1)|r|$.
> - **Limiti di PageRank** (p. 79): misura una popolarità generica (soluzione: PageRank per argomento), usa un'unica misura di importanza (soluzione: hub e autorità), è esposto allo spam dei link (soluzione: TrustRank).
### Prossimi passi
Resta da capire che tipo di **attacchi** possono fare gli agenti del web per aumentare la propria popolarità e imbrogliare l'algoritmo.
## Random surfer, PageRank per argomento e web spam
Lezione 20 (15/12/2026), prima parte su una presentazione che **non abbiamo** (random surfer, catene di Markov, struttura del web, eliminazione dei dead end), poi slide ch05-linkanalysis_andy_II-11-12-23, pp. 2-10, 21-27, 29-35 e 37-39 (saltate le pp. 11-20 e 44-60): è l'**ultima lezione con argomenti nuovi**. Si apre con l'organizzazione del progetto e delle ultime lezioni; poi si riprende con più rigore il random surfer (matrice di transizione, conservazione della massa, condizioni per una stazionaria unica), si vede un secondo modo di trattare i **dead end**, l'algoritmo completo, il PageRank **per argomento**, la **spam farm** con la sua analisi e le contromisure, tra cui **TrustRank**.

> [!warning] Da verificare: le slide della prima parte
> Fino a circa 56 minuti il docente usa un file diverso dai due che abbiamo: vi compaiono un grafo con quattro nodi A, B, C, D, la sua matrice di transizione, il simplesso, la struttura del web e l'eliminazione ricorsiva dei dead end, che nei nostri PDF non ci sono. Potrebbe essere `1B-Google_slides.pdf`, che la slide 31 del primo deck indica su Teams proprio per algebra lineare e catene di Markov, ma è una nostra ipotesi. Questa parte è ricostruita dalla sola voce. Poi il docente dichiara di passare al file "Link Analysis Andy II 11-12-23", che è quello che abbiamo.
### Progetto e ultime lezioni
**Progetto.** La registrazione comincia a discorso già iniziato e con audio pessimo. Si capisce che:
- si può fare un progetto **insieme** (a quanto pare in coppia), mentre l'**orale** è separato;
- può essere un capitolo o una sezione di libro **non trattati** a lezione, da studiare ed esporre;
- oppure una **sperimentazione**: si implementano gli algoritmi e li si prova su dati reali. Esempio del docente: le diverse soluzioni viste per la stima delle frequenze ([Count-Min sketch](05%20-%20Data%20stream.md#Count-Min%20sketch%20elementi%20distinti%20e%20momenti%20di%20frequenza) e affini), confrontate su uno stream;
- in due ci si può dividere lo **stesso argomento**: uno la parte teorica, l'altro quella applicativa e sperimentale;
- per ogni dubbio si scrive all'**email** del docente, non su Teams, che non legge.

> [!warning] Da verificare: a chi serve il progetto
> Nella parte registrata non si sente a chi sia rivolto. Alla prima lezione il progetto era previsto per gli studenti di **Data Science** (9 CFU), non per Informatica (6 CFU).

**Calendario** (pubblicato sulla chat di Teams):
- giovedì 17/12: esercitazione di Luca Pepè Sciarria su argomenti già svolti;
- martedì 22/12: ultima lezione prima delle vacanze, di **ripasso**, senza argomenti nuovi. Gli studenti si accordano su uno o al massimo due argomenti tecnici poco chiari del corso e li mandano per email al docente **entro domenica** (20/12);
- dopo le vacanze, giovedì 7/01 e il martedì successivo (12/01): due lezioni di esercitazione e approfondimento del dottor Pepè Sciarria, poi il corso finisce.
### Ripresa, perché serve un indice di importanza
Assegnare un rank a ogni pagina è un caso tipico del corso: da una mole enorme di dati collegati si ricava uno **sketch** che codifica una misura di rilevanza di ogni elemento. Il docente riprende la lezione precedente ([sezione sull'information retrieval](#Information%20retrieval%20prima%20e%20dopo%20il%20web)), con alcune aggiunte.

**L'indice inverso.** Chi sa già quale libro vuole usa l'indice diretto (dal libro alla collocazione). Chi ha un argomento e vuole i libri che ne parlano usa l'indice **inverso**: dall'argomento alla lista. Si possono anche combinare gli argomenti con operazioni logiche: le pagine che parlano di clima **e** meteorologia (intersezione delle liste), oppure dell'uno **o** dell'altro.

**Un trucco di spam più furbo.** Invece di ripetere parole di moda, si fa una ricerca sul motore, si guarda quali pagine escono per prime e si copia il loro testo nella propria pagina, nascosto con lo stesso colore dello sfondo. Un motore basato solo sul contenuto non distingue l'originale dalla copia.

**Perché non basta il grado entrante.** Contare gli archi entranti sarebbe facilissimo, calcolabile anche localmente, ma chiunque può creare pagine artificiali che puntano alla propria. La raccomandazione di Einstein vale più di quella di uno sconosciuto. Serve la definizione **ricorsiva**. Le **autoraccomandazioni**, invece, non devono contare.

> [!info] Il punto, secondo il docente
> Brin e Page non hanno avuto successo per un algoritmo sofisticato che abbassa la complessità da $n^3$ a $n^2$, ma per la capacità di **modellare** un problema reale con uno strumento semplice, i grafi, e di definirvi sopra l'indice giusto. È la parte più importante di questo corso, più della tecnica algoritmica.
### Il random surfer come processo stocastico
Il docente dichiara di voler rivedere con più rigore ciò che la volta precedente aveva trascurato. Il **surfer** è un gettone $S$ che si muove sui nodi del grafo; $X_t$ è la variabile aleatoria che dà la sua **posizione al tempo $t$**.

> [!quote] Definizione (regola di transizione)
>
> $$\Pr[X_{t+1}=i\mid X_t=j]=\begin{cases}\dfrac1{d_j^{out}}&\text{se }j\to i\\[6pt]0&\text{altrimenti}\end{cases}$$
>
> La **matrice di transizione** $M$ ha questa probabilità in riga $i$ e colonna $j$. (Rispetto alla lezione 19 gli indici $i$ e $j$ sono scambiati, ma la convenzione è la stessa: colonna = partenza, riga = arrivo.)

> [!example] Un grafo con quattro nodi
> Da A si va in B, C o D con probabilità $\frac13$ ciascuno; da C si va solo in A, con probabilità 1. Gli archi $B\to A,D$ e $D\to B,C$ non si sentono tutti nella registrazione: li abbiamo ricavati dai calcoli della parte sui dead end, che usa lo stesso grafo modificato. Nell'ordine A, B, C, D:
>
> $$M=\begin{pmatrix}0&\frac12&1&0\\ \frac13&0&0&\frac12\\ \frac13&0&0&\frac12\\ \frac13&\frac12&0&0\end{pmatrix}$$
>
> Le **colonne** sommano a 1, perché da ogni nodo si ripartisce tutta la probabilità sugli archi uscenti; le **righe** no, perché in un nodo può entrare un numero qualunque di archi. La distribuzione stazionaria è $\left(\frac13,\frac29,\frac29,\frac29\right)$ (calcolo nostro).

La distribuzione di $X_t$ è un vettore $v^{(t)}$ con una componente per ogni nodo: $v^{(t)}_i=\Pr[X_t=i]$. Per calcolarla si usa la legge della [probabilità totale](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Probabilit%C3%A0%20totale%20e%20legge%20di%20Bayes):

$$\Pr[X_{t+1}=i]=\sum_{j\to i}\Pr[X_{t+1}=i\mid X_t=j]\cdot\Pr[X_t=j]=\sum_{j}M_{ij}\,v^{(t)}_j$$

Per i $j$ che non puntano a $i$ il termine è nullo, quindi la somma è esattamente il prodotto riga per colonna:

$$v^{(t+1)}=M\,v^{(t)}\qquad\Longrightarrow\qquad v^{(t)}=M^t\,v^{(0)}$$

con $v^{(0)}$ ad esempio uniforme. Si ritrova il power method. Non si sa dove sarà il surfer finché non si fa l'esperimento, ma se ne conosce esattamente la distribuzione.

**Il significato per il rank.** Se a regime il nodo $i$ ha probabilità $\frac34$ e il nodo $i+1$ ha probabilità $0$, il surfer sarà molto più spesso in $i$. Non conta solo quanti archi entrano in un nodo, ma quanti **cammini** passano per esso: un nodo puntato da molti nodi isolati riceve poca massa, uno che sta in una zona molto interconnessa ne riceve tanta.
### La massa si conserva
> [!quote] Proprietà
> Sia $\mathbf 1$ il vettore con tutte le componenti uguali a 1. Se $M$ è stocastica per colonne e $v$ è una distribuzione di probabilità ($v\geq0$ e $\mathbf 1^Tv=1$), allora $Mv$ è una distribuzione di probabilità.

**Dimostrazione.** Gli elementi di $M$ e di $v$ sono non negativi, quindi lo sono anche quelli di $Mv$. Le colonne di $M$ sommano a 1, cioè $\mathbf 1^TM=\mathbf 1^T$: il vettore $\mathbf 1$ è un autovettore **sinistro** di autovalore 1. Allora

$$\mathbf 1^T(Mv)=(\mathbf 1^TM)v=\mathbf 1^Tv=1\qquad\blacksquare$$

La massa iniziale, $\frac1N$ su ogni nodo, si ridistribuisce anche in modo molto irregolare, ma il totale resta 1: "nulla si crea, nulla si distrugge".

> [!quote] Definizione (PageRank)
> Se il processo converge, converge a un vettore $r$ tale che
>
> $$Mr=r,\qquad r\geq0,\qquad\mathbf 1^Tr=1$$
>
> Il PageRank è l'**autovettore destro normalizzato** di $M$ relativo all'autovalore 1, cioè una distribuzione stazionaria.

(A voce il docente chiama $M$ "semidefinita positiva": va inteso che ha **elementi non negativi**, che è ciò che serve qui.)
### Quando la stazionaria esiste ed è unica
Ogni matrice stocastica finita ha **almeno** una distribuzione stazionaria, ma senza altre condizioni può non essere unica, e non è detto che il processo vi arrivi da ogni partenza.

> [!quote] Teorema (senza dimostrazione)
> Se la catena è
> - **irriducibile**: il grafo è **fortemente connesso**;
> - **aperiodica**: per ogni nodo, il massimo comun divisore delle lunghezze dei cammini chiusi che vi passano è 1;
>
> allora la distribuzione stazionaria è **unica**, e il processo vi converge partendo da **qualunque** distribuzione iniziale, anche concentrata su un solo nodo.

L'intuizione sull'aperiodicità: se da un nodo A si arriva a un nodo B solo con cammini di lunghezza pari, o solo dispari, la distribuzione salta da una parte all'altra e non si assesta. Il caso tipico è il grafo **bipartito**.

> [!info] Precisazione (nostra aggiunta)
> Per l'**unicità** basta l'irriducibilità: nel ciclo $a\leftrightarrow b$ la stazionaria $\left(\frac12,\frac12\right)$ è unica, ma partendo da $(1,0)$ non ci si arriva mai. L'aperiodicità serve per la **convergenza**. A lezione le due cose sono state dette insieme.

> [!question] Domanda tipica d'esame
> Definisci il random surfer e ricava $v^{(t+1)}=Mv^{(t)}$ dalla legge della probabilità totale. Dimostra che la massa si conserva. Quali condizioni sul grafo garantiscono che la distribuzione stazionaria sia unica e venga raggiunta da ogni partenza?
>
> *Traccia (nostra).* $\Pr[X_{t+1}=i]=\sum_jM_{ij}\Pr[X_t=j]$. Conservazione: $\mathbf 1^TM=\mathbf 1^T$ (colonne a somma 1), quindi $\mathbf 1^TMv=\mathbf 1^Tv=1$. Condizioni: grafo fortemente connesso (irriducibile) e aperiodico. Controesempio: $a\leftrightarrow b$ oscilla tra $(1,0)$ e $(0,1)$.
### Calcolare l'autovettore
- Con l'**eliminazione di Gauss** si paga $O(N^3)$: impensabile sul web.
- Con il **power method** ogni iterazione costa $O(N)$, perché il grafo è molto **sparso**: i gradi variano tantissimo, ma il grado medio di una pagina è, a memoria del docente, tra 10 e 20, contro miliardi di nodi. Il teletrasporto rende densa la matrice, ma la parte da calcolare resta quella sparsa ([lezione 19](#Calcolare%20PageRank%20in%20modo%20efficiente)).
### La struttura del web
Analisi di una decina di anni fa, da prendere "con le molle", mostrano questa struttura:
- **SCC**: un grande nucleo centrale **fortemente connesso**;
- **IN**: nodi da cui si raggiunge il nucleo, ma che dal nucleo non si raggiungono;
- **OUT**: nodi raggiungibili dal nucleo, da cui non si torna indietro;
- **tendrils** (viticci): nodi raggiungibili solo da IN e che non portano al nucleo, oppure cammini che arrivano a OUT dall'esterno;
- **tubes**: cammini che vanno da IN a OUT senza passare dal nucleo;
- **componenti isolate**.

Il web quindi **non** è fortemente connesso, e le ipotesi del teorema non valgono: per questo servono i correttivi.
### Eliminare i dead end
I due problemi visti la volta precedente:
- le **spider trap** concentrano tutta la massa in una piccola componente;
- i **dead end** la fanno sparire. Nella matrice la colonna di un dead end è nulla, e la matrice si dice **substocastica**: la norma del vettore tende a zero. È come un circuito idraulico con 50 litri d'acqua e un buco: se il buco è raggiungibile da ogni punto, prima o poi se ne va tutta l'acqua.

Il teletrasporto risolve entrambi, "due piccioni con una fava". C'è però un altro metodo, più artigianale ("cacciavite") ma carino dal punto di vista algoritmico, per i soli dead end: il **pruning ricorsivo**.

> [!quote] Pruning dei dead end
> 1. Finché il grafo ha un dead end, lo si rimuove insieme ai suoi archi **entranti**. La rimozione può creare nuovi dead end: si ricontrolla ogni volta.
> 2. Sul sottografo rimasto, senza dead end, si calcola PageRank con il power method, come se i nodi rimossi non fossero mai esistiti.
> 3. Si reinseriscono i nodi rimossi in ordine **inverso**. A ciascuno si assegna la massa che gli arriva dai predecessori, con i gradi uscenti del grafo **originale**:
>
> $$r_j=\sum_{i\to j}\frac{r_i}{d_i}$$

> [!example] Pruning su cinque nodi
> Si modifica il grafo di prima: C non punta più ad A, ma a un nuovo nodo E senza uscite. Archi: $A\to B,C,D$; $B\to A,D$; $C\to E$; $D\to B,C$.
>
> **Rimozione.** E è un dead end: si toglie, con l'arco $C\to E$. Ora C è un dead end: si toglie, con gli archi $A\to C$ e $D\to C$. Restano A, B, D, tutti con almeno un'uscita.
>
> **PageRank del sottografo.** Archi rimasti: $A\to B,D$; $B\to A,D$; $D\to B$. Nell'ordine A, B, D
>
> $$M=\begin{pmatrix}0&\frac12&0\\ \frac12&0&1\\ \frac12&\frac12&0\end{pmatrix}\qquad r=\begin{pmatrix}\frac29\\[2pt] \frac49\\[2pt] \frac39\end{pmatrix}$$
>
> Verifica: $\frac12\cdot\frac49=\frac29$; $\frac12\cdot\frac29+\frac39=\frac49$; $\frac12\cdot\frac29+\frac12\cdot\frac49=\frac39$.
>
> **Reinserimento**, prima C e poi E. In C entrano A (grado originale 3) e D (grado originale 2):
>
> $$r_C=\frac{r_A}3+\frac{r_D}2=\frac2{27}+\frac16=\frac{13}{54}$$
>
> In E entra solo C, che ha grado 1 e gli passa tutto: $r_E=r_C=\frac{13}{54}$.

Il vettore finale **non** è una distribuzione di probabilità: la somma è $1+2\cdot\frac{13}{54}=\frac{40}{27}\approx1.48$, perché il grafo è stato modificato artificialmente. È comunque un punteggio utilizzabile per ordinare le pagine (nostra osservazione).

**Domanda di uno studente**: i dead end si eliminano quando il surfer li trova, o prima? Prima: il surfer è solo un'**interpretazione** dell'analisi. In pratica si lavora sulla matrice di adiacenza con normali algoritmi su grafi, si tolgono i pozzi in un ordine qualunque, si ricontrolla, e solo alla fine si applica il power method.

> [!info] Limiti del metodo (nostra aggiunta)
> Il pruning elimina i dead end, non le **spider trap**: il sottografo rimasto non è detto che sia fortemente connesso, come invece accade nell'esempio. Per quelle serve comunque il teletrasporto. In un grafo senza cicli, inoltre, il pruning cancella tutti i nodi.

> [!question] Domanda tipica d'esame
> Descrivi l'eliminazione ricorsiva dei dead end e il reinserimento, e applicala a un piccolo grafo. Perché l'ordine di reinserimento deve essere inverso? Il risultato è una distribuzione di probabilità?
>
> *Traccia (nostra).* Un nodo rimosso prende il rank dai predecessori, che devono averlo già: il predecessore di E è C, rimosso dopo E, quindi va reinserito prima. Nell'esempio $r=\left(\frac29,\frac49,\frac39\right)$ su A, B, D, poi $r_C=r_E=\frac{13}{54}$. La somma è $\frac{40}{27}>1$: non è una distribuzione.
### L'algoritmo completo
Da qui si usano le slide ch05-linkanalysis_andy_II-11-12-23; quando non è detto altro, i numeri di pagina si riferiscono a questo file. Si riparte dagli esempi e dalla "meravigliosa equazione" (pp. 2-3), il cui impatto, racconta il docente, è stato perfino paragonato a quello di $E=mc^2$:

$$r=\beta M\cdot r+\left[\frac{1-\beta}N\right]_N$$

> [!quote] PageRank, algoritmo completo (slide p. 4)
> Input: un grafo diretto $G$, che può avere spider trap **e dead end**, e il parametro $\beta$. Output: il vettore $r$.

```pseudo
\begin{algorithm}
\caption{PageRank($G, \beta, \varepsilon$)}
\begin{algorithmic}
\State $r_j^{(0)} \gets 1/N$ per ogni $j$; $t \gets 0$
\Repeat
	\State $t \gets t + 1$
	\For{ogni nodo $j$}
		\State $r_j' \gets \sum_{i \to j} \beta \, r_i^{(t-1)} / d_i$ \Comment{$0$ se $j$ non ha archi entranti}
	\EndFor
	\State $S \gets \sum_j r_j'$ \Comment{massa rimasta}
	\For{ogni nodo $j$}
		\State $r_j^{(t)} \gets r_j' + (1 - S)/N$ \Comment{si reinserisce la massa persa}
	\EndFor
\Until{$\sum_j \lvert r_j^{(t)} - r_j^{(t-1)} \rvert \leq \varepsilon$}
\State \Return $r^{(t)}$
\end{algorithmic}
\end{algorithm}
```

Il punto delicato è il termine $\frac{1-S}N$ al posto di $\frac{1-\beta}N$. **Senza** dead end la massa rimasta è $S=\beta$ e i due termini coincidono. **Con** i dead end si perde anche la massa che era su quei nodi, quindi $1-S>1-\beta$: misurando $S$ a ogni passo si redistribuisce esattamente ciò che manca, e il vettore somma sempre a 1.

> [!warning] Refuso nella nota a mano (slide p. 4)
> La nota a mano dice "$S\equiv(1-\beta)$ iff $G$ has no dead ends". È la massa **persa**, $1-S$, a essere uguale a $1-\beta$; cioè $S=\beta$.

> [!example] Un passo con un dead end (nostra aggiunta)
> Grafo $y\to y,a$; $a\to y,m$; $m$ senza uscite; $\beta=0.8$; partenza uniforme.
> - $r'_y=0.8\left(\frac16+\frac16\right)=\frac4{15}$, $r'_a=0.8\cdot\frac16=\frac2{15}$, $r'_m=0.8\cdot\frac16=\frac2{15}$, quindi $S=\frac8{15}<0.8$.
> - A ogni nodo si aggiunge $\frac{1-S}3=\frac7{45}$: $r=\left(\frac{19}{45},\frac{13}{45},\frac{13}{45}\right)$, che somma a 1.
>
> Al limite si ottiene $\left(\frac{35}{81},\frac{25}{81},\frac{21}{81}\right)$.

> [!question] Domanda tipica d'esame
> Scrivi l'algoritmo PageRank per un grafo con dead end e spider trap. A cosa serve $S$, e quanto vale quando non ci sono dead end?
>
> *Traccia (nostra).* $r'_j=\sum_{i\to j}\beta r_i/d_i$, $S=\sum_jr'_j$, $r_j=r'_j+\frac{1-S}N$, finché la variazione in norma $L_1$ è al più $\varepsilon$. $S$ è la massa rimasta: vale $\beta$ senza dead end, meno se ce ne sono. Nell'esempio $S=\frac8{15}$.
### PageRank per argomento
Un primo limite (p. 5): il popularity score è "integralista", ignora l'interesse dell'utente. Se cerco sport, il teletrasporto mi manda con la stessa probabilità su qualunque pagina del mondo.

> [!info] Hub e autorità
> Un sistema alternativo, di **Kleinberg**, usa due punteggi per pagina, *hub* e *authority*. Il docente dice di non trattarlo, perché preferisce i protocolli basati su una passeggiata aleatoria; lo fa la prof.ssa Di Ianni alla magistrale, nel corso di Analisi di Reti (nomi come trascritti). Un riassunto dalle slide è in fondo alla sezione.

L'idea (pp. 7-8): raggruppare le pagine in **grandi aree** (storia, sport, scienza, economia, ...) e fare il teletrasporto **solo sulle pagine dell'area** che interessa. La slide 7 fa l'esempio della query "Trojan", che ha significati diversi per chi si interessa di sport, di storia o di sicurezza informatica.

> [!quote] Definizione (topic-specific PageRank, slide p. 9)
> Sia $S$ l'insieme delle pagine rilevanti per l'argomento (**teleport set**). Si usa la matrice
>
> $$A_{ij}=\begin{cases}\beta M_{ij}+\dfrac{1-\beta}{|S|}&\text{se }i\in S\\[6pt]\beta M_{ij}&\text{altrimenti}\end{cases}$$
>
> Per ogni insieme $S$ si ottiene un vettore diverso $r_S$.

Qui $i$ è la riga, cioè la destinazione. $A$ resta stocastica: ogni colonna somma a $\beta+|S|\cdot\frac{1-\beta}{|S|}=1$. Il calcolo resta quello sparso: si moltiplica per $\beta M$ e poi si somma $\frac{1-\beta}{|S|}$ alle sole componenti in $S$. Le slide aggiungono che si possono dare **pesi diversi** alle pagine di $S$.

> [!example] Quattro nodi (slide p. 10)
> Archi: $1\to2$, $1\to3$, $2\to1$, $3\to4$, $4\to3$. Con $S=\{1\}$ e $\beta=0.8$:
>
> | Nodo | $t=0$ | $t=1$ | $t=2$ | ... | stabile |
> |---|---|---|---|---|---|
> | 1 | $0.25$ | $0.4$ | $0.28$ | ... | $0.294$ |
> | 2 | $0.25$ | $0.1$ | $0.16$ | ... | $0.118$ |
> | 3 | $0.25$ | $0.3$ | $0.32$ | ... | $0.327$ |
> | 4 | $0.25$ | $0.2$ | $0.24$ | ... | $0.261$ |
>
> Il primo passo per il nodo 1: $0.8\cdot0.25+0.2=0.4$; il $+0.2$ va **solo** al nodo 1.
>
> Con il teletrasporto standard ($S=\{1,2,3,4\}$, stesso $\beta$) il nodo 1 avrebbe $0.13$: restringendo $S$ a $\{1\}$ sale a $0.29$. I vettori completi, ricalcolati (la slide in alcuni casi tronca le cifre):
>
> | $S$ | $\beta$ | $r_1$ | $r_2$ | $r_3$ | $r_4$ |
> |---|---|---|---|---|---|
> | $\{1,2,3,4\}$ | $0.8$ | $0.132$ | $0.103$ | $0.397$ | $0.368$ |
> | $\{1,2,3\}$ | $0.8$ | $0.176$ | $0.137$ | $0.381$ | $0.305$ |
> | $\{1,2\}$ | $0.8$ | $0.265$ | $0.206$ | $0.294$ | $0.235$ |
> | $\{1\}$ | $0.8$ | $0.294$ | $0.118$ | $0.327$ | $0.261$ |
> | $\{1\}$ | $0.9$ | $0.168$ | $0.076$ | $0.398$ | $0.358$ |
> | $\{1\}$ | $0.7$ | $0.397$ | $0.139$ | $0.273$ | $0.191$ |
>
> Più $\beta$ è piccolo, più pesa il teletrasporto e più massa va al nodo 1. I nodi 3 e 4 formano una spider trap e con $\beta$ grande assorbono di più.

**Come si conosce l'interesse dell'utente**: esplicitamente, scegliendo un motore ristretto (Google Scholar cerca solo articoli scientifici), oppure con la **profilazione**, a partire dalle ricerche precedenti. Più aree si creano, più servono motori con parametri diversi, come se ciascuno vedesse un sottografo diverso.

**Come si costruisce $S$**: è un lavoro impegnativo, fuori dal corso, di chi si occupa di web information retrieval. A mano è impensabile su tutto il web, quindi si usano sistemi automatici.

> [!info] Dalle slide, pp. 11-20 (saltate a lezione, salvo la profilazione dell'utente)
> - **Quale argomento usare** (p. 11): le 16 categorie principali della directory DMOZ; l'utente sceglie da un menu, oppure si classifica la query, o si usa il contesto (la pagina da cui parte, la storia delle ricerche: "basketball" seguito da "Jordan", i segnalibri).
> - **Random walk with restarts** (pp. 12-16): se $S$ contiene un **solo** nodo, il PageRank misura la **vicinanza** degli altri nodi a quello. È meglio del cammino minimo, che ignora la presenza di più collegamenti e l'effetto dei nodi di grado 1, e del flusso su reti, che non penalizza i cammini lunghi.
> - **SimRank** (pp. 17-19): la stessa idea su grafi $k$-partiti (autori, conferenze, tag), con $S=\{u\}$. Esempio: la conferenza più simile a ICDM. Va ripetuto per ogni nodo $u$, quindi è adatto a grafi più piccoli del web.
> - **Riepilogo** (p. 20): PageRank normale, teletrasporto uniforme; per argomento (o *personalized*), teletrasporto su un insieme, anche con pesi diversi; random walk with restarts, teletrasporto sempre sullo stesso nodo.
### Web spam e term spam
> [!quote] Definizione (slide p. 22)
> **Spamming** è ogni azione deliberata per far salire una pagina nei risultati di un motore di ricerca in misura sproporzionata al suo valore reale. Lo **spam** sono le pagine che ne risultano.

Con il boom dell'e-commerce sono nate società che si fanno pagare per far salire una pagina nei risultati (il settore **SEO**, *search engine optimization*, contesterebbe la definizione, nota la slide). Le slide stimano che il 10-15% delle pagine sia spam: numeri di oltre dieci anni fa, avverte il docente, da prendere con cautela.

Le tecniche che agiscono sul **contenuto** si chiamano **term spam** (pp. 23-25): ripetere mille volte una parola con il colore dello sfondo, o copiare il testo della prima pagina nei risultati. PageRank le batte (pp. 26-27), perché crede a ciò che gli **altri** dicono di una pagina, non a ciò che la pagina dice di sé.

> [!info] Il testo dei link (dalle slide, pp. 26-28)
> Oltre a PageRank, Google usa l'**anchor text**, le parole visibili di un link e quelle vicine, come descrizione della pagina di **destinazione**. Anche questo si può manipolare: la p. 28 mostra la ricerca "miserable failure", che nel 2005 portava alla biografia di George W. Bush.
### La spam farm
Capito come funziona PageRank, gli spammer hanno cominciato a ragionare anche loro sui **grafi**: è il **link spam**.

**Primo tentativo**: creare mille pagine che puntano alla propria, magari puntandosi anche tra loro. Non rende molto: nessuna pagina importante punta a quelle mille, quindi hanno poco rank da trasferire. È un circolo vizioso tutto interno, "io e mamma".

**Tentativo efficace.** Dal punto di vista dello spammer ci sono tre tipi di pagine (p. 31):
- **inaccessibili**: non può modificarle (il sito della NASA, i siti istituzionali);
- **accessibili**: non sono sue, ma può scriverci qualcosa, come i **commenti** di un blog o di un quotidiano autorevole, e quindi metterci un link;
- **possedute**: le controlla del tutto.

> [!quote] Link farm (slide pp. 32-33)
> Per massimizzare il PageRank di una pagina bersaglio $t$:
> 1. si ottengono più link possibile verso $t$ da pagine **accessibili**;
> 2. si creano $M$ pagine possedute (*farm pages*, anche milioni), ciascuna collegata con $t$ in **entrambe** le direzioni: $t$ punta a tutte, e ognuna punta solo a $t$.

Il pericolo sta nel fatto che le pagine accessibili ricevono molto rank da quelle inaccessibili: i commenti del New York Times stanno su una pagina autorevolissima.
#### Analisi
Siano $N$ il numero di pagine del web, $M\ll N$ il numero di pagine possedute dallo spammer (qui $M$ è un numero, non la matrice), $x$ il contributo di rank che arriva a $t$ dalle pagine accessibili, $y$ il PageRank di $t$.

> [!quote] Risultato (slide pp. 34-35)
>
> $$y\approx\frac x{1-\beta^2}+c\,\frac MN\qquad\text{con }c=\frac\beta{1+\beta}$$

**Dimostrazione.**
1. Ogni farm page riceve un $M$-esimo del rank di $t$, scalato di $\beta$, più il teletrasporto:

$$r_{farm}=\frac{\beta y}M+\frac{1-\beta}N$$

2. La pagina $t$ riceve $x$ dalle accessibili, tutto il rank delle $M$ farm page (hanno un solo arco uscente) scalato di $\beta$, e il suo teletrasporto:

$$y=x+\beta M\left[\frac{\beta y}M+\frac{1-\beta}N\right]+\frac{1-\beta}N=x+\beta^2y+\frac{\beta(1-\beta)M}N+\frac{1-\beta}N$$

3. L'ultimo termine è trascurabile, perché $N$ è enorme. Portando $\beta^2y$ a sinistra:

$$(1-\beta^2)\,y\approx x+\beta(1-\beta)\frac MN$$

4. Si divide per $1-\beta^2=(1-\beta)(1+\beta)$:

$$y\approx\frac x{1-\beta^2}+\frac{\beta(1-\beta)}{(1-\beta)(1+\beta)}\cdot\frac MN=\frac x{1-\beta^2}+\frac\beta{1+\beta}\cdot\frac MN\qquad\blacksquare$$

I due termini dicono cose diverse:
- $\frac x{1-\beta^2}$ è un **moltiplicatore** del rank rubato alle pagine accessibili. Con $\beta=0.85$ vale $\frac1{1-0.7225}\approx3.6$. Cresce con $\beta$: se $\beta\to1$ il denominatore va a zero. È un altro elemento da valutare nella scelta di $\beta$.
- $c\frac MN$ cresce con il numero di pagine false e non richiede alcun link esterno. Nasce dal **teletrasporto**, che regala a ogni pagina, anche falsa, $\frac{1-\beta}N$. Aumentando $M$ si può far crescere $y$ quanto si vuole (p. 35).

> [!example] Ordini di grandezza (nostra aggiunta)
> Con $\beta=0.85$ si ha $c=\frac{0.85}{1.85}\approx0.46$. Con $N=10^9$ e $M=10^7$ pagine false, anche con $x=0$, si ottiene $y\approx0.46\cdot10^{-2}=4.6\cdot10^{-3}$, cioè circa 4,6 milioni di volte il rank medio $\frac1N=10^{-9}$. "Quanto si vuole" ha comunque un limite: $M\leq N$, quindi questo termine non supera $c<\frac12$.

> [!question] Domanda tipica d'esame
> Descrivi la struttura di una spam farm e ricava il PageRank della pagina bersaglio, $y\approx\frac x{1-\beta^2}+\frac\beta{1+\beta}\frac MN$. Quale termine dipende dal teletrasporto? Come influisce $\beta$?
>
> *Traccia (nostra).* Pagine accessibili $\to t$, e $t\leftrightarrow$ ciascuna delle $M$ farm page. Farm page: $\frac{\beta y}M+\frac{1-\beta}N$. Quindi $y=x+\beta^2y+\beta(1-\beta)\frac MN$, trascurando $\frac{1-\beta}N$, e si divide per $1-\beta^2$. Il termine in $\frac MN$ viene dal teletrasporto sulle farm page. Con $\beta=0.85$: $y\approx3.6\,x+0.46\frac MN$.
### Difendersi dallo spam
Il docente presenta tre difese (p. 37).

**1. Riconoscere le strutture.** Le spam farm hanno forme riconoscibili: tantissime pagine collegate allo stesso modo a una stessa pagina. È un problema di **subgraph detection**, molto studiato in algoritmica sin dagli anni '60. Trovata la struttura, il motore assegna rank 0 a quelle pagine. La slide avverte che parte un'altra guerra, tra chi nasconde le farm e chi le cerca.

**2. Riconoscere i duplicati.** Le pagine di una farm sono spesso molto simili anche nel contenuto. Si applicano le tecniche per la [similarità tra documenti](03%20-%20Ricerca%20di%20oggetti%20simili.md#Shingling%20e%20min-hashing) viste a inizio corso: se molte pagine sono quasi uguali se ne tiene una sola. Tutto questo avviene sul grafo che i crawler hanno costruito nel data center del motore, non sul web reale.

**3. TrustRank.** Il termine $c\frac MN$ esiste perché il teletrasporto arriva su tutte le pagine, comprese quelle false.

> [!quote] TrustRank (slide p. 37)
> È un PageRank **per argomento** in cui il teleport set è un insieme di pagine **fidate** (*trusted pages*), ad esempio i domini `.edu`.

Si sceglie, per ogni argomento importante, un insieme di pagine verificate come autorevoli, e ci si teletrasporta solo lì. Le milioni di pagine false non ricevono più teletrasporto e il termine in $\frac MN$ **sparisce**. Rifacendo il conto (nostra aggiunta): ogni farm page ha $\frac{\beta y}M$, quindi $y=x+\beta^2y$ e $y=\frac x{1-\beta^2}$. Resta il moltiplicatore, ma applicato solo al rank ottenuto davvero dalle pagine accessibili.

Il costo è mantenere l'insieme fidato: va verificato e aggiornato di continuo, e se la selezione è troppo severa si rischia di escludere pagine autorevoli, cosa altrettanto grave per un motore di ricerca.

> [!info] TrustRank in dettaglio (dalle slide, pp. 38-43; a lezione solo l'idea)
> - **Principio** (p. 38): *approximate isolation*, è raro che una pagina buona punti a una cattiva. Si prende un campione di pagine seme e un oracolo umano separa le buone dallo spam: è costoso, quindi i semi devono essere pochi.
> - **Propagazione** (pp. 39-40): ogni pagina fidata ha fiducia 1; una pagina $p$ con fiducia $t_p$ e insieme di link uscenti $o_p$ trasferisce $\beta\frac{t_p}{|o_p|}$ a ciascuna destinazione, e i contributi si sommano. Le pagine sotto una **soglia** si marcano come spam.
> - **Perché** (p. 41): la fiducia si **attenua** con la distanza e si **divide** tra i link uscenti.
> - **Scelta dei semi** (pp. 42-43): devono essere pochi, ma ogni pagina buona deve essere raggiungibile con cammini brevi. Si prendono le prime $k$ pagine per PageRank, oppure domini controllati come `.edu`, `.mil`, `.gov`.

> [!info] Spam mass (dalle slide, pp. 44-45, non visto a lezione)
> Quale frazione del rank di una pagina viene dallo spam? Se $r_p$ è il PageRank di $p$ e $r_p^+$ quello con teletrasporto sulle sole pagine fidate, si pone $r_p^-=r_p-r_p^+$ e la **spam mass** di $p$ è $\frac{r_p^-}{r_p}$. Le pagine con spam mass alta sono considerate spam.

> [!question] Domanda tipica d'esame
> Quali tecniche contrastano il link spam? Definisci TrustRank e spiega, con l'analisi della spam farm, perché elimina il contributo $\frac MN$. Qual è il suo costo?
>
> *Traccia (nostra).* Riconoscimento di sottografi sospetti, riconoscimento di pagine quasi duplicate, TrustRank. Teletrasporto solo su pagine fidate: le farm page perdono $\frac{1-\beta}N$, resta $y=x+\beta^2y$, cioè $y=\frac x{1-\beta^2}$. Costo: scegliere e aggiornare l'insieme fidato senza escludere pagine buone.
### Hub e autorità (pp. 46-60, non visto a lezione)
> [!info] HITS, dalle slide
> **HITS** (*Hypertext-Induced Topic Selection*, Kleinberg 1998) assegna a ogni pagina **due** punteggi. Le **autorità** contengono l'informazione (la home di un giornale); gli **hub** puntano alle autorità (un elenco di giornali). Un buon hub punta a molte buone autorità, e una buona autorità è puntata da molti buoni hub.
>
> Con $A_{ij}=1$ se $i\to j$ e 0 altrimenti, si parte da $a_i=h_i=\frac1{\sqrt N}$ e si ripete fino a convergenza
>
> $$a=A^T\,h\qquad h=A\,a\qquad\text{e si normalizzano }a\text{ e }h\text{ in norma euclidea}$$
>
> Sotto ipotesi ragionevoli $h$ converge all'autovettore principale di $AA^T$ e $a$ a quello di $A^TA$: è di nuovo un power method.
>
> **Confronto** (p. 60): entrambi si chiedono quanto vale un link da $u$ a $v$. In PageRank dipende dai link **entranti** in $u$, in HITS dagli altri link **uscenti** da $u$.
### Prossimi passi
Con questa lezione finisce la parte nuova del corso. Giovedì 17/12 c'è l'esercitazione del dottor Pepè Sciarria, martedì 22/12 il ripasso sugli argomenti scelti dagli studenti; dopo le vacanze le ultime due lezioni del dottor Pepè Sciarria.
