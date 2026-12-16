---
tags:
  - calcolo-numerico
  - metodi-iterativi
  - sistemi-lineari
  - jacobi
  - gauss-seidel
slide: []
---
# Metodi iterativi per sistemi lineari
## Metodi iterativi stazionari: consistenza e convergenza
Lezione 14 (19/11/2026): inizio dell'ultimo argomento del corso, i metodi iterativi stazionari per sistemi lineari, con le definizioni di consistenza e convergenza, la condizione necessaria e sufficiente di convergenza $\rho(P)<1$, una condizione sufficiente (norma indotta) e due condizioni necessarie (traccia e determinante), e due esempi.

Finita l'analisi delle matrici ([03 - Analisi delle matrici](03%20-%20Analisi%20delle%20matrici.md)), comincia l'**ultimo argomento** del corso: la risoluzione dei sistemi lineari con **metodi iterativi**. Gli strumenti della lezione precedente (raggio spettrale, norme matriciali indotte, il teorema su $P^k\to O$) vengono usati subito.
### Il problema
È dato un sistema lineare

$$Ax=b\tag{S}$$

dove $b\in\mathbb{C}^n$ (che può avere anche tutte le componenti reali, perché $\mathbb{C}^n\supset\mathbb{R}^n$) e $A\in\mathbb{C}^{n\times n}$ è **invertibile**. In tal caso il sistema (S) ha un'**unica soluzione**

$$x=A^{-1}b$$

che si ottiene moltiplicando entrambi i membri di (S) a sinistra per $A^{-1}$: $A^{-1}Ax=Ix=x$.

> [!info] Perché $A$ invertibile
> Per un sistema quadrato $n\times n$, il **teorema di Rouché–Capelli** (dal corso di geometria, che per i matematici è "algebra lineare") dice che se $A$ è invertibile la soluzione esiste ed è unica. Se $A$ non è invertibile ci sono solo due possibilità: il sistema non ha **nessuna** soluzione, oppure ne ha **infinite**. Un sistema lineare non può avere, ad esempio, esattamente due soluzioni: o una, o zero, o infinite.

Ci si propone di risolvere (S) con un **metodo iterativo**, cioè un metodo che, a partire da un vettore iniziale $x^{(0)}\in\mathbb{C}^n$ scelto dall'utente (l'*initial guess*, un input del metodo), costruisce una successione di vettori

$$x^{(0)},\ x^{(1)},\ x^{(2)},\ \dots$$

applicando una certa regola, quella del metodo: l'utente fornisce solo $x^{(0)}$, tutti gli altri termini li calcola il metodo. Da questa successione si vogliono due cose:
- **deve essere facile da costruire**: i termini $x^{(1)},x^{(2)},\dots$ devono essere facili da calcolare. Se fosse complicato, tanto varrebbe risolvere direttamente il sistema con il metodo di Gauss;
- **deve convergere (componente per componente) alla soluzione $x=A^{-1}b$, qualunque sia $x^{(0)}$**.

> [!info] Convergenza componente per componente e "qualunque sia $x^{(0)}$"
> - Quando non si specifica, "convergere" vuol dire convergere **componente per componente**. Come visto nelle lezioni sulle norme, la convergenza componente per componente è la convergenza in norma $\infty$, e siccome tutte le norme vettoriali sono equivalenti equivale alla convergenza in una **qualsiasi** norma: è un concetto "assoluto".
> - "Qualunque sia $x^{(0)}$" è un'aggiunta importante. L'utente in generale non ha informazioni sulla soluzione e sceglie $x^{(0)}$ a caso; vuole la garanzia che la successione converga a $x$ comunque scelga $x^{(0)}$. Se poi ha qualche informazione e sceglie un $x^{(0)}$ già vicino a $x$, la successione ci metterà poco ad arrivarci, ma ci si vuole "coprire le spalle".
### Metodi iterativi stazionari
Si vedranno metodi iterativi per la soluzione di (S) di questa forma:

$$\begin{cases}x^{(0)}\ \text{dato}\\x^{(k+1)}=Px^{(k)}+q,\qquad k=0,1,2,\dots\end{cases}\tag{M}$$

dove $P\in\mathbb{C}^{n\times n}$ è una matrice fissata detta **matrice d'iterazione** e $q\in\mathbb{C}^n$ è un vettore fissato (che non ha un nome particolare). (S) sta per *sistema*, (M) per *metodo*.

Un metodo della forma (M) si chiama **metodo iterativo stazionario**: "stazionario" perché a ogni iterazione fa sempre la stessa operazione (prende il vettore precedente, lo moltiplica per $P$ e somma $q$). I metodi **non stazionari**, in cui ad esempio la matrice $P_k$ cambia a ogni iterazione, sono più complicati e non si vedono nel corso.
### Consistenza
#### Osservazione
Supponiamo che una successione $\{x^{(k)}\}_{k=0,1,2,\dots}$ generata dal metodo (M) converga a un vettore (qualsiasi)

$$x^{(\infty)}=\lim_{k\to\infty}x^{(k)}$$

(limite componente per componente). Allora, siccome anche $x^{(k+1)}\to x^{(\infty)}$ e $x^{(k+1)}$ è dato dalla regola del metodo,

$$x^{(\infty)}=\lim_{k\to\infty}x^{(k+1)}=\lim_{k\to\infty}\left(Px^{(k)}+q\right)=Px^{(\infty)}+q$$

L'ultima uguaglianza ($Px^{(k)}+q\to Px^{(\infty)}+q$) si verifica componente per componente. Per la prima componente, con il prodotto righe per colonne (prima riga di $P$ per $x^{(k)}$):

$$\left(Px^{(k)}+q\right)_1=\left(Px^{(k)}\right)_1+q_1=p_{11}x_1^{(k)}+p_{12}x_2^{(k)}+\dots+p_{1n}x_n^{(k)}+q_1$$

$$\xrightarrow{k\to\infty}\ p_{11}x_1^{(\infty)}+p_{12}x_2^{(\infty)}+\dots+p_{1n}x_n^{(\infty)}+q_1=\left(Px^{(\infty)}+q\right)_1$$

perché sono somme di numeri e ogni $x_i^{(k)}\to x_i^{(\infty)}$. Analogamente per le altre componenti (cambia solo l'indice di riga).

**Conclusione.** Se la soluzione $x$ di (S) **non** soddisfa l'equazione

$$x=Px+q$$

allora **non è possibile** che una successione generata dal metodo (M) converga ad $x$: se ci convergesse, $x$ dovrebbe soddisfare l'equazione appena trovata.

Quindi la condizione $x=Px+q$ è **imprescindibile**: senza di essa il metodo "si può prendere e buttare via", perché non c'entra niente con il sistema che si sta risolvendo. Le successioni che produce possono convergere a qualcos'altro, non convergere a niente, divergere: di certo non convergono alla soluzione di (S).
#### Definizione
> [!quote] Definizione (consistenza di un metodo iterativo)
> Il metodo (M) si dice **consistente** con il sistema (S) se la soluzione $x$ di (S) (unica, perché $A$ è invertibile) soddisfa l'equazione
>
> $$x=Px+q\qquad\text{(equazione di consistenza)}$$
### Convergenza
> [!quote] Definizione (convergenza di un metodo iterativo)
> Il metodo (M) per risolvere il sistema (S) si dice **convergente** se per ogni scelta di $x^{(0)}\in\mathbb{C}^n$ la successione prodotta dal metodo a partire da $x^{(0)}$ converge alla soluzione $x$ di (S).

È esattamente quello che si voleva all'inizio. Per l'osservazione precedente, un metodo convergente deve essere come minimo consistente; ma la consistenza non basta, serve una condizione in più, data dal teorema seguente.

> [!info] CNS, CS, CN
> **CNS** = condizione necessaria e sufficiente (un "se e solo se"); **CS** = condizione solo sufficiente; **CN** = condizione solo necessaria.
#### Teorema (CNS di convergenza)
> [!quote] Teorema (CNS di convergenza)
> Supponiamo che il metodo (M) sia consistente con il sistema (S). Allora il metodo (M) è convergente se e solo se
>
> $$\rho(P)<1$$

Il docente lo definisce un teorema **importantissimo, fondamentale** per i metodi iterativi. L'ipotesi di consistenza va sempre messa, "se no non andiamo da nessuna parte". Se $\rho(P)<1$ il metodo converge; se $\rho(P)\geq1$ il metodo non converge.
#### Dimostrazione
Si dimostra **solo** l'implicazione $(\Leftarrow)$: se $\rho(P)<1$ allora il metodo è convergente.

Supponiamo dunque che $\rho(P)<1$ (cioè, siccome $\rho(P)$ è il massimo dei moduli degli autovalori di $P$, tutti gli autovalori di $P$ hanno modulo $<1$) e fissiamo un qualsiasi vettore $x^{(0)}\in\mathbb{C}^n$. Dimostriamo che, indipendentemente dalla scelta di $x^{(0)}$, la successione $\{x^{(k)}\}_{k=0,1,2,\dots}$ prodotta dal metodo (M) converge alla soluzione $x$ di (S).

Per l'ipotesi di consistenza,

$$x=Px+q$$

Inoltre, $\forall k=0,1,2,\dots$ vale l'equazione del metodo, cioè

$$x^{(k+1)}=Px^{(k)}+q,\qquad\forall k=0,1,2,\dots$$

Sottraendo membro a membro si ottiene ($q$ si semplifica e si raccoglie $P$)

$$\underbrace{x^{(k+1)}-x}_{e^{(k+1)}}=\left(Px^{(k)}+q\right)-\left(Px+q\right)=P\underbrace{\left(x^{(k)}-x\right)}_{e^{(k)}},\qquad\forall k=0,1,2,\dots$$

dove $e^{(k)}=x^{(k)}-x$ è l'**errore** al passo $k$. Quindi

$$e^{(k+1)}=Pe^{(k)}\qquad\forall k=0,1,2,\dots\qquad\text{(equazione dell'errore)}$$

**Sviluppo ricorsivo.** Applicando ricorsivamente l'equazione dell'errore fino all'errore iniziale $e^{(0)}$:

$$e^{(k+1)}=P^1e^{(k)}=P^2e^{(k-1)}=P^3e^{(k-2)}=\dots=P^{k+1}e^{(0)}\qquad\forall k=0,1,2,\dots$$

Per trovare l'esponente finale si guarda l'**invariante** della ricorsione: la somma dell'esponente di $P$ e dell'indice dell'errore è sempre $k+1$ ($1+k$, $2+(k-1)$, $3+(k-2)$, ...), quindi quando l'indice dell'errore è $0$ l'esponente di $P$ è $k+1$. Questa ricorsione non velocizza il metodo: serve solo a capire la relazione tra $e^{(0)}$ ed $e^{(k+1)}$.

Scrivendo $k$ al posto di $k+1$ si include anche il caso $k=0$, perché $P^0=I$ e $e^{(0)}=P^0e^{(0)}$:

$$\boxed{e^{(k)}=P^ke^{(0)}\qquad\forall k=0,1,2,\dots}$$

Poiché $\rho(P)<1$, per il teorema ultimo della lezione scorsa si ha che $P^k\xrightarrow{k\to\infty}O$ (la matrice nulla). Allora

$$e^{(k)}=P^ke^{(0)}\xrightarrow{k\to\infty}O\,e^{(0)}=0\quad\Longrightarrow\quad x^{(k)}-x\to0\quad\Longrightarrow\quad x^{(k)}\to x$$

(tutte convergenze componente per componente). $\blacksquare$

Nella dimostrazione non importa quale sia $x^{(0)}$: cambiando $x^{(0)}$ cambia l'errore iniziale $e^{(0)}$, ma qualunque sia $e^{(0)}$ si ha $P^ke^{(0)}\to0$ perché $P^k\to O$. Quindi si ha convergenza come da definizione, a prescindere dal dato iniziale scelto dall'utente.

> [!info] L'implicazione $(\Rightarrow)$ (nostra aggiunta, non fatta a lezione)
> Se $\rho(P)\geq1$, esiste un autovalore $\lambda$ di $P$ con $|\lambda|\geq1$ e autovettore $v\neq0$. Scegliendo $x^{(0)}=x+v$ si ha $e^{(0)}=v$ e quindi $e^{(k)}=P^kv=\lambda^kv$, che non tende a $0$ perché $|\lambda^k|=|\lambda|^k\geq1$. Dunque per questo $x^{(0)}$ la successione non converge a $x$ e il metodo non è convergente.

> [!info] Il teorema usato
> Il "teorema ultimo della lezione scorsa" è [03 - Analisi delle matrici > Teorema sulle potenze di una matrice](03%20-%20Analisi%20delle%20matrici.md#Teorema%20sulle%20potenze%20di%20una%20matrice): $P^k\to O$ se e solo se $\rho(P)<1$.
#### Corollario (CS di convergenza)
> [!quote] Corollario (CS di convergenza)
> Supponiamo che il metodo (M) sia consistente con il sistema (S). Se esiste una norma matriciale **indotta** $\|\cdot\|$ tale che $\|P\|<1$, allora il metodo è convergente.

È una conseguenza del teorema e una condizione **solo sufficiente**: se è soddisfatta si ha convergenza, ma si può avere convergenza anche se non lo è. In pratica si provano le norme indotte che si conoscono: $\|\cdot\|_1$, $\|\cdot\|_2$, $\|\cdot\|_\infty$.

**Dimostrazione.** Poiché $\rho(P)\leq\|P\|$ per ogni norma matriciale indotta (teorema visto la lezione scorsa), se $\|P\|<1$ allora

$$\rho(P)\leq\|P\|<1$$

e il metodo è convergente per il teorema precedente. $\blacksquare$

> [!warning] La norma deve essere indotta
> Il docente sottolinea **indotta**: ad esempio la norma $\|\cdot\|_\infty$ "con una stanghetta" (il massimo dei moduli degli elementi della matrice) non è una norma matriciale indotta (non è submoltiplicativa, mentre tutte le norme indotte lo sono), e per essa la disuguaglianza $\rho(P)\leq\|P\|$ non è garantita. Quella da usare è $\|\cdot\|_\infty$ con la doppia stanghetta, la norma indotta.
#### Corollario (CN di convergenza)
> [!quote] Corollario (CN di convergenza)
> Supponiamo che il metodo (M) sia consistente con il sistema (S) (con $A\in\mathbb{C}^{n\times n}$).
> - Se $|\operatorname{traccia}(P)|\geq n$, allora il metodo **non** è convergente.
> - Se $|\det(P)|\geq1$, allora il metodo **non** è convergente.
>
> Equivalentemente: le condizioni
>
> $$|\operatorname{traccia}(P)|<n\qquad\text{e}\qquad|\det(P)|<1$$
>
> sono **necessarie** per la convergenza del metodo (M).

Sono condizioni **solo necessarie**: se non valgono il metodo non converge e "i giochi sono fatti", ma se valgono non si può concludere niente. Ad esempio una $P$ con traccia $\frac12$ e determinante $\frac1{10}$ soddisfa entrambe, ma non per questo il metodo converge.

> [!info] Quando usarle
> Il docente le userebbe solo quando "si vedono": soprattutto la **traccia**, che si calcola a colpo d'occhio sommando gli elementi diagonali. Non conviene invece calcolare un determinante per poi scoprire magari che è $<1$ e non concludere niente.
#### Dimostrazione
**Primo punto.** Supponiamo che $|\operatorname{traccia}(P)|\geq n$. Dimostro che $\rho(P)\geq1$, per cui il metodo non converge per il teorema precedente. A tal fine dimostro che esiste almeno un autovalore di $P$ di modulo $\geq1$ (allora anche $\rho(P)$, che è il massimo dei moduli degli autovalori, è $\geq1$).

Infatti, siano $\lambda_1,\dots,\lambda_n$ gli autovalori di $P$. Se per assurdo tutti gli autovalori di $P$ fossero di modulo $<1$, allora, siccome la traccia è la somma degli autovalori e usando la disuguaglianza triangolare,

$$|\operatorname{traccia}(P)|=|\lambda_1+\lambda_2+\dots+\lambda_n|\leq|\lambda_1|+|\lambda_2|+\dots+|\lambda_n|<n$$

assurdo! Quindi $\exists\,\lambda_i$ di modulo $|\lambda_i|\geq1$, e dunque $\rho(P)\geq1$. $\blacksquare$

L'idea: gli autovalori sono $n$; se fossero tutti più piccoli di $1$ in modulo, la loro somma non potrebbe avere modulo $\geq n$.

**Secondo punto.** La dimostrazione è identica: si cambia solo l'ipotesi, $|\det(P)|\geq1$ al posto di $|\operatorname{traccia}(P)|\geq n$, e la riga dell'assurdo. Se per assurdo tutti gli autovalori di $P$ fossero di modulo $<1$, siccome il determinante è il prodotto degli autovalori,

$$|\det(P)|=|\lambda_1\lambda_2\cdots\lambda_n|=|\lambda_1|\,|\lambda_2|\cdots|\lambda_n|<1$$

(prodotto di numeri tutti $<1$), assurdo! Il resto è uguale. $\blacksquare$

> [!warning] Modulo del prodotto e modulo della somma
> Per la somma si usa la disuguaglianza triangolare ($\leq$); per il prodotto non c'è nessuna disuguaglianza: il modulo di un prodotto è **esattamente uguale** al prodotto dei moduli.

> [!info] Il caso $n=1$
> Uno studente osserva che per una matrice $1\times1$ la cosa è ovvia: il modulo della traccia è proprio il raggio spettrale. Il punto del corollario è che vale per ogni $n$: per una $50\times50$ con $|\operatorname{traccia}(P)|\geq50$ non è a priori ovvio che $\rho(P)\geq1$, ma lo è per l'argomento per assurdo.
### Esempi
Il docente annuncia tre esempi: i primi due si fanno in questa lezione, il terzo è rimandato alla prossima. I due esempi hanno lo stesso sistema e metodi quasi uguali, e mostrano come una piccola modifica renda convergente un metodo che non lo era.
#### Esempio 1: un metodo consistente ma non convergente
> [!example] Esempio
> Consideriamo il sistema lineare
>
> $$Ax=b,\qquad A=\begin{bmatrix}2&1\\1&2\end{bmatrix},\qquad b=\begin{bmatrix}1\\1\end{bmatrix}\qquad(\det(A)=3\neq0)$$
>
> e il metodo iterativo
>
> $$\begin{cases}x^{(0)}\in\mathbb{C}^2\ \text{dato}\\x^{(k+1)}=(I-A)x^{(k)}+b,\qquad k=0,1,2,\dots\end{cases}$$
>
> - (i) Stabilire se il metodo è consistente con il sistema dato.
> - (ii) Stabilire se il metodo è convergente.
> - (iii) Calcolare le prime 5 iterazioni del metodo partendo da $x^{(0)}=(0,0)^T$ e confrontarle con la soluzione esatta.

Siccome $\det(A)=4-1=3\neq0$, il sistema è invertibile e ha un'unica soluzione.

**(i)** Il metodo assegnato è della forma (M) con $P=I-A$ e $q=b$. La soluzione $x$ non la si conosce (altrimenti il problema sarebbe già risolto), ma si sa che soddisfa $Ax=b$. Strategia: si sostituisce la soluzione $x$ del sistema dato nell'equazione del metodo al posto di $x^{(k)}$ e $x^{(k+1)}$ e si controlla, con passaggi equivalenti, se si ottiene un'identità verificata. Si ottiene

$$x=(I-A)x+b\iff x=x-Ax+b\iff Ax=b\qquad\text{VERO!}$$

Ho ottenuto un'identità verificata, dunque il metodo è consistente con il sistema dato.

> [!warning] Come si verifica la consistenza
> L'uguaglianza $x=(I-A)x+b$ si scrive "materialmente", ma non si sa ancora se è vera: va trasformata con passaggi **equivalenti** ($\iff$) fino a qualcosa che si sa essere vero, cioè $Ax=b$. Se invece si arriva a qualcosa di falso, il metodo non è consistente.

**(ii)** La matrice d'iterazione del metodo è

$$P=I-A=\begin{bmatrix}-1&-1\\-1&-1\end{bmatrix}\ \Longrightarrow\ |\operatorname{traccia}(P)|=|-2|=2\geq2=n$$

e quindi il metodo **non è convergente** per il corollario precedente (CN di convergenza; vale anche il caso di uguaglianza, perché la condizione è $\geq n$). In linea di principio si dovrebbe calcolare il raggio spettrale (la CNS), ma qui la traccia basta.

**(iii)** Si calcola la soluzione esatta con il metodo di Gauss. Il sistema in forma espansa è

$$\begin{cases}2x_1+x_2=1\\x_1+2x_2=1\end{cases}\ \overset{R_2\to R_2-\frac12R_1}{\iff}\ \begin{cases}2x_1+x_2=1\\\frac32x_2=\frac12\end{cases}\iff\begin{cases}x_1=\frac13\\x_2=\frac13\end{cases}\iff x=\begin{bmatrix}1/3\\1/3\end{bmatrix}$$

(la prima equazione non si tocca; per sostituzione all'indietro $x_2=\frac13$ e $x_1=\frac{1-\frac13}{2}=\frac13$). L'equazione del metodo è

$$x^{(k+1)}=Px^{(k)}+b=\begin{bmatrix}-1&-1\\-1&-1\end{bmatrix}x^{(k)}+\begin{bmatrix}1\\1\end{bmatrix}$$

e le prime 5 iterazioni partendo da $x^{(0)}=\begin{bmatrix}0\\0\end{bmatrix}$ sono

$$x^{(1)}=\begin{bmatrix}-1&-1\\-1&-1\end{bmatrix}\begin{bmatrix}0\\0\end{bmatrix}+\begin{bmatrix}1\\1\end{bmatrix}=\begin{bmatrix}1\\1\end{bmatrix}$$

$$x^{(2)}=\begin{bmatrix}-1&-1\\-1&-1\end{bmatrix}\begin{bmatrix}1\\1\end{bmatrix}+\begin{bmatrix}1\\1\end{bmatrix}=\begin{bmatrix}-1\\-1\end{bmatrix}$$

$$x^{(3)}=\begin{bmatrix}-1&-1\\-1&-1\end{bmatrix}\begin{bmatrix}-1\\-1\end{bmatrix}+\begin{bmatrix}1\\1\end{bmatrix}=\begin{bmatrix}3\\3\end{bmatrix}$$

$$x^{(4)}=\begin{bmatrix}-1&-1\\-1&-1\end{bmatrix}\begin{bmatrix}3\\3\end{bmatrix}+\begin{bmatrix}1\\1\end{bmatrix}=\begin{bmatrix}-5\\-5\end{bmatrix}$$

$$x^{(5)}=\begin{bmatrix}-1&-1\\-1&-1\end{bmatrix}\begin{bmatrix}-5\\-5\end{bmatrix}+\begin{bmatrix}1\\1\end{bmatrix}=\begin{bmatrix}11\\11\end{bmatrix}$$

Le iterazioni oscillano allontanandosi sempre di più da $\frac13$: come previsto, il metodo non converge.

> [!info] Verifica (nostra aggiunta)
> Gli autovalori di $P=I-A$ sono $0$ e $-2$, quindi $\rho(P)=2\geq1$, coerente con la CNS. Inoltre $P\begin{bmatrix}1\\1\end{bmatrix}=-2\begin{bmatrix}1\\1\end{bmatrix}$ e $e^{(0)}=-\frac13\begin{bmatrix}1\\1\end{bmatrix}$, quindi $e^{(k)}=P^ke^{(0)}=-\frac13(-2)^k\begin{bmatrix}1\\1\end{bmatrix}$, cioè ogni componente di $x^{(k)}$ vale $\frac13-\frac13(-2)^k$: per $k=1,\dots,5$ si ritrovano $1,-1,3,-5,11$.
#### Esempio 2: un metodo convergente
Stesso sistema e stesso metodo, con un $\frac12$ davanti ad $A$ e uno davanti a $b$: con questa piccola modifica il metodo diventa convergente.

> [!example] Esempio
> Consideriamo il sistema lineare
>
> $$Ax=b,\qquad A=\begin{bmatrix}2&1\\1&2\end{bmatrix},\qquad b=\begin{bmatrix}1\\1\end{bmatrix}\qquad(\det(A)=3\neq0)$$
>
> e il metodo iterativo
>
> $$\begin{cases}x^{(0)}\in\mathbb{C}^2\ \text{dato}\\x^{(k+1)}=\left(I-\frac12A\right)x^{(k)}+\frac12b,\qquad k=0,1,2,\dots\end{cases}$$
>
> - (i) Stabilire se il metodo è consistente con il sistema dato.
> - (ii) Stabilire se il metodo è convergente.
> - (iii) Calcolare le prime 5 iterazioni del metodo partendo da $x^{(0)}=\begin{bmatrix}0\\0\end{bmatrix}$ e confrontarle con la soluzione esatta $x=\begin{bmatrix}1/3\\1/3\end{bmatrix}$.

**(i)** Il metodo è della forma (M) con matrice d'iterazione

$$P=I-\frac12A=\begin{bmatrix}0&-1/2\\-1/2&0\end{bmatrix}$$

e vettore $q=\frac12b$. Sostituendo la soluzione $x$ del sistema nell'equazione del metodo al posto di $x^{(k)}$ e $x^{(k+1)}$ si ottiene

$$x=\left(I-\frac12A\right)x+\frac12b\iff x=x-\frac12Ax+\frac12b\iff\frac12Ax=\frac12b\qquad\text{VERO!}$$

perché $Ax=b$. Ho ottenuto un'identità verificata $\Rightarrow$ il metodo è consistente con il sistema dato.

**(ii)** Qui $\operatorname{traccia}(P)=0$ e $\det(P)=-\frac14$, quindi le condizioni necessarie sono soddisfatte; ma, essendo solo necessarie, non permettono di dire che il metodo converge. Per concludere con certezza si usa la condizione sufficiente, cercando una norma indotta con $\|P\|<1$ (le norme a disposizione sono $\|\cdot\|_1$, $\|\cdot\|_2$, $\|\cdot\|_\infty$). Si ricorda che $\|P\|_\infty$ è il **massimo** delle norme $1$ delle righe di $P$ (indicate con $P_{[1]}$, $P_{[2]}$). Poiché

$$\|P\|_\infty=\max\left(\|P_{[1]}\|_1,\|P_{[2]}\|_1\right)=\max\left(|0|+\left|-\tfrac12\right|,\ \left|-\tfrac12\right|+|0|\right)=\max\left(\tfrac12,\tfrac12\right)=\tfrac12<1$$

e poiché $\|\cdot\|_\infty$ è una norma matriciale indotta, concludiamo per il corollario della CS che il metodo è convergente. Si ottiene anche una stima del raggio spettrale:

$$\rho(P)\leq\|P\|_\infty=\frac12$$

> [!info] Anche la norma 1
> Andava bene anche $\|P\|_1$, il massimo delle norme $1$ delle colonne: anche qui viene $\frac12$. Il docente preferisce la norma $\infty$. Specificare che la norma usata è **indotta** non fa male: è una riga e dimostra che si è capito perché si può applicare il corollario.

**(iii)** L'equazione del metodo è

$$x^{(k+1)}=Px^{(k)}+q=\begin{bmatrix}0&-1/2\\-1/2&0\end{bmatrix}x^{(k)}+\begin{bmatrix}1/2\\1/2\end{bmatrix},\qquad k=0,1,2,\dots$$

Le prime 5 iterazioni partendo da $x^{(0)}=\begin{bmatrix}0\\0\end{bmatrix}$ sono (a destra il valore decimale delle componenti, che sono uguali)

$$x^{(1)}=\begin{bmatrix}0&-1/2\\-1/2&0\end{bmatrix}\begin{bmatrix}0\\0\end{bmatrix}+\begin{bmatrix}1/2\\1/2\end{bmatrix}=\begin{bmatrix}1/2\\1/2\end{bmatrix}\qquad0{,}5$$

$$x^{(2)}=\begin{bmatrix}0&-1/2\\-1/2&0\end{bmatrix}\begin{bmatrix}1/2\\1/2\end{bmatrix}+\begin{bmatrix}1/2\\1/2\end{bmatrix}=\begin{bmatrix}1/4\\1/4\end{bmatrix}\qquad0{,}25$$

$$x^{(3)}=\begin{bmatrix}0&-1/2\\-1/2&0\end{bmatrix}\begin{bmatrix}1/4\\1/4\end{bmatrix}+\begin{bmatrix}1/2\\1/2\end{bmatrix}=\begin{bmatrix}3/8\\3/8\end{bmatrix}\qquad0{,}375$$

$$x^{(4)}=\begin{bmatrix}0&-1/2\\-1/2&0\end{bmatrix}\begin{bmatrix}3/8\\3/8\end{bmatrix}+\begin{bmatrix}1/2\\1/2\end{bmatrix}=\begin{bmatrix}5/16\\5/16\end{bmatrix}\qquad0{,}3125$$

$$x^{(5)}=\begin{bmatrix}0&-1/2\\-1/2&0\end{bmatrix}\begin{bmatrix}5/16\\5/16\end{bmatrix}+\begin{bmatrix}1/2\\1/2\end{bmatrix}=\begin{bmatrix}11/32\\11/32\end{bmatrix}\qquad0{,}34375$$

Ad esempio $x^{(3)}$: $-\frac12\cdot\frac14=-\frac18$ e $\frac12-\frac18=\frac48-\frac18=\frac38$; $x^{(5)}$: $-\frac12\cdot\frac5{16}=-\frac5{32}$ e $\frac{16}{32}-\frac5{32}=\frac{11}{32}$.

La soluzione esatta è $\frac13=0{,}\overline{3}$: le iterazioni oscillano intorno a $\frac13$ avvicinandosi sempre di più (come osservato a lezione, $\frac38$ è "quasi" $\frac39=\frac13$, $\frac5{16}$ è "quasi" $\frac5{15}=\frac13$, $\frac{11}{32}$ è "quasi" $\frac{11}{33}=\frac13$: si manca sempre "di un pelo", ma il denominatore cresce). Con $x^{(3)}$ si "prende" la prima cifra decimale, e manca poco a guadagnare la seconda: si vede chiaramente che il metodo converge, come previsto.

> [!info] Verifica (nostra aggiunta)
> Gli autovalori di $P$ sono $\pm\frac12$, quindi $\rho(P)=\frac12$: la stima $\rho(P)\leq\|P\|_\infty=\frac12$ è in questo caso un'uguaglianza. Inoltre $P\begin{bmatrix}1\\1\end{bmatrix}=-\frac12\begin{bmatrix}1\\1\end{bmatrix}$, quindi ogni componente di $x^{(k)}$ vale $\frac13-\frac13\left(-\frac12\right)^k$: l'errore si dimezza in modulo e cambia segno a ogni iterazione (per $k=5$: $\frac13+\frac1{96}=\frac{11}{32}$).

> [!question] Domanda tipica d'esame
> Enunciare e dimostrare la condizione necessaria e sufficiente di convergenza per un metodo iterativo stazionario $x^{(k+1)}=Px^{(k)}+q$ consistente con $Ax=b$ (almeno l'implicazione $\rho(P)<1\Rightarrow$ convergenza). Traccia: definizioni di consistenza ($x=Px+q$) e di convergenza (per ogni $x^{(0)}$); sottrarre membro a membro equazione di consistenza ed equazione del metodo per ottenere l'equazione dell'errore $e^{(k+1)}=Pe^{(k)}$; sviluppo ricorsivo $e^{(k)}=P^ke^{(0)}$; $\rho(P)<1\Rightarrow P^k\to O\Rightarrow e^{(k)}\to0$, qualunque sia $e^{(0)}$.

> [!question] Domanda tipica d'esame
> Enunciare e dimostrare la condizione sufficiente (norma indotta) e le condizioni necessarie (traccia e determinante) di convergenza. Traccia: $\rho(P)\leq\|P\|<1$ per una norma **indotta**; per assurdo, se tutti gli autovalori avessero modulo $<1$ si avrebbe $|\operatorname{traccia}(P)|\leq\sum|\lambda_i|<n$ (disuguaglianza triangolare) e $|\det(P)|=\prod|\lambda_i|<1$.

> [!question] Domanda tipica d'esame
> Dati un sistema $Ax=b$ e un metodo iterativo stazionario, stabilire se il metodo è consistente, se è convergente, e calcolare alcune iterazioni confrontandole con la soluzione esatta. Traccia: sostituire $x$ nell'equazione del metodo e ridursi con passaggi equivalenti a $Ax=b$; individuare $P$ e controllare prima la traccia ($|\operatorname{traccia}(P)|\geq n\Rightarrow$ non converge), poi una norma indotta ($\|P\|_\infty$ o $\|P\|_1<1\Rightarrow$ converge), altrimenti il raggio spettrale; soluzione esatta con Gauss.

La lezione finisce circa un quarto d'ora prima del solito, così gli studenti possono seguire la lezione successiva (online). Il terzo esempio è rimandato alla prossima lezione, martedì: il docente ricorda la promessa di non sforare il giovedì, in cambio della possibilità di sforare un po' il martedì.
## Metodo con parametro, velocità di convergenza e criterio di arresto del residuo
Lezione 15 (24/11/2026): il terzo esempio rimandato, cioè il metodo di Richardson con parametro $\omega$ sullo stesso sistema della lezione scorsa (consistenza, convergenza tramite la CNS, valore ottimale $\omega_{\text{opt}}$), poi la velocità di convergenza legata a $\rho(P)$, il criterio di arresto del residuo, il perché dell'errore relativo e la stima dell'errore sulla soluzione tramite il numero di condizionamento.

La prima parte della lezione è ancora di esercizi: lo **stesso sistema** degli esempi di [04 - Metodi iterativi per sistemi lineari > Esempi](#Esempi), ma con un metodo che dipende da un **parametro**. Il docente avverte che la lezione sarà breve, anche se è martedì: restano solo velocità di convergenza e criterio di arresto del residuo, "cose neanche difficili".
### Esempio 3: il metodo di Richardson con parametro $\omega$
> [!example] Esempio
> Consideriamo il sistema
>
> $$Ax=b,\qquad A=\begin{bmatrix}2&1\\1&2\end{bmatrix},\qquad b=\begin{bmatrix}1\\1\end{bmatrix}$$
>
> e il metodo iterativo
>
> $$\begin{cases}x^{(0)}\in\mathbb{C}^2\ \text{dato}\\x^{(k+1)}=(I-\omega A)x^{(k)}+\omega b,\qquad k=0,1,2,\dots\end{cases}\qquad\text{(metodo di Richardson–Eulero)}$$
>
> dove $\omega\in\mathbb{R}$ è fissato.
> - (i) Stabilire per quali valori di $\omega$ il metodo è consistente con il sistema dato.
> - (ii) Stabilire per quali valori di $\omega$ il metodo applicato al sistema dato è convergente.

La soluzione del sistema è già nota dalla lezione scorsa: $x=\begin{bmatrix}1/3\\1/3\end{bmatrix}$. Gli esempi 1 e 2 erano i casi particolari $\omega=1$ (metodo non convergente) e $\omega=\frac12$ (metodo convergente); ora si considera un $\omega$ generico. $\omega$ è un parametro **fissato**: si sceglie il numero $\omega$ e si ha il metodo.

**Soluzione.**

**(i)** Il metodo dato è della forma (M) con matrice d'iterazione $P=I-\omega A$ e vettore $q=\omega b$. Come negli esempi precedenti, sostituendo la soluzione $x$ del sistema dato nell'equazione del metodo al posto di $x^{(k)}$ e $x^{(k+1)}$ otteniamo

$$x=(I-\omega A)x+\omega b\iff x=x-\omega Ax+\omega b\iff\omega Ax=\omega b$$

che è un'identità soddisfatta qualunque sia $\omega\in\mathbb{R}$, perché $Ax=b$ ($x$ è la soluzione del sistema). Dunque il metodo è **sempre consistente** con il sistema dato, qualunque sia $\omega$.

**(ii)** La convergenza è più delicata. La volta scorsa si erano usate le condizioni solo sufficienti e solo necessarie, ma lì non c'era un parametro. Qui bisogna stabilire **esattamente** per quali $\omega$ il metodo converge (e quindi, per differenza, per quali non converge): il discorso è "fine" e non ci si può affidare a condizioni che sono solo necessarie o solo sufficienti. Serve la condizione **dirimente**, la CNS ([04 - Metodi iterativi per sistemi lineari > Teorema (CNS di convergenza)](#Teorema%20%28CNS%20di%20convergenza%29)): gli $\omega$ per cui converge sono quelli per cui la CNS è soddisfatta, gli altri sono quelli per cui non lo è, "non si scappa".

La matrice d'iterazione del metodo è

$$P=I-\omega A=\begin{bmatrix}1-2\omega&-\omega\\-\omega&1-2\omega\end{bmatrix}$$

I valori di $\omega$ per cui il metodo converge, in base alla CNS di convergenza, sono precisamente quelli tali che $\rho(P)<1$. Calcoliamo $\rho(P)$. Il polinomio caratteristico è

$$C_P(\lambda)=\det(\lambda I-P)=\begin{vmatrix}\lambda-1+2\omega&\omega\\\omega&\lambda-1+2\omega\end{vmatrix}=(\lambda-1+2\omega)^2-\omega^2=\lambda^2+2(-1+2\omega)\lambda+(-1+2\omega)^2-\omega^2$$

(non serve sviluppare oltre). Siccome il coefficiente di $\lambda$ ha un $2$ davanti, conviene la **formula ridotta** ($-\frac{b}{2}\pm\sqrt{\left(\frac b2\right)^2-ac}$):

$$\lambda_{1,2}=1-2\omega\pm\sqrt{(-1+2\omega)^2-(-1+2\omega)^2+\omega^2}=1-2\omega\pm|\omega|=1-2\omega\pm\omega\ \longrightarrow\ \begin{cases}1-\omega\\1-3\omega\end{cases}$$

I due termini $(-1+2\omega)^2$ sotto radice si semplificano, e si usa la regola

$$\sqrt{\alpha^2}=|\alpha|\qquad\forall\alpha\in\mathbb{R}$$

Ad esempio $\sqrt{(-2)^2}=\sqrt4=2=|-2|$, non $-2$. Siccome però davanti c'è il $\pm$, scrivere $\pm|\omega|$ o $\pm\omega$ è la stessa cosa: se $\omega>0$ si ottengono $1-2\omega+\omega$ e $1-2\omega-\omega$, se $\omega<0$ gli stessi due numeri in ordine inverso. In ogni caso gli autovalori sono $1-\omega$ e $1-3\omega$. Quindi

$$\rho(P)=\max\left(|1-\omega|,\ |1-3\omega|\right)$$

> [!info] Radice di un quadrato nei complessi
> Uno studente chiede se la regola $\sqrt{\alpha^2}=|\alpha|$ valga nei complessi: no, vale per i **reali** (nei complessi il discorso è più difficile). Qui va bene perché $\omega$ è reale.

Dunque il metodo è convergente se e solo se (è una CNS)

$$\rho(P)<1\iff\max\left(|1-\omega|,|1-3\omega|\right)<1\iff\begin{cases}|1-\omega|<1\\|1-3\omega|<1\end{cases}\iff\begin{cases}-1<1-\omega<1\\-1<1-3\omega<1\end{cases}\iff\begin{cases}0<\omega<2\\0<\omega<\frac23\end{cases}\iff\boxed{0<\omega<\frac23}$$

Il massimo fra due numeri è $<1$ esattamente quando **entrambi** sono $<1$. Per risolvere le doppie disequazioni il docente usa un trucco che evita di dividere per un numero negativo (e quindi di dover ricordare che il verso della disequazione si inverte): si porta il termine con $\omega$ dal lato in cui diventa positivo.
- $-1<1-\omega$ (verde): si porta $\omega$ a sinistra e $-1$ a destra, $\omega-1<1$, cioè $\omega<2$.
- $1-\omega<1$ (fucsia): si porta $\omega$ a destra e $1$ a sinistra, $0<\omega$.
- $-1<1-3\omega$: $3\omega<2$, cioè $\omega<\frac23$.
- $1-3\omega<1$: $3\omega>0$, cioè $\omega>0$.

Mettendo a sistema, i valori di $\omega$ per cui il metodo converge sono quelli con $0<\omega<\frac23$ (per tutti gli altri non converge). Coerentemente con la lezione scorsa, $\omega=1$ è fuori e $\omega=\frac12$ è dentro.
#### Osservazione 1: le CN non bastano
Se prendo $\omega=\frac34$ allora il metodo **non converge**, perché $\frac34=0{,}75>\frac23=0{,}\overline6$. Tuttavia

$$P=\begin{bmatrix}-\frac12&-\frac34\\-\frac34&-\frac12\end{bmatrix},\qquad|\det(P)|=\left|\tfrac14-\tfrac9{16}\right|=\left|-\tfrac5{16}\right|=\tfrac5{16}<1,\qquad|\operatorname{traccia}(P)|=|-1|=1<2=n=\text{dim. del sistema}$$

($1-2\cdot\frac34=1-\frac32=-\frac12$; $\frac14-\frac9{16}=\frac4{16}-\frac9{16}$.) Sono soddisfatte le CN di convergenza ([04 - Metodi iterativi per sistemi lineari > Corollario (CN di convergenza)](#Corollario%20%28CN%20di%20convergenza%29)), ma il metodo **non** converge: le CN viste non sono sufficienti a garantire la convergenza.

> [!warning] Non farsi ingannare dalle condizioni necessarie
> Le due CN (traccia e determinante) sono necessarie ma **non sufficienti**: anche quando sono soddisfatte entrambe il metodo può non convergere. Sono "scarse", molto meno interessanti della CNS, che è quella dirimente.
#### Osservazione 2: il valore ottimale $\omega_{\text{opt}}$
Per ogni $\omega\in\left(0,\frac23\right)$ il metodo converge: c'è l'imbarazzo della scelta.

**Domanda:** qual è il miglior valore di $\omega$ che posso prendere?

**Risposta:** il miglior valore di $\omega$ è quello che **minimizza $\rho(P)$**, perché questo valore di $\omega$ è quello che assicura per il metodo la **massima velocità di convergenza** (più piccolo è il raggio spettrale, più rapidamente converge il metodo: si vede subito dopo, in [Velocità di convergenza](#Velocit%C3%A0%20di%20convergenza)).

Nel nostro caso il miglior valore di $\omega$ è quello che minimizza

$$\rho(P)=\max\big(\underbrace{|1-\omega|}_{\text{rossa}},\ \underbrace{|1-3\omega|}_{\text{blu}}\big)$$

che è una funzione di $\omega$. Si procede **graficamente**, disegnando in rosso $|1-\omega|$, in blu $|1-3\omega|$ e in verde il loro massimo.

Per disegnare una funzione con il modulo si disegna la funzione senza modulo e poi si **ribalta** (rispetto all'asse delle ascisse) la parte negativa.
- **Rossa:** $1-\omega$ è una retta che vale $1$ in $\omega=0$ e $0$ in $\omega=1$ (coefficiente angolare $-1$, "spacca il quadretto a metà"); la parte dopo $\omega=1$, negativa, va ribaltata.
- **Blu:** $1-3\omega$ vale anch'essa $1$ in $\omega=0$ e si annulla in $\omega=\frac13$; dopo $\frac13$ va ribaltata.
- **Verde (il massimo):** per $\omega<0$ vince la blu; tra $0$ e un certo valore, che è proprio $\omega_{\text{opt}}$, sta sopra la rossa; da $\omega_{\text{opt}}$ in poi torna a vincere la blu. Il minimo della curva verde si ha nel punto in cui il ramo discendente della rossa incontra il ramo ascendente della blu.

> [!info] Il grafico
> Sull'asse orizzontale $\omega$, su quello verticale i valori. La rossa $|1-\omega|$ scende da $1$ (in $\omega=0$) a $0$ (in $\omega=1$) e poi risale; la blu $|1-3\omega|$, più ripida, scende da $1$ a $0$ (in $\omega=\frac13$) e poi risale. La verde segue la blu per $\omega<0$, la rossa per $0\leq\omega\leq\omega_{\text{opt}}$ e di nuovo la blu per $\omega\geq\omega_{\text{opt}}$: ha la forma di una "V" schiacciata con il vertice nell'intersezione fra il ramo discendente rosso e il ramo ascendente blu, a quota $\frac12$.

Il punto $\omega_{\text{opt}}$ è l'**ascissa del punto d'intersezione** fra le rette di equazione $y=1-\omega$ (ramo discendente della rossa, senza cambio di segno) e $y=-1+3\omega$ (ramo ascendente della blu: per $\omega>\frac13$ si ha $1-3\omega<0$, quindi $|1-3\omega|=-(1-3\omega)=-1+3\omega$). È un problema di geometria analitica: si mettono a sistema le equazioni delle due rette.

$$\begin{cases}y=1-\omega\\y=-1+3\omega\end{cases}\iff\begin{cases}y=1-\omega\\1-\omega=-1+3\omega\end{cases}\iff\begin{cases}y=\frac12=\rho(P)\big|_{\omega=\frac12}\\\omega=\frac12=\omega_{\text{opt}}\end{cases}$$

($4\omega=2$.) Quindi $\omega_{\text{opt}}=\frac12$ è il valore che assicura la maggiore velocità di convergenza, e il raggio spettrale minimo (l'ordinata del punto d'intersezione) è $\rho(P)=\frac12$. Il docente nota che il disegno "non era malaccio": si leggeva già $\frac12$.

> [!info] Collegamento con l'esempio 2 (nostra aggiunta)
> $\omega_{\text{opt}}=\frac12$ è proprio il metodo dell'[esempio 2](#Esempio%202%20un%20metodo%20convergente), dove infatti si era trovato $\rho(P)=\frac12$ e l'errore si dimezzava a ogni iterazione.
#### Esercizio
Esercizio per casa, "praticamente uguale" all'esempio: ancora il metodo di Richardson–Eulero, con un sistema diverso. È un esercizio completo che contiene tutto quello che si è visto negli esempi.

**Esercizio 4.1.** Consideriamo il sistema lineare

$$Ax=b,\qquad A=\begin{bmatrix}1&1\\-2&4\end{bmatrix},\qquad b=\begin{bmatrix}1\\1\end{bmatrix}$$

e il metodo iterativo

$$\begin{cases}x^{(0)}\in\mathbb{C}^2\ \text{dato},\\x^{(k+1)}=(I-\omega A)x^{(k)}+\omega b,\qquad k=0,1,2,\dots\end{cases}$$

dove $\omega\in\mathbb{R}$ è un parametro fissato.
- (i) Stabilire per quali valori di $\omega$ il metodo è consistente con il sistema dato.
- (ii) Stabilire per quali valori di $\omega$ il metodo applicato al sistema dato è convergente.
- (iii) Determinare il valore $\omega_{\text{opt}}$ di $\omega$ che rende minimo il raggio spettrale della matrice d'iterazione del metodo. Quanto vale il raggio spettrale della matrice d'iterazione per $\omega=\omega_{\text{opt}}$?
- (iv) Fissato $\omega=\omega_{\text{opt}}$, calcolare le prime 4 iterazioni del metodo partendo da $x^{(0)}=[0,0]^T$ e confrontarle con la soluzione esatta.
### Velocità di convergenza
Consideriamo il metodo (M) per risolvere il sistema (S) e supponiamo che (M) sia **convergente**, cioè $x=Px+q$, dove $x$ è la soluzione di (S) (consistenza), e $\rho(P)<1$ (CNS). Sia

$$e^{(k)}=x^{(k)}-x$$

l'errore al passo $k$. Si potrebbero dimostrare dei risultati precisi sull'errore, ma sono complicati e non si vedono; basta il seguente asserto. Il docente precisa che **non è un teorema** né una proposizione: è un enunciato un po' impreciso, "spannometrico", che però per i nostri scopi basta.

> [!quote] Enunciato (informale, non è un teorema)
> Fissiamo una norma vettoriale $\|\cdot\|$ (una qualsiasi). Per **quasi tutti** i vettori $x^{(0)}\in\mathbb{C}^n$, l'errore $e^{(k)}=x^{(k)}-x$ commesso dal metodo (M) al passo $k$ soddisfa
>
> $$\|e^{(k)}\|\approx C\,k^m\,\rho(P)^k$$
>
> per ogni $k$ abbastanza grande (in realtà, nella pratica, anche per $k$ piccolo), dove $0\leq m\leq n-1$ dipende solo da $P$ e $C$ è una costante indipendente da $k$. ($m=0$ se $P$ è diagonalizzabile.)

- $\|e^{(k)}\|$ misura quanto è grande l'errore (la norma è la distanza dal vettore nullo).
- Il risultato è asintotico ("per $k$ abbastanza grande"), ma nella pratica si riscontra anche per $k$ piccolo, tipo $k=5,6,7$.
- $n$ è la dimensione del sistema (S). La potenza $m$ spesso e volentieri non c'è: è $0$ quando $P$ è diagonalizzabile, cioè la maggior parte delle volte.
- Anche se $m\neq0$, il termine **asintoticamente dominante** per $k\to\infty$ è $\rho(P)^k$: è un esponenziale e, siccome $\rho(P)<1$ (il metodo converge), tende a $0$ esponenzialmente (come $\left(\frac12\right)^k$), più velocemente di quanto cresca $k^m$.

Si capisce anche **quanto velocemente** l'errore tende a $0$: se $\rho(P)=0{,}99$, che è $<1$ ma "ci picchia", $0{,}99^2$ è ancora circa $0{,}98$ e ci vogliono moltissime iterazioni perché l'errore si riduca; se invece $\rho(P)=0{,}1=10^{-1}$, le potenze sono $10^{-2},10^{-3},10^{-4},\dots$: a ogni passo si guadagna un ordine di grandezza.

Vediamo quindi che la convergenza delle successioni $x^{(0)},x^{(1)},x^{(2)},\dots$ generate dal metodo (M) è **tanto più veloce quanto più $\rho(P)$ è piccolo**.

> [!quote] Definizione (metodo più veloce)
> Dati due metodi $\alpha$ e $\beta$ della forma (M) per risolvere (S), entrambi convergenti, diciamo che $\alpha$ **converge più velocemente** di $\beta$ se
>
> $$\rho(P_\alpha)<\rho(P_\beta)$$
>
> dove $P_\alpha$ e $P_\beta$ sono le matrici d'iterazione di $\alpha$ e $\beta$ rispettivamente.

Entrambi convergenti, perché altrimenti "non c'è partita": quello convergente è migliore. In breve: è più veloce il metodo la cui matrice d'iterazione ha raggio spettrale più piccolo. È esattamente il criterio usato per scegliere $\omega_{\text{opt}}$ nell'esempio 3.
### Criterio di arresto del residuo
La successione di vettori $\{x^{(k)}\}_{k=0,1,2,\dots}$ generata dal metodo (M) per risolvere il sistema (S) a partire da un vettore $x^{(0)}$ scelto dall'utente, **anche quando risulta convergente** alla soluzione $x$ di (S), a un certo punto **deve essere arrestata**: non si può lasciarla andare all'infinito, bisogna fermarsi a un certo vettore quando si è abbastanza vicini alla soluzione. Ci vuole un **criterio di arresto**. Si vede solo questo, che è l'unico che interessa ed è il più usato.

> [!quote] Criterio di arresto del residuo
> Il criterio di arresto più utilizzato è quello del **residuo**: si sceglie una norma vettoriale $\|\cdot\|$ e si arresta la successione al primo vettore $x^{(K)}$ tale che
>
> $$\frac{\|r^{(K)}\|}{\|b\|}\leq\varepsilon\tag{r}$$
>
> dove $r^{(K)}=b-Ax^{(K)}$ è il **residuo** corrispondente a $x^{(K)}$ ed $\varepsilon$ è una **soglia di precisione** scelta dall'utente (detta anche **tolleranza**).

- La norma vettoriale si sceglie tipicamente fra le tre più importanti viste: $\|\cdot\|_1$, $\|\cdot\|_2$, $\|\cdot\|_\infty$.
- Si usa $K$ maiuscolo (come nelle dispense) per distinguere l'indice d'arresto dal generico $k$.

**Cosa impone la condizione (r).** Siccome $\|r^{(K)}\|=\|b-Ax^{(K)}\|=\|-(Ax^{(K)}-b)\|=|-1|\,\|Ax^{(K)}-b\|=\|Ax^{(K)}-b\|$ (omogeneità della norma), la condizione (r) impone che l'**errore relativo**

$$\frac{\|Ax^{(K)}-b\|}{\|b\|}$$

commesso approssimando $b$ con $Ax^{(K)}$ sia $\leq\varepsilon$. Se ciò accade mi aspetto che

$$Ax^{(K)}\approx b\qquad\text{e}\qquad x^{(K)}\approx x$$

Questa è la speranza; quanto sia fondata lo dice la stima più sotto.

> [!warning] Errore relativo piccolo non vuol dire "$Ax^{(K)}=b\cdot\varepsilon$"
> Uno studente chiede se dalla (r) si possa dire che $Ax^{(K)}$ è "circa $b$ per $\varepsilon$". No: l'errore relativo, come quello assoluto, è solo un **modo per misurare l'errore**. Se è piccolo vuol dire che $Ax^{(K)}$ è vicino a $b$, punto e basta.
#### Perché l'errore relativo
Il docente dedica un "ritaglio" a questo punto, che ritiene importante da capire bene.

$$\frac{\|Ax^{(K)}-b\|}{\|b\|}\ \text{rappresenta l'errore relativo con cui } Ax^{(K)}\text{ approssima } b$$

esattamente come

$$\frac{|\tilde a-a|}{|a|}\ \text{rappresenta l'errore relativo con cui } \tilde a\text{ approssima } a$$

Forma: norma di (approssimazione $-$ cosa da approssimare) diviso norma della cosa da approssimare. L'unica differenza è che per i numeri c'è il modulo (una stanghetta) al posto della norma (due stanghette): la norma è una generalizzazione del modulo. L'**errore assoluto** è invece $|\tilde a-a|$, senza la divisione.

Si usa l'errore relativo anziché l'errore assoluto perché **l'errore assoluto può trarre in inganno**.

> [!example] Primo esempio: $a$ grande
> Se $a=10\,000$ e $\tilde a=9\,999$, diremmo che $\tilde a$ è una buona approssimazione di $a$, anche se l'errore assoluto $|\tilde a-a|=1$ è lontano da $0$, perché comunque l'errore relativo è
>
> $$\frac{|\tilde a-a|}{|a|}=10^{-4}\approx0$$
>
> L'errore relativo tiene conto della grandezza di $a$. $10^{-4}$ indica 4 cifre significative di precisione (le quattro cifre $9$ di $9\,999$).

> [!example] Secondo esempio: $a$ piccolo
> Vediamo se c'è "la rivincita dell'errore assoluto" per $a$ piccolo (non c'è). Sia
>
> $$a=0{,}010000,\qquad\tilde a=0{,}050000,\qquad|\tilde a-a|=0{,}04\approx0$$
>
> L'errore assoluto è piccolo ($4\cdot10^{-2}$), quindi guardando solo quello si direbbe che $\tilde a$ approssima bene $a$. Invece $\tilde a$ **non** è una buona approssimazione di $a$: l'errore commesso è 4 volte più grande del numero da approssimare. Infatti
>
> $$\frac{|\tilde a-a|}{|a|}=4\qquad\text{ben lontano da }0$$
>
> L'errore assoluto è piccolo solo perché è già piccola $a$; relativamente, l'errore è gigantesco.
>
> Una buona approssimazione di $a$ è invece, esattamente come nel primo esempio,
>
> $$a=0{,}010000,\qquad\tilde a=0{,}009999\qquad(\text{buona approssimazione di }a!)$$
>
> infatti $\dfrac{|\tilde a-a|}{|a|}=10^{-4}$, come fra $10\,000$ e $9\,999$: di nuovo 4 cifre significative. Aggiungendo zeri per confrontare, $0{,}050000$ contro $0{,}010000$ è come $50\,000$ contro $10\,000$.

Uno studente riassume: l'errore relativo non dipende dagli ordini di grandezza. Il docente aggiunge un esempio astronomico: se si approssima una distanza enorme e si sbaglia di una quantità che in assoluto sembra grande, l'errore è comunque piccolo **relativamente** alla distanza approssimata ("è tutto relativo"). Del resto anche l'intuito dice subito che $9\,999$ approssima bene $10\,000$, pur con errore assoluto $1$. (Segue una digressione sul raggio terrestre, circa $6\,300$–$6\,400$ km.)

Quindi, per tornare alla domanda dello studente: si dice che $Ax^{(K)}\approx b$ quando l'**errore relativo** è piccolo. È l'errore relativo quello giusto per misurare la vicinanza; quello assoluto, per quanto più semplice, inganna.
#### Errore relativo sulla soluzione e numero di condizionamento
L'errore relativo nella (r) è un errore su $b$, ma "chi se ne frega di $b$": interessa l'errore relativo con cui $x^{(K)}$ approssima la **soluzione** $x$. Quanto vale se ci si arresta con la condizione (r)?

Se ci si arresta con la condizione (r), allora, ricordando che $x=A^{-1}b$ è la soluzione di (S),

$$\frac{\|x-x^{(K)}\|}{\|x\|}=\frac{\|A^{-1}b-x^{(K)}\|}{\|x\|}=\frac{\|A^{-1}(b-Ax^{(K)})\|}{\|x\|}=\frac{\|A^{-1}r^{(K)}\|}{\|x\|}$$

(si raccoglie $A^{-1}$: $A^{-1}Ax^{(K)}=x^{(K)}$; e $b-Ax^{(K)}$ è proprio il residuo $r^{(K)}$). Poi

$$\leq\frac{\|A^{-1}\|\cdot\|r^{(K)}\|}{\|x\|}=\frac{\|A\|\cdot\|A^{-1}\|\cdot\|r^{(K)}\|}{\|A\|\cdot\|x\|}\leq\frac{\|A\|\cdot\|A^{-1}\|\cdot\|r^{(K)}\|}{\|Ax\|}=\frac{\|A\|\cdot\|A^{-1}\|\cdot\|r^{(K)}\|}{\|b\|}\leq\mu(A)\cdot\varepsilon$$

Spiegazione dei passaggi.
1. **Prima disuguaglianza.** $\|A^{-1}\|$ è la **norma matriciale indotta** dalla norma vettoriale $\|\cdot\|$ scelta (denotata con lo stesso simbolo, per convenzione: se si è scelta $\|\cdot\|_\infty$, qui è $\|A^{-1}\|_\infty$). Fino a qui c'erano solo vettori; ora compare la norma di una matrice. La disuguaglianza $\|A^{-1}r^{(K)}\|\leq\|A^{-1}\|\cdot\|r^{(K)}\|$ è la **proprietà 2** del teorema sulle norme indotte ([03 - Analisi delle matrici > Proprietà delle norme indotte](03%20-%20Analisi%20delle%20matrici.md#Propriet%C3%A0%20delle%20norme%20indotte)), applicata al vettore $r^{(K)}$ (vale per ogni vettore).
2. **Uguaglianza.** Si moltiplicano numeratore e denominatore per lo stesso numero $\|A\|$.
3. **Seconda disuguaglianza.** Si vuole una stima dall'alto ($\leq$), e la novità è che $\|A\|\cdot\|x\|$ sta a **denominatore**: per aumentare la frazione il denominatore va reso **più piccolo**. Per la proprietà 2, $\|Ax\|\leq\|A\|\cdot\|x\|$; siccome è a denominatore il verso si inverte, e sostituendo $\|A\|\cdot\|x\|$ con il più piccolo $\|Ax\|$ la frazione cresce.
4. **Uguaglianza.** $Ax=b$, perché $x$ è la soluzione.
5. **Ultima disuguaglianza.** Ci si è arrestati con la condizione (r), quindi $\frac{\|r^{(K)}\|}{\|b\|}\leq\varepsilon$; si pone $\mu(A)=\|A\|\cdot\|A^{-1}\|$.

> [!warning] Non si "tira fuori" una matrice come una costante
> Alla domanda su come si giustifichi $\|A^{-1}r^{(K)}\|\leq\|A^{-1}\|\cdot\|r^{(K)}\|$, uno studente propone la disuguaglianza triangolare, un altro la submoltiplicatività, un altro di "portare fuori la costante": nessuna delle tre. Non è la triangolare, e la submoltiplicatività riguarda il prodotto di **due matrici**; qui c'è una matrice per un vettore, e una matrice non è una costante che si porta fuori con l'omogeneità. È la proprietà 2 delle norme indotte (e $\|A^{-1}\|$ è la più piccola costante che la soddisfa per tutti i vettori, proprietà 3).

> [!quote] Definizione (numero di condizionamento)
> Il numero
>
> $$\mu(A)=\|A\|\cdot\|A^{-1}\|$$
>
> si chiama **numero di condizionamento** di $A$ rispetto alla norma $\|\cdot\|$ (la norma scelta, con le corrispondenti norme matriciali indotte).

**Conclusione.** Se ci si arresta con il criterio del residuo, l'errore relativo commesso sulla soluzione è limitato dal numero di condizionamento di $A$ per la tolleranza:

$$\boxed{\frac{\|x-x^{(K)}\|}{\|x\|}\leq\mu(A)\cdot\varepsilon}$$

Si vorrebbe quindi $\mu(A)$ **piccolo**: allora anche l'errore sulla soluzione è piccolo. Se invece $\mu(A)$ è, ad esempio, $10$ milioni, anche scegliendo $\varepsilon$ piccolo il fattore $\mu(A)$ "rovina" la stima. Per questo si chiama numero di **condizionamento**: condiziona l'errore. Una matrice è "cattiva" se ha un numero di condizionamento grande, "brava" se lo ha piccolo.

> [!info] $\mu(A)\geq1$ (nostra aggiunta)
> Per ogni norma indotta, $1=\|I\|=\|AA^{-1}\|\leq\|A\|\cdot\|A^{-1}\|=\mu(A)$ (proprietà 1 e submoltiplicatività): la stima non può mai essere migliore di $\varepsilon$, e il caso ideale è $\mu(A)$ vicino a $1$.

> [!question] Domanda tipica d'esame
> Dato un metodo iterativo stazionario che dipende da un parametro $\omega$ (ad esempio $x^{(k+1)}=(I-\omega A)x^{(k)}+\omega b$), stabilire per quali $\omega$ è consistente e per quali è convergente, e trovare $\omega_{\text{opt}}$. Traccia: consistenza sostituendo $x$ e riducendosi a $\omega Ax=\omega b$; per la convergenza usare la **CNS** $\rho(P)<1$ (non le CN o la CS, che non bastano con un parametro); calcolare gli autovalori di $P$ in funzione di $\omega$ (qui $1-\omega$ e $1-3\omega$), imporre che tutti abbiano modulo $<1$; $\omega_{\text{opt}}$ minimizza $\rho(P)$, graficamente all'intersezione fra il ramo discendente di un modulo e il ramo ascendente dell'altro.

> [!question] Domanda tipica d'esame
> Descrivere il criterio di arresto del residuo e dimostrare la stima dell'errore relativo sulla soluzione. Traccia: ci si ferma al primo $x^{(K)}$ con $\|r^{(K)}\|/\|b\|\leq\varepsilon$, $r^{(K)}=b-Ax^{(K)}$ (errore relativo con cui $Ax^{(K)}$ approssima $b$; perché relativo e non assoluto); poi $\frac{\|x-x^{(K)}\|}{\|x\|}=\frac{\|A^{-1}r^{(K)}\|}{\|x\|}\leq\frac{\|A\|\|A^{-1}\|\|r^{(K)}\|}{\|A\|\|x\|}\leq\frac{\|A\|\|A^{-1}\|\|r^{(K)}\|}{\|Ax\|}\leq\mu(A)\varepsilon$, usando due volte la proprietà 2 delle norme indotte e $Ax=b$.

> [!question] Domanda tipica d'esame
> Quando un metodo iterativo stazionario converge più velocemente di un altro? Traccia: $\|e^{(k)}\|\approx Ck^m\rho(P)^k$ (enunciato informale, $m=0$ se $P$ è diagonalizzabile), termine dominante $\rho(P)^k$; $\alpha$ converge più velocemente di $\beta$ se $\rho(P_\alpha)<\rho(P_\beta)$.

La lezione finisce alle 16:30, prima del solito anche se è martedì: cominciare l'argomento nuovo senza finirlo non conviene, quindi lo si fa giovedì. Il corso finirà comunque tranquillamente prima di Natale, per l'esattezza **giovedì 17 dicembre**; non servirà fare lezione la settimana dopo (il 22), anche perché il 21 c'è l'appello straordinario.
## Costruzione di metodi iterativi per decomposizione: Jacobi e Gauss-Seidel
Lezione 16 (26/11/2026): la procedura canonica per costruire metodi iterativi decomponendo la matrice del sistema come $A=M-(M-A)$ con $M$ invertibile (precondizionatore), l'"osservazione smart" sugli autovalori della matrice d'iterazione, il residuo precondizionato e la scelta di $M$, e da qui i metodi di Jacobi ($M=D$) e di Gauss-Seidel ($M=E$) con il costo di un'iterazione e il loro confronto.

Si continua con i metodi iterativi, l'ultimo argomento del corso. Il docente la considera la parte più interessante: la **procedura canonica** per costruire metodi iterativi, basata sul decomporre la matrice del sistema in due pezzi. Da questa costruzione derivano i metodi più classici, quelli di **Jacobi** e di **Gauss-Seidel**.
### Costruzione di metodi iterativi mediante decomposizione della matrice
Il contesto è sempre lo stesso: è dato il sistema

$$Ax=b\tag{S}$$

con $A\in\mathbb{C}^{n\times n}$ invertibile ([04 - Metodi iterativi per sistemi lineari > Il problema](#Il%20problema)), e si vuole studiare una procedura canonica che costruisce un metodo iterativo per risolvere (S).

Si considera una **decomposizione** di $A$ del tipo

$$A=M-(M-A)$$

dove $M\in\mathbb{C}^{n\times n}$ è **invertibile** e si chiama **precondizionatore**. Si sceglie una matrice $M$ e si scrive $A$ come $M$ meno "quel che rimane", cioè $M-A$. La costruzione funziona sempre, qualunque sia la scelta di $M$, purché $M$ sia invertibile.

Si osserva che (colori come alla lavagna: il sistema in rosso, l'equazione "blu" e l'equazione "verde")

$$\underbrace{Ax=b}_{\text{rossa}}\iff\big(M-(M-A)\big)x=b\iff Mx=(M-A)x+b$$

$$\iff\underbrace{x=M^{-1}(M-A)x+M^{-1}b}_{\text{blu}}\iff\underbrace{x=x+M^{-1}\underbrace{(b-Ax)}_{r(x)}}_{\text{verde}}$$

I passaggi:
- al posto di $A$ si sostituisce la sua decomposizione;
- si sviluppa: $Mx$ resta a primo membro, $(M-A)x$ si porta a secondo membro;
- siccome $M$ è invertibile, si moltiplicano **a sinistra** entrambi i membri per $M^{-1}$: a sinistra $M^{-1}Mx=Ix=x$;
- per l'equazione verde si sviluppa $M^{-1}(M-A)x=M^{-1}Mx-M^{-1}Ax=x-M^{-1}Ax$ e si mette insieme $-M^{-1}Ax$ con $M^{-1}b$, ottenendo $M^{-1}(b-Ax)$. Sviluppando il secondo membro della verde si torna esattamente alla blu.

Nell'equazione verde compare il **residuo**: per ogni $y\in\mathbb{C}^n$,

$$r(y)=b-Ay=\text{residuo del sistema (S) corrispondente a }y$$

Ovviamente, se $x$ è la soluzione di (S), $r(x)=0$; lo si scrive $r(x)$ perché il residuo è definito in generale per tutti i vettori $y$. È lo stesso residuo che compariva nel [criterio d'arresto del residuo](#Criterio%20di%20arresto%20del%20residuo) visto la volta scorsa.

Fin qui non si è fatto niente ("queste sono cavolate"): si è solo riscritto il sistema (S). Ma la soluzione $x$ di (S) soddisfa sia l'equazione blu sia quella verde, perché sono riscritture equivalenti del sistema rosso (e per la verde è anche ovvio: $r(x)=0$ e resta $x=x$).
#### Il metodo (M')
In virtù di questa osservazione si **definisce il metodo**: si prende l'equazione blu (o la verde, che è la stessa) e si mette $x^{(k+1)}$ a sinistra e $x^{(k)}$ a destra:

$$\begin{cases}x^{(0)}\in\mathbb{C}^n\ \text{dato}\\x^{(k+1)}=\underbrace{M^{-1}(M-A)x^{(k)}+M^{-1}b}_{\text{blu}}=\underbrace{x^{(k)}+M^{-1}r^{(k)}}_{\text{verde}},\qquad k=0,1,2,\dots\end{cases}\tag{M'}$$

dove

$$r^{(k)}=r(x^{(k)})=b-Ax^{(k)}$$

è il **residuo $k$-esimo**, cioè il residuo calcolato nell'iterata $x^{(k)}$.

Il metodo (M') è della forma (M) ([04 - Metodi iterativi per sistemi lineari > Metodi iterativi stazionari](#Metodi%20iterativi%20stazionari)) con

$$\text{matrice d'iterazione}\quad P=M^{-1}(M-A)=I-M^{-1}A\qquad\text{e}\qquad q=M^{-1}b$$

La seconda espressione di $P$ si ottiene facendo i conti: $M^{-1}(M-A)=M^{-1}M-M^{-1}A=I-M^{-1}A$. È utile tenerla da parte.

> [!warning] La forma (M) si legge dalla versione blu
> Uno studente propone come matrice d'iterazione l'identità, leggendo l'equazione verde $x^{(k+1)}=x^{(k)}+M^{-1}r^{(k)}$. **Non vale**: in $r^{(k)}=b-Ax^{(k)}$ c'è dentro $x^{(k)}$, mentre nella forma (M) il vettore $q$ deve essere **fisso**, cioè non dipendere da $k$. Che (M') sia della forma (M) si vede dall'equazione **blu**, dove $q=M^{-1}b$ non dipende da $k$.

Inoltre il metodo (M') è **per costruzione certamente consistente** con il sistema (S) ([04 - Metodi iterativi per sistemi lineari > Consistenza](#Consistenza)): sostituendo nel metodo la soluzione $x$ di (S) al posto di $x^{(k)}$ e $x^{(k+1)}$ si ottiene l'equazione blu (o la verde), che è un'identità soddisfatta.

Quindi, per la CNS di convergenza ([04 - Metodi iterativi per sistemi lineari > Teorema (CNS di convergenza)](#Teorema%20%28CNS%20di%20convergenza%29)),

$$\text{il metodo (M') è convergente}\iff\rho(I-M^{-1}A)<1$$

Il docente usa l'espressione $I-M^{-1}A$ perché risparmia una parentesi ("due parentesi vicine non sono mai una cosa piacevole da vedere"), ma va bene anche $\rho(M^{-1}(M-A))<1$.
#### Osservazione smart
Il nome "osservazione smart" è stato dato da Gigi, uno studente di qualche anno fa, e da lì si è tramandato; si può citare così anche nel compito d'esame.

Per sapere se (M') converge interessa il raggio spettrale di $I-M^{-1}A$, cioè il massimo dei moduli dei suoi autovalori, che sono le radici del polinomio caratteristico. Il polinomio caratteristico di $I-M^{-1}A$ (qui $\lambda$ è una variabile, non un autovalore) è

$$C_{I-M^{-1}A}(\lambda)=\det\big(\lambda I-I+M^{-1}A\big)=\det\big(M^{-1}(\lambda M-M+A)\big)\overset{\text{Binet}}{=}\underbrace{\det(M^{-1})}_{\neq0}\,\det(\lambda M+A-M)$$

- Nel secondo passaggio si raccoglie $M^{-1}$ a sinistra: rientrando con $M^{-1}$ si ha $\lambda M^{-1}M-M^{-1}M+M^{-1}A=\lambda I-I+M^{-1}A$, quindi torna tutto.
- Nel terzo si usa il teorema di Binet ([03 - Analisi delle matrici > Teorema di Binet e determinante della trasposta](03%20-%20Analisi%20delle%20matrici.md#Teorema%20di%20Binet%20e%20determinante%20della%20trasposta)).
- $\det(M^{-1})$ non dipende da $\lambda$: è una costante, e certamente **non nulla**, perché $M^{-1}$ è invertibile (la sua inversa è $M$).

Dunque

$$C_{I-M^{-1}A}(\lambda)=0\iff\boxed{\det(\lambda M+A-M)=0}\qquad\text{(equazione smart)}$$

> [!quote] Osservazione smart
> Gli autovalori e il raggio spettrale della matrice d'iterazione $I-M^{-1}A$ del metodo (M') si possono calcolare risolvendo l'equazione smart
>
> $$\det(\lambda M+A-M)=0$$
>
> senza quindi calcolare né $M^{-1}$ né $I-M^{-1}A$.

Le due equazioni sono equivalenti (hanno le stesse soluzioni, gli autovalori della matrice d'iterazione), ma quella smart ha due pregi: non serve calcolare $M^{-1}$ (l'inversa "è sempre una brutta roba da calcolare") e non serve nemmeno calcolare la matrice d'iterazione, cioè fare il prodotto $M^{-1}A$. Bastano $A$, la matrice del sistema, e $M$, che si è scelta: non si fa nessuna operazione.
#### Il residuo precondizionato
> [!quote] Osservazione
> L'iterazione $k$-esima del metodo (M') viene normalmente calcolata con la formula (verde)
>
> $$x^{(k+1)}=x^{(k)}+M^{-1}r^{(k)}$$
>
> e richiede il calcolo del **residuo precondizionato**
>
> $$z^{(k)}=M^{-1}r^{(k)}$$
>
> Il calcolo di $z^{(k)}$ si fa risolvendo il sistema
>
> $$Mz^{(k)}=r^{(k)}$$
>
> e **non** calcolando $M^{-1}$ (cosa computazionalmente sconveniente).

Le versioni blu e verde danno lo stesso risultato, ma quando si implementano questi metodi su un computer si usa la verde, che è conveniente: l'unica cosa da calcolare è $z^{(k)}$, perché $x^{(k)}$ (l'iterata precedente) è già noto. La soluzione del sistema $Mz^{(k)}=r^{(k)}$ è proprio $M^{-1}r^{(k)}$, ma si è usata una routine per risolvere un sistema lineare, non per calcolare l'inversa.

> [!warning] Evitare di calcolare l'inversa
> Calcolare un'inversa è costoso dal punto di vista computazionale e dà anche problemi di stabilità (non indagati nel corso): se si può evitare di calcolare un'inversa, conviene sempre farlo.

Il sistema $Mz^{(k)}=r^{(k)}$ va risolto **a ogni iterazione**. Quindi deve ovviamente essere **più facile da risolvere** rispetto al sistema originario $Ax=b$, altrimenti non ci sarebbe nessun vantaggio a risolvere il sistema originario con il metodo (M'): se già la prima iterazione è più complicata del sistema di partenza, tanto vale risolvere direttamente quello. Si dice che il precondizionatore deve essere **facilmente risolvibile**.
#### Scelta del precondizionatore
> [!quote] Osservazione (intuitiva)
> Intuitivamente, quanto più il precondizionatore $M$ è vicino/assomiglia alla matrice $A$, tanto più il metodo (M') convergerà velocemente.

Ad esempio, dati due precondizionatori $M_1,M_2$ con $M_2$ che assomiglia ad $A$ più di $M_1$, ci si aspetta che il metodo con $M_2$ converga più velocemente, cioè che $\rho(I-M_2^{-1}A)<\rho(I-M_1^{-1}A)$.

Infatti, se $M\approx A$, allora

$$M-A\approx O,\qquad M^{-1}A\approx I\quad(\text{perché }M^{-1}\approx A^{-1})$$

e quindi la matrice d'iterazione, comunque la si guardi, è circa la matrice nulla:

$$I-\underbrace{M^{-1}A}_{\approx I}=M^{-1}\underbrace{(M-A)}_{\approx O}\approx O$$

per cui mi posso aspettare che $\rho(I-M^{-1}A)\approx0$, come il raggio spettrale della matrice nulla (che ha tutti gli autovalori nulli).

**Caso limite $M=A$.** Si ha $I-M^{-1}A=O$ e il metodo (M') converge **in un'iterazione** alla soluzione esatta $x$ di (S), qualunque sia $x^{(0)}$: "sono una scheggia". Ma al prezzo che, per l'osservazione precedente, quest'unica iterazione costa come risolvere il sistema (S): già per calcolare $z^{(0)}$ dal residuo iniziale $r^{(0)}$ bisogna risolvere un sistema lineare con la matrice $A$.

**Esercizio (proposto a lezione).** Dimostrare che se $M=A$ il metodo (M') converge in un'iterazione alla soluzione esatta.

> [!info] Soluzione (nostra aggiunta)
> Con $M=A$: $x^{(1)}=x^{(0)}+A^{-1}r^{(0)}=x^{(0)}+A^{-1}(b-Ax^{(0)})=x^{(0)}+A^{-1}b-x^{(0)}=A^{-1}b=x$.

Nella scelta del precondizionatore $M$ occorre quindi **mediare** fra "qualità dell'approssimazione $M\approx A$" e "facilità/rapidità della risoluzione di un sistema lineare di matrice $M$":
- una buona approssimazione $M\approx A$ generalmente assicura una buona **velocità di convergenza**;
- la facilità/rapidità della risoluzione di un sistema lineare di matrice $M$ assicura che **ogni iterazione** del metodo (M') è rapida (il calcolo di $z^{(k)}$ si fa in modo rapido).

Da una parte si vuole che $M$ assomigli ad $A$, dall'altra non deve assomigliarle troppo, perché se poi risolvere un sistema con $M$ diventa difficile come con $A$ il metodo non serve più a niente.
### Metodo di Jacobi
Supponiamo che $A$ abbia **elementi diagonali non nulli** (oltre a essere invertibile). Se anche un solo elemento diagonale è nullo, Jacobi non si può usare.

In tal caso la **parte diagonale** di $A$, cioè la matrice diagonale $D$ ottenuta ricopiando gli elementi diagonali di $A$, è invertibile: il determinante di una matrice diagonale è il prodotto degli elementi diagonali, che qui sono tutti $\neq0$. Quindi si può definire il **metodo di Jacobi** per risolvere (S), cioè il metodo (M') con $M=D$:

$$\begin{cases}x^{(0)}\in\mathbb{C}^n\ \text{dato}\\x^{(k+1)}=D^{-1}(D-A)x^{(k)}+D^{-1}b=x^{(k)}+\underbrace{D^{-1}r^{(k)}}_{z^{(k)}},\qquad k=0,1,2,\dots\end{cases}\tag{J}$$

> [!info] Perché la diagonale
> Una matrice diagonale è facilissima: sulla facilità "non si discute". Come approssimazione, dovendo approssimare $A$ con una matrice diagonale, la cosa più naturale è ricopiarne gli elementi diagonali: stando nel mondo delle matrici diagonali (matrici facili), non è detto che sia la migliore approssimazione, ma in generale è la migliore che viene in mente.

Il metodo di Jacobi è convergente se e solo se

$$\rho(J)<1,\qquad\text{dove}\quad J=D^{-1}(D-A)=I-D^{-1}A$$

è la matrice d'iterazione di Jacobi.

L'iterazione $k$-esima del metodo di Jacobi richiede il calcolo di $z^{(k)}=D^{-1}r^{(k)}$ attraverso la risoluzione del **sistema diagonale**

$$Dz^{(k)}=r^{(k)}\qquad\text{(facilissimo!)}$$

(l'inversa di una matrice diagonale non sarebbe niente di terribile, ma per principio non si calcola). Infatti:

$$\begin{cases}a_{11}z_1^{(k)}=r_1^{(k)}\\a_{22}z_2^{(k)}=r_2^{(k)}\\\quad\vdots\\a_{nn}z_n^{(k)}=r_n^{(k)}\end{cases}\iff\begin{cases}z_1^{(k)}=r_1^{(k)}/a_{11}\\z_2^{(k)}=r_2^{(k)}/a_{22}\\\quad\vdots\\z_n^{(k)}=r_n^{(k)}/a_{nn}\end{cases}\qquad\boxed{\text{costo: }n\,D}$$

cioè $n$ divisioni (con la notazione già usata per i costi: $D$ = divisioni, $M$ = moltiplicazioni, $A$ = addizioni/sottrazioni), un costo lineare in $n$.
### Metodo di Gauss-Seidel
Funziona nello stesso modo, ma si sceglie un diverso precondizionatore.

Supponiamo ancora che $A$ abbia **elementi diagonali non nulli**. In tal caso la **parte triangolare inferiore** di $A$, cioè la matrice **triangolare inferiore** $E$ ottenuta ricopiando la parte triangolare inferiore di $A$ (inclusa la diagonale), è invertibile: anche il determinante di una matrice triangolare inferiore è il prodotto degli elementi diagonali. Quindi possiamo definire il **metodo di Gauss-Seidel** per risolvere (S), cioè il metodo (M') con $M=E$:

$$\begin{cases}x^{(0)}\in\mathbb{C}^n\ \text{dato}\\x^{(k+1)}=E^{-1}(E-A)x^{(k)}+E^{-1}b=x^{(k)}+\underbrace{E^{-1}r^{(k)}}_{z^{(k)}},\qquad k=0,1,2,\dots\end{cases}\tag{GS}$$

Il metodo di Gauss-Seidel (abbreviato GS; Jacobi con J) è convergente se e solo se

$$\rho(G)<1,\qquad\text{dove}\quad G=E^{-1}(E-A)=I-E^{-1}A$$

è la matrice d'iterazione di Gauss-Seidel.

L'iterazione $k$-esima di GS richiede il calcolo di $z^{(k)}=E^{-1}r^{(k)}$ attraverso la risoluzione del **sistema triangolare inferiore**

$$Ez^{(k)}=r^{(k)}\qquad\text{(facile)}$$

"Facile" ma non "facilissimo" come con $D$. Il sistema è

$$\begin{cases}a_{11}z_1^{(k)}=r_1^{(k)}\\a_{21}z_1^{(k)}+a_{22}z_2^{(k)}=r_2^{(k)}\\a_{31}z_1^{(k)}+a_{32}z_2^{(k)}+a_{33}z_3^{(k)}=r_3^{(k)}\\\quad\vdots\\a_{n1}z_1^{(k)}+a_{n2}z_2^{(k)}+\dots+a_{nn}z_n^{(k)}=r_n^{(k)}\end{cases}$$

e si risolve per **sostituzione in avanti**: dalla prima equazione (disaccoppiata) si calcola subito $z_1^{(k)}$, lo si sostituisce nella seconda e si ricava $z_2^{(k)}$, e così via:

$$\begin{cases}z_1^{(k)}=r_1^{(k)}/a_{11}\\z_2^{(k)}=\left(r_2^{(k)}-a_{21}z_1^{(k)}\right)/a_{22}\\z_3^{(k)}=\left(r_3^{(k)}-a_{31}z_1^{(k)}-a_{32}z_2^{(k)}\right)/a_{33}\\\quad\vdots\\z_n^{(k)}=\dfrac{r_n^{(k)}-a_{n1}z_1^{(k)}-a_{n2}z_2^{(k)}-\dots-a_{n,n-1}z_{n-1}^{(k)}}{a_{nn}}\end{cases}$$

Con Gauss si era vista la sostituzione **all'indietro**, perché lì il sistema è triangolare superiore e l'equazione isolata è l'ultima; qui è il contrario.

> [!warning] Elementi diagonali non nulli
> Si divide per gli elementi diagonali: se uno di essi fosse $0$ "salta tutto". Ecco perché per usare sia Gauss-Seidel sia Jacobi è fondamentale che gli elementi diagonali di $A$ siano diversi da $0$.

**Formula compatta.** Guardando $z_3^{(k)}$ e $z_n^{(k)}$ (proposto come esercizio in classe), per ogni $i=1,\dots,n$:

$$z_i^{(k)}=\frac{r_i^{(k)}-a_{i1}z_1^{(k)}-a_{i2}z_2^{(k)}-\dots-a_{i,i-1}z_{i-1}^{(k)}}{a_{ii}}=\frac{r_i^{(k)}-\sum_{j=1}^{i-1}a_{ij}z_j^{(k)}}{a_{ii}}$$

La formula vale per ogni $i$: per $i=1$ la sommatoria va da $j=1$ a $0$, quindi è **vuota** e vale $0$ per convenzione, e si ritrova $z_1^{(k)}=r_1^{(k)}/a_{11}$; per $i=2$ c'è un solo termine e si ritrova $z_2^{(k)}=\left(r_2^{(k)}-a_{21}z_1^{(k)}\right)/a_{22}$.
#### Costo della sostituzione in avanti
Per ogni $i=1,\dots,n$, il calcolo di $z_i^{(k)}$ costa

$$(i-1)\,M+(i-1)\,A+1\,D$$

- $i-1$ moltiplicazioni per i termini $a_{ij}z_j^{(k)}$ della sommatoria;
- per sommare $i-1$ numeri servono $i-2$ addizioni, più una sottrazione da $r_i^{(k)}$: in tutto $i-1$ addizioni (somme e sottrazioni contano uguale);
- una divisione finale per $a_{ii}$.

Quindi il costo del calcolo di $z^{(k)}$ è

$$\sum_{i=1}^n\big[(i-1)\,M+(i-1)\,A+1\,D\big]=n\,D+\frac{n(n-1)}{2}\,M+\frac{n(n-1)}{2}\,A$$

perché

$$\sum_{i=1}^n(i-1)=\sum_{t=1}^{n-1}t=\frac{n(n-1)}{2}$$

(per $i=1$ il termine è $0$ e lo si toglie). Il costo è **quadratico** in $n$, mentre per Jacobi era lineare: per quanto la sostituzione in avanti sia facile, un'iterazione di Gauss-Seidel è un po' più costosa.
### Confronto tra Jacobi e Gauss-Seidel
Si vuole un precondizionatore facilmente risolvibile e che assomigli il più possibile ad $A$.

> [!quote] Osservazione
> Confrontando i precondizionatori $D$ ed $E$ di J e GS, si nota che:
> - **(A)** l'approssimazione $E\approx A$ è migliore dell'approssimazione $D\approx A$ (perché $E-A$ ha più zeri di $D-A$). Questo spiega perché nella pratica **spesso** GS converge più velocemente di J, cioè $\rho(G)<\rho(J)$, dove $G$ e $J$ sono le matrici d'iterazione di GS e J;
> - **(B)** la risoluzione di un sistema lineare di matrice $E$ è più costosa della risoluzione di un sistema lineare di matrice $D$ (costo $\sim n^2$ contro $n$) $\Rightarrow$ un'iterazione di GS è più costosa di un'iterazione di J.

In (A): $E$ ricopia la parte diagonale **e** quella sotto, cioè una parte maggiore di $A$. "Spesso" perché non è detto: è un comportamento tipico. Il docente riporta che capita spesso che il raggio spettrale di Gauss-Seidel sia il **quadrato** di quello di Jacobi, e questo si ripercuote nel fatto che a Jacobi serve circa il **doppio** delle iterazioni per raggiungere la stessa precisione (ad esempio 10 iterazioni di GS contro 20 di J).

> [!warning] Da verificare
> Alla lavagna è scritto $\rho(G)<\rho(J)$; a voce il docente dice "minore o uguale". La relazione $\rho(G)=\rho(J)^2$ è citata a voce come cosa che "succede spesso", senza enunciato né ipotesi precise.

**Chi vince "col cronometro"?** GS fa meno iterazioni ma ognuna costa di più; J ne fa di più ma ognuna è più svelta. Tipicamente vince **Gauss-Seidel**: il fatto che un'iterazione di Jacobi costi meno non basta a compensare il numero maggiore di iterazioni. Questo vale statisticamente: esistono matrici per cui Jacobi converge e Gauss-Seidel no, ma sono casi rari, "un po' ad arte".

> [!question] Domanda tipica d'esame
> Descrivere la costruzione di un metodo iterativo mediante decomposizione $A=M-(M-A)$ e dimostrarne la consistenza; enunciare e dimostrare l'osservazione smart. Traccia: $Ax=b\iff x=M^{-1}(M-A)x+M^{-1}b\iff x=x+M^{-1}r(x)$; metodo (M') con $P=I-M^{-1}A$, $q=M^{-1}b$ (la forma (M) si legge dalla versione blu), consistente per costruzione, convergente $\iff\rho(I-M^{-1}A)<1$; $C_{I-M^{-1}A}(\lambda)=\det(M^{-1})\det(\lambda M+A-M)$ con Binet e $\det(M^{-1})\neq0$, quindi gli autovalori risolvono $\det(\lambda M+A-M)=0$ senza calcolare $M^{-1}$.

> [!question] Domanda tipica d'esame
> Definire i metodi di Jacobi e di Gauss-Seidel, scriverne le matrici d'iterazione e calcolare il costo di un'iterazione; confrontarli. Traccia: ipotesi $a_{ii}\neq0$, $D$ ed $E$ invertibili (determinante = prodotto degli elementi diagonali); $J=I-D^{-1}A$, $G=I-E^{-1}A$; $x^{(k+1)}=x^{(k)}+z^{(k)}$ con $Mz^{(k)}=r^{(k)}$ (non si calcola l'inversa); sistema diagonale: $n\,D$; sostituzione in avanti $z_i^{(k)}=\big(r_i^{(k)}-\sum_{j<i}a_{ij}z_j^{(k)}\big)/a_{ii}$: $n\,D+\frac{n(n-1)}2(M+A)$; $E\approx A$ meglio di $D\approx A$ (GS spesso più veloce), ma un'iterazione di GS costa di più; in pratica di solito vince GS.

La lezione finisce alle 15:27, senza sforare: il docente ricorda il patto per cui il giovedì non si sfora, mentre il martedì sì.
## Teoremi di convergenza per Jacobi e Gauss-Seidel
Lezione 17 (01/12/2026): i due teoremi di convergenza dei metodi di Jacobi e Gauss-Seidel, il primo per matrici a diagonale dominante (irriducibili o in senso stretto, per righe o per colonne) e il secondo, solo per Gauss-Seidel, per matrici hermitiane definite positive, entrambi dimostrati per Gauss-Seidel.

Il docente avverte che è **una delle lezioni più difficili del corso**, ma anche **l'ultima di teoria**: è completamente teorica e i due teoremi, "piuttosto impegnativi", occupano tutte le due ore (il primo circa un'ora, il secondo il resto). L'importante è **capirli**, perché sono **materia d'orale** (ad esempio la dimostrazione del teorema di convergenza per Gauss-Seidel). Il primo teorema riguarda sia Jacobi sia Gauss-Seidel, il secondo soltanto Gauss-Seidel.

Notazione della [lezione precedente](#Costruzione%20di%20metodi%20iterativi%20per%20decomposizione%20Jacobi%20e%20Gauss-Seidel) (Jacobi = **J**, Gauss-Seidel = **GS**): $D$ è la parte diagonale di $A$, $E$ è la **parte triangolare inferiore** di $A$ (diagonale compresa), cioè il precondizionatore di Gauss-Seidel, e la matrice d'iterazione di GS è

$$G=I-E^{-1}A$$

(quella di Jacobi è $J=I-D^{-1}A$, nostra aggiunta per completezza). Si usano la CNS di convergenza ([04 - Metodi iterativi per sistemi lineari > Metodi iterativi stazionari: consistenza e convergenza](#Metodi%20iterativi%20stazionari%20consistenza%20e%20convergenza)) e le nozioni di [03 - Analisi delle matrici > Matrici a diagonale dominante e norme vettoriali](03%20-%20Analisi%20delle%20matrici.md#Matrici%20a%20diagonale%20dominante%20e%20norme%20vettoriali), [03 - Analisi delle matrici > Matrici irriducibili e teoremi di Gershgorin](03%20-%20Analisi%20delle%20matrici.md#Matrici%20irriducibili%20e%20teoremi%20di%20Gershgorin) e [03 - Analisi delle matrici > Matrici hermitiane, definite positive e polinomi di matrici](03%20-%20Analisi%20delle%20matrici.md#Matrici%20hermitiane%20definite%20positive%20e%20polinomi%20di%20matrici).
### Teorema di convergenza per matrici a diagonale dominante
> [!quote] Teorema
> Supponiamo che $A\in\mathbb{C}^{n\times n}$ soddisfi almeno una delle seguenti condizioni:
> - $A$ è a diagonale dominante e irriducibile;
> - $A$ è a diagonale dominante in senso stretto;
> - $A$ è a diagonale dominante per colonne e irriducibile;
> - $A$ è a diagonale dominante in senso stretto per colonne.
>
> Allora i metodi di J e GS per risolvere un sistema lineare di matrice $A$ sono convergenti.

"Diagonale dominante" senza specificare vuol dire, come sempre, **per righe**. Lo studente Filippo nota subito che sono **le stesse quattro condizioni** del teorema di invertibilità per le matrici a diagonale dominante ([03 - Analisi delle matrici > Teorema di invertibilità per le matrici a diagonale dominante](03%20-%20Analisi%20delle%20matrici.md#Teorema%20di%20invertibilit%C3%A0%20per%20le%20matrici%20a%20diagonale%20dominante)). Basta che ne valga **una**.
#### Osservazione: un enunciato "sospetto"
Il docente la presenta come una **tipica domanda d'orale**, davanti alla quale spesso gli studenti restano perplessi senza saper rispondere.

L'enunciato è "sospetto" (o "losco"): prima di chiedersi se J e GS siano **convergenti**, bisogna accertarsi che siano **applicabili**. Le condizioni per applicarli a un sistema di matrice $A$ sono due:
- $A$ **invertibile**: vale per tutti i metodi, altrimenti non c'è un'unica soluzione e "non si sa di cosa stiamo parlando" (non era stato esplicitato, ma è fondamentale);
- gli **elementi diagonali** di $A$ **diversi da $0$**: è la condizione specifica di J e GS, perché le matrici $D$ ed $E$ devono essere invertibili.

Il teorema non dice né l'una né l'altra cosa. Come si risolve?

> [!quote] Osservazione
> Se $A\in\mathbb{C}^{n\times n}$ soddisfa almeno una delle 4 condizioni del teorema, allora necessariamente
> - $A$ è invertibile, per un teorema visto;
> - gli elementi diagonali di $A$ sono $\neq0$, perché se ce ne fosse uno uguale a $0$, allora, essendo $A$ a diagonale dominante (per righe o per colonne), tutta la corrispondente riga o colonna sarebbe nulla, e dunque $A$ non sarebbe invertibile (assurdo perché $A$ è invertibile!).
>
> $\Longrightarrow$ se $A$ soddisfa almeno una delle condizioni del teorema, allora i metodi di J e GS sono **applicabili** per risolvere un sistema lineare di matrice $A$.

Il secondo punto si capisce così: se $a_{ii}=0$ e $A$ è a d.d. per righe, la disuguaglianza $0=|a_{ii}|\geq\sum_{j\neq i}|a_{ij}|$ costringe tutti gli $|a_{ij}|$ della riga $i$ a essere nulli; per colonne, analogamente con la colonna $i$. E una matrice con una riga o una colonna nulla ha determinante $0$, quindi non è invertibile.

> [!warning] L'invertibilità da sola non basta
> Una matrice può essere invertibile pur avendo elementi diagonali nulli, anche tutti: a lezione, una matrice $2\times2$ con diagonale nulla e determinante $-1$ (ad esempio $\begin{bmatrix}0&1\\1&0\end{bmatrix}$), alla quale J e GS non si possono applicare. È proprio la dominanza diagonale, insieme all'invertibilità, che garantisce gli elementi diagonali non nulli. Alla lavagna anche una matrice a d.d. con uno $0$ sulla diagonale (su quella riga vale l'uguale, sull'altra il maggiore stretto), che però ha tutta la riga nulla e quindi non è invertibile.

> [!warning] Da verificare
> Le due matrici $2\times2$ di esempio sono state scritte e cancellate in un angolo della lavagna e non si leggono bene: dal fotogramma sembra $\begin{bmatrix}2&1\\0&0\end{bmatrix}$ per la seconda; la prima è ricostruita dal parlato ("tutti gli elementi diagonali uguali a $0$, il determinante è $-1$").

Quindi J e GS sono applicabili "da noi"; il teorema dice in più che sono anche **convergenti**, ed è questo che si dimostra.
#### Dimostrazione (caso GS, $A$ a d.d. e irriducibile)
Si fa la dimostrazione **nel caso di GS**, supponendo che $A$ sia a diagonale dominante e irriducibile (la prima ipotesi).

> [!warning] Esercizio: dimostrare il teorema negli altri 7 casi
> I casi sono $2\text{ metodi}\times4\text{ ipotesi}=8$: per GS vanno fatte le altre tre ipotesi, per Jacobi tutte e quattro. Le dimostrazioni sono presumibilmente "lievi modifiche" di quella fatta in classe. Il docente insiste: all'orale chiede spesso un caso diverso da quello fatto a lezione, e chi non ha fatto l'esercizio non riesce a trasferire la dimostrazione e a "completare i tasselli mancanti".

Devo dimostrare che GS è convergente se applicato a un sistema lineare di matrice $A$, con $A$ a diagonale dominante e irriducibile. Per la CNS di convergenza, devo dimostrare che

$$\rho(G)<1,\qquad\text{dove }G=I-E^{-1}A\text{ è la matrice d'iterazione di GS}$$

ed $E$ è la parte triangolare inferiore di $A$.

> [!warning] $\rho(G)$, non $\rho(A)$
> È capitato all'esame che degli studenti dicessero di dover dimostrare $\rho(A)<1$: il raggio spettrale da stimare è quello della **matrice d'iterazione** $G$.

**Osservazione smart.** In base all'[osservazione smart](#Osservazione%20smart) (lezione precedente), gli autovalori di $G$ sono le **radici del polinomio**

$$\det(\lambda E+A-E)$$

(non è il polinomio caratteristico di $G$, è "l'altro polinomio"). La matrice $A-E$ è la parte **strettamente** triangolare superiore di $A$ ($E$ comprende anche la diagonale), mentre $\lambda E$ è la parte triangolare inferiore moltiplicata per $\lambda$. Per fissare le idee, con $n=4$:

$$\det(\lambda E+A-E)=\begin{vmatrix}\lambda a_{11}&a_{12}&a_{13}&a_{14}\\\lambda a_{21}&\lambda a_{22}&a_{23}&a_{24}\\\lambda a_{31}&\lambda a_{32}&\lambda a_{33}&a_{34}\\\lambda a_{41}&\lambda a_{42}&\lambda a_{43}&\lambda a_{44}\end{vmatrix}$$

La matrice somiglia molto ad $A$: l'unica differenza è che la parte triangolare inferiore (diagonale compresa) è moltiplicata per $\lambda$, mentre la parte strettamente superiore è rimasta invariata.

> [!info] Perché vale l'osservazione smart (nostra aggiunta)
> $G-\lambda I=I-E^{-1}A-\lambda I=E^{-1}\big(E-A-\lambda E\big)=-E^{-1}(\lambda E+A-E)$, quindi $\det(G-\lambda I)=(-1)^n\det(E^{-1})\det(\lambda E+A-E)$ e, siccome $\det(E^{-1})\neq0$, $\lambda$ è autovalore di $G$ se e solo se $\det(\lambda E+A-E)=0$.

**La logica.** $\rho(G)$ è il massimo dei moduli degli autovalori di $G$: per avere $\rho(G)<1$ bisogna che **tutti** gli autovalori abbiano modulo $<1$ (se ce n'è anche uno solo di modulo $\geq1$ "si è spacciati"). Si fa vedere che un numero complesso **qualsiasi** (non un autovalore) di modulo $\geq1$ non può essere radice del polinomio:

> **Asserto blu.** Dimostriamo che nessun numero $\lambda_0\in\mathbb{C}$ di modulo $|\lambda_0|\geq1$ può essere una radice di questo polinomio.

Da qui segue che le radici di questo polinomio, cioè gli autovalori di $G$, hanno tutti modulo $<1$, e dunque anche $\rho(G)<1$ (fine della dimostrazione). Tutto si riduce quindi all'asserto blu.

**Dimostrazione dell'asserto blu.** Se $\lambda_0\in\mathbb{C}$ ha modulo $|\lambda_0|\geq1$, allora (lo dimostriamo tra poco: è la **frase fucsia**)

$$\lambda_0E+A-E\ \text{è a diagonale dominante e irriducibile, esattamente come }A$$

quindi $\lambda_0E+A-E$ è invertibile per il teorema visto tempo fa (quello ricordato da Filippo), dunque

$$\det(\lambda_0E+A-E)\neq0\implies\lambda_0\ \text{non è una radice del polinomio}\ \det(\lambda E+A-E)$$

(Il pedice $0$ serve a dare l'idea di un numero fissato.)

**Dimostrazione della frase fucsia.** Sia $\lambda_0\in\mathbb{C}$ con $|\lambda_0|\geq1$.

- **$\lambda_0E+A-E$ è irriducibile** (la parte facile). Il grafo associato dipende solo da quali elementi sono nulli e quali no. $\lambda_0E+A-E$ è uguale ad $A$ con la parte triangolare inferiore moltiplicata per $\lambda_0$, e $\lambda_0\neq0$ (ha modulo $\geq1$): quindi $\lambda_0E+A-E$ ha gli zeri nelle stesse posizioni in cui ce li ha $A$

$$\implies\text{il grafo di }\lambda_0E+A-E\text{ è lo stesso di }A$$

$$\implies\text{il grafo di }\lambda_0E+A-E\text{ è fortemente connesso come quello di }A\ (\text{irriducibile per ipotesi})$$

$$\implies\lambda_0E+A-E\text{ è irriducibile}$$

L'unico caso in cui le cose potevano andare storte è $\lambda_0=0$, che "ammazzerebbe" tutta la parte triangolare inferiore; ma è escluso perché $|\lambda_0|\geq1$.

- **$\lambda_0E+A-E$ è a diagonale dominante** (la parte più difficile). Sull'elemento diagonale il fattore $\lambda_0$, di modulo $\geq1$, "espande" il modulo; il problema è che sulla stessa riga anche gli elementi **prima** della diagonale sono moltiplicati per $\lambda_0$, mentre quelli **dopo** no. Per questo la sommatoria va spezzata in due. Infatti, $\forall i=1,\dots,n$,

$$\big|(\lambda_0E+A-E)_{ii}\big|=|\lambda_0a_{ii}|=|\lambda_0|\cdot|a_{ii}|\ \overset{\color{blue}A\text{ è a diag. dom.}}{\geq}\ |\lambda_0|\sum_{\substack{j=1\\j\neq i}}^n|a_{ij}|=|\lambda_0|\cdot\Big[\sum_{j=1}^{i-1}|a_{ij}|+\sum_{j=i+1}^n|a_{ij}|\Big]$$

$$=|\lambda_0|\sum_{j=1}^{i-1}|a_{ij}|+|\lambda_0|\sum_{j=i+1}^n|a_{ij}|\ \geq\ \sum_{j=1}^{i-1}|\lambda_0a_{ij}|+\sum_{j=i+1}^n|a_{ij}|=\sum_{\substack{j=1\\j\neq i}}^n\big|(\lambda_0E+A-E)_{ij}\big|$$

dove:
  - il primo $\geq$ (cerchiato in **blu**) usa che $A$ è a d.d.; fin qui $\lambda_0$ potrebbe essere qualsiasi;
  - la sommatoria si spezza nei termini a **sinistra** della diagonale ($j=1,\dots,i-1$) e in quelli a **destra** ($j=i+1,\dots,n$);
  - nel primo pezzo $|\lambda_0|$ si porta dentro la sommatoria e dentro il modulo: $|\lambda_0|\sum_{j=1}^{i-1}|a_{ij}|=\sum_{j=1}^{i-1}|\lambda_0a_{ij}|$ (modulo del prodotto = prodotto dei moduli);
  - nel secondo pezzo $|\lambda_0|$ si toglie: $|\lambda_0|\sum_{j=i+1}^n|a_{ij}|\geq\sum_{j=i+1}^n|a_{ij}|$ **perché $|\lambda_0|\geq1$**. È qui, e solo qui, che entra in gioco questa ipotesi;
  - infine si rimettono insieme i due pezzi: $\lambda_0a_{ij}$ per $j<i$ e $a_{ij}$ per $j>i$ sono esattamente gli elementi fuori diagonale della riga $i$ di $\lambda_0E+A-E$ (nella matrice $4\times4$, sulla riga $3$ i termini "arancioni" $\lambda_0a_{31},\lambda_0a_{32}$ prima della diagonale e quello "giallo" $a_{34}$ dopo).

  Guardando l'inizio e la fine della catena: su **tutte** le righe il modulo dell'elemento diagonale di $\lambda_0E+A-E$ è $\geq$ della somma dei moduli degli altri elementi della riga. Inoltre esiste un indice $i\in\{1,\dots,n\}$ tale che il $\geq$ blu vale come $>$: è l'indice $k$ della definizione di d.d. per $A$, su cui $|a_{kk}|>\sum_{j\neq k}|a_{kj}|$. Su quella riga tutta la catena diventa un maggiore stretto

$$\implies\lambda_0E+A-E\ \text{è a diagonale dominante.}\qquad\blacksquare$$

> [!warning] Dove sta il maggiore stretto
> Domanda in classe: su quale riga vale il maggiore stretto? Uno studente risponde "su tutte, perché si è moltiplicato per $\lambda_0$": **sbagliato** ("bocciato", scherza il docente), perché se $|\lambda_0|=1$ il secondo $\geq$ può essere un'uguaglianza. La chiave è il **primo** $\geq$, quello blu, che viene dalla dominanza diagonale di $A$: è stretto sulla stessa riga $k$ su cui $A$ ha il maggiore stretto.

Il resto delle conclusioni (invertibilità di $\lambda_0E+A-E$, $\det\neq0$, $\rho(G)<1$) era già stato tratto, quindi la dimostrazione è finita. Il docente lo chiama "quello facile" dei due teoremi.

> [!info] Il tormentone del telefono
> Il docente racconta che il correttore del telefono in inglese gli suggeriva "fuxia" e scherza: presentarsi all'esame con un telefono in inglese vale "$-5$ punti garantiti" (a parte che i cellulari all'esame non si possono usare).
### Teorema di convergenza di Gauss-Seidel per matrici hermitiane definite positive
> [!quote] Teorema
> Supponiamo che $A\in\mathbb{C}^{n\times n}$ sia hermitiana definita positiva (**HDP**). Allora il metodo di GS per risolvere un sistema lineare di matrice $A$ è convergente.

Riguarda **solo Gauss-Seidel**, non Jacobi.
#### Osservazione: anche questo enunciato tace qualcosa
Come il precedente, il teorema non dice che $A$ è invertibile con elementi diagonali non nulli; ma anche qui sono cose implicite nelle ipotesi.

> [!quote] Osservazione
> Se $A\in\mathbb{C}^{n\times n}$ è HDP, allora $A$ è invertibile perché $\det(A)>0$ (oppure: perché gli autovalori di $A$ sono reali e $>0$) per un teorema visto. Inoltre $a_{ii}>0$ $\forall i=1,\dots,n$ per un esercizio assegnato.
>
> $\Longrightarrow$ il metodo di GS può essere applicato per risolvere un sistema lineare di matrice $A$.

Il teorema visto è il criterio per le matrici hermitiane ([03 - Analisi delle matrici > Criterio per le matrici hermitiane](03%20-%20Analisi%20delle%20matrici.md#Criterio%20per%20le%20matrici%20hermitiane)): la condizione 4 dà $\det(A)=\det(A_n)>0$, la condizione 3 dà autovalori positivi, quindi $0$ non è autovalore. Gli autovalori sono "reali e positivi": un numero complesso non può essere positivo o negativo, quindi "positivi" sottintende già "reali", ma il docente lo specifica.

L'esercizio assegnato è l'**Esercizio 3.5** (elementi diagonali di una matrice hermitiana definita positiva tutti positivi). Il docente aveva detto che sarebbe stato importante proprio per questo teorema, e nessuno lo aveva fatto: lo scrive "a perenne infamia degli studenti".
#### Dimostrazione
Devo dimostrare che $\rho(G)<1$, dove $G=I-E^{-1}A$ è la matrice d'iterazione di GS. La dimostrazione ha **due parti**: la prima "apparentemente non c'entra niente", e si capisce a cosa serve solo nella seconda.

**Parte 1.** Dimostriamo che $A-G^*AG$ è HDP.

*È hermitiana.* Il fatto che $A-G^*AG$ è hermitiana discende dal fatto che $A$ è hermitiana per ipotesi e dalla proprietà

$$(XY)^*=Y^*X^*\qquad\text{(valida per ogni coppia di matrici }X,Y\text{ moltiplicabili, anche rettangolari)}$$

Infatti, usando anche che la stella di una differenza è la differenza delle stelle e che $(G^*)^*=G$:

$$(A-G^*AG)^*=A^*-(G^*AG)^*=A-G^*A^*(G^*)^*=A-G^*AG$$

*È definita positiva* (la parte "più rognosa"). Osserviamo quanto segue:

$$A-G^*AG=A-(I-E^{-1}A)^*A(I-E^{-1}A)=A-(I-F^*)A(I-F)$$

$$=A-A+F^*A+AF-F^*AF$$

$$=F^*\big(AF^{-1}+(F^*)^{-1}A-A\big)F$$

$$=F^*(E+E^*-A)F=F^*DF$$

dove si è posto $F=E^{-1}A$ e $I^*=I$. Nello sviluppo del prodotto attenzione al meno davanti: $I\cdot A\cdot I=A$ dà $-A$, $-F^*AI$ dà $+F^*A$, $IA(-F)$ dà $+AF$, $(-F^*)A(-F)$ dà $-F^*AF$; le due $A$ si cancellano. Nel raccoglimento si vuole $F^*$ a sinistra e $F$ a destra: per verificarlo si "rientra" con $F^*$ e $F$, e $F^*(AF^{-1})F=F^*A$, $F^*(F^*)^{-1}AF=AF$, $F^*(-A)F=-F^*AF$. (Il docente all'inizio scrive direttamente $E+E^*-A$, poi cancella perché è un passaggio "troppo pericoloso" e mette quello intermedio.)

I passaggi si giustificano con alcuni "ritaglini a margine":

1. **$F$ è invertibile** perché sia $E^{-1}$ che $A$ sono invertibili (prodotto di invertibili è invertibile, per Binet), e

$$F^{-1}=A^{-1}E$$

(come per la stella, l'inversa del prodotto è il prodotto delle inverse in ordine opposto).

2. **$(F^*)^{-1}=(F^{-1})^*$.** Infatti

$$(F^{-1})^*\cdot F^*=(FF^{-1})^*=I^*=I,\qquad F^*(F^{-1})^*=(F^{-1}F)^*=I^*=I$$

$$\implies(F^*)^{-1}=(F^{-1})^*$$

Morale: fare l'inversa e fare la stella sono operazioni che **commutano**. Per questo i due oggetti, che sono uguali, si indicano con il simbolo unico

$$F^{-*}=(F^*)^{-1}=(F^{-1})^*$$

("decidi tu se fare prima il $-1$ o prima la stella, tanto è uguale").

3. **$AF^{-1}=E$ e $F^{-*}A=E^*$.** Il primo è immediato:

$$AF^{-1}=A\cdot A^{-1}E=IE=E$$

Per il secondo il docente fa prima la stella, usando $F^*=(E^{-1}A)^*=A^*E^{-*}$ e $A^*=A$:

$$F^{-*}A=(F^*)^{-1}A=(A^*E^{-*})^{-1}A=(AE^{-*})^{-1}A=\big((E^*)^{-1}\big)^{-1}A^{-1}A=E^*$$

(Dopo essersi accorto di aver "dimenticato il $-1$" e aver ricominciato: "sono impazzito un po' con le stelle e con i meno 1, però alla fine non era una cosa così terribile".)

> [!info] Il metodo di Filippo (metodo viola)
> Lo studente Filippo propone di fare prima il $-1$ e poi la stella, sfruttando quanto già visto:
>
> $$F^{-*}A=(F^{-1})^*A^*=(AF^{-1})^*=E^*$$
>
> usando $A=A^*$ ($A$ hermitiana), poi $(XY)^*=Y^*X^*$ per "unire le stelle", e infine $AF^{-1}=E$. Il docente lo approva: è più veloce e più astuto (tre uguaglianze invece di cinque). L'importante, con qualunque metodo, è arrivare a $E^*$.

4. **$E+E^*-A=D$ per $A$ hermitiana.** Si vede su una $3\times3$: se $A$ è hermitiana,

$$A=A^*=\begin{bmatrix}\overline{a_{11}}&\overline{a_{21}}&\overline{a_{31}}\\\overline{a_{12}}&\overline{a_{22}}&\overline{a_{32}}\\\overline{a_{13}}&\overline{a_{23}}&\overline{a_{33}}\end{bmatrix}$$

quindi $a_{ii}=\overline{a_{ii}}\in\mathbb{R}$ $\forall i=1,2,3$ e $a_{ij}=\overline{a_{ji}}$ $\forall i,j=1,2,3$, cioè

$$A=\begin{bmatrix}a_{11}&\overline{a_{21}}&\overline{a_{31}}\\a_{21}&a_{22}&\overline{a_{32}}\\a_{31}&a_{32}&a_{33}\end{bmatrix},\qquad E=\begin{bmatrix}a_{11}&0&0\\a_{21}&a_{22}&0\\a_{31}&a_{32}&a_{33}\end{bmatrix},\qquad E^*=\begin{bmatrix}a_{11}&\overline{a_{21}}&\overline{a_{31}}\\0&a_{22}&\overline{a_{32}}\\0&0&a_{33}\end{bmatrix}$$

(in $E^*$ gli elementi diagonali restano $a_{ii}$ perché sono reali). Quindi $E$ è la parte triangolare inferiore di $A$ ed **$E^*$ è la parte triangolare superiore** di $A$: "è la bella notizia delle matrici hermitiane", e **non vale per tutte le matrici**. Allora in $E+E^*$ c'è tutta $A$ con la diagonale ripetuta due volte; togliendo $A$ rimane solo la diagonale:

$$E+E^*-A=D=\begin{bmatrix}a_{11}&&\\&\ddots&\\&&a_{nn}\end{bmatrix}$$

la matrice diagonale con gli elementi diagonali di $A$ ("quella di Jacobi, per intenderci").

Dunque, $\forall y\in\mathbb{C}^n\setminus\{0\}$,

$$y^*(A-G^*AG)y=y^*F^*DFy=(Fy)^*D(Fy)=u^*Du$$

dove $u=Fy\neq0$ perché $F$ è invertibile e quindi $\ker F=\{0\}$: solo il vettore nullo viene mandato da $F$ nel vettore nullo, e $y\neq0$. (Uno studente propone "perché è definita positiva": no, il motivo è che $F$ è invertibile.)

Il calcolo di $u^*Du$ è facile perché $D$ è diagonale:

$$u^*Du=\begin{bmatrix}\overline{u_1}&\cdots&\overline{u_n}\end{bmatrix}\begin{bmatrix}a_{11}&&\\&\ddots&\\&&a_{nn}\end{bmatrix}\begin{bmatrix}u_1\\\vdots\\u_n\end{bmatrix}=\begin{bmatrix}\overline{u_1}&\cdots&\overline{u_n}\end{bmatrix}\begin{bmatrix}a_{11}u_1\\a_{22}u_2\\\vdots\\a_{nn}u_n\end{bmatrix}$$

$$=\sum_{i=1}^na_{ii}\,\overline{u_i}\,u_i=\sum_{i=1}^n\underbrace{a_{ii}}_{>0}\,|u_i|^2>0$$

perché $a_{ii}>0$ $\forall i=1,\dots,n$ (per l'esercizio 3.5) e i $|u_i|^2$ sono $\geq0$, con almeno uno $\neq0$ perché $u\neq0$. Una somma di termini $\geq0$ con almeno un termine positivo è positiva.

**Esercizio** (dalla lezione). Dimostrare che $\forall z\in\mathbb{C}$, $z\bar z=|z|^2$. (Basta scrivere $z=a+ib$, $\bar z=a-ib$ e fare il prodotto: viene $a^2+b^2$; il docente ricorda di averlo già fatto, [03 - Analisi delle matrici > Matrici hermitiane](03%20-%20Analisi%20delle%20matrici.md#Matrici%20hermitiane).)

**Conclusione.** Siccome $y^*(A-G^*AG)y>0$ $\forall y\in\mathbb{C}^n\setminus\{0\}$, $A-G^*AG$ (che è hermitiana) è definita positiva per il teorema visto (la condizione 2 del criterio per le hermitiane). Fine della parte 1.

**Parte 2** ("più breve, per fortuna"). Dimostriamo che se $\lambda$ è un qualsiasi autovalore di $G$ allora $|\lambda|<1$. Da qui segue che tutti gli autovalori di $G$ hanno modulo $<1$, dunque $\rho(G)<1$ (il massimo di numeri tutti $<1$ è $<1$).

Sia dunque $\lambda$ un autovalore di $G$. Indichiamo con $y\neq0$ un corrispondente autovettore:

$$Gy=\lambda y$$

(autovettore di $G$, non di $A$). Siccome $A-G^*AG$ è HDP (parte 1), allora

$$0<y^*(A-G^*AG)y=y^*Ay-y^*G^*AGy=y^*Ay-(Gy)^*A(Gy)$$

$$=y^*Ay-(\lambda y)^*A(\lambda y)=y^*Ay-\bar\lambda\,y^*A(\lambda y)$$

$$=y^*Ay-|\lambda|^2\,y^*Ay=\underbrace{y^*Ay}_{>0}\,\big(1-|\lambda|^2\big)$$

dove si è usato $(\lambda y)^*=\bar\lambda y^*$, poi lo scalare $\lambda$ si porta davanti e $\bar\lambda\lambda=|\lambda|^2$; infine si raccoglie il numero $y^*Ay$.

Il prodotto del numero "verde" $y^*Ay$ per il numero "blu" $1-|\lambda|^2$ è $>0$ (lo dice il $0<$ "giallo" da cui si è partiti), e $y^*Ay>0$ perché $A$ è HDP. Allora anche il numero blu deve essere positivo:

$$\implies1-|\lambda|^2>0\iff|\lambda|<1\qquad\blacksquare$$

**Esercizio** (dalla lezione). Dato $\alpha\in\mathbb{C}$ e $B\in\mathbb{C}^{n\times m}$, dimostrare che

$$(\alpha B)^*=\bar\alpha\,B^*$$

(con $m=1$ vale anche per i vettori: è quello che si è usato con $\alpha=\lambda$, $B=y$). Il docente dice di averlo già assegnato; è lo stesso suggerimento dell'esercizio su $\operatorname{Re}(A)$ e $\operatorname{Im}(A)$ hermitiane ([03 - Analisi delle matrici > Parte reale e parte immaginaria di una matrice](03%20-%20Analisi%20delle%20matrici.md#Parte%20reale%20e%20parte%20immaginaria%20di%20una%20matrice)).

> [!info] Commento del docente
> Alla domanda "simpatica questa dimostrazione?" gli studenti rispondono di no, "perché è troppo lunga". Il docente: gli informatici non apprezzano l'eleganza matematica, solo la cortezza.

> [!question] Domanda tipica d'esame
> Enunciare il teorema di convergenza di Jacobi e Gauss-Seidel per matrici a diagonale dominante e dimostrarlo per GS con $A$ a d.d. e irriducibile (o in uno degli altri 7 casi). Traccia: prima osservare che le ipotesi implicano $A$ invertibile e $a_{ii}\neq0$ (altrimenti una riga o colonna sarebbe nulla), quindi i metodi sono applicabili; serve $\rho(G)<1$; per l'osservazione smart gli autovalori di $G$ sono le radici di $\det(\lambda E+A-E)$; per $|\lambda_0|\geq1$ la matrice $\lambda_0E+A-E$ ha gli stessi zeri di $A$ (irriducibile) ed è a d.d. (spezzare la sommatoria prima/dopo la diagonale, usare $|\lambda_0|\geq1$ solo dopo la diagonale; il maggiore stretto viene dalla riga $k$ di $A$), quindi è invertibile e $\lambda_0$ non è radice.

> [!question] Domanda tipica d'esame
> Enunciare e dimostrare il teorema di convergenza di Gauss-Seidel per matrici hermitiane definite positive. Traccia: $A$ HDP $\Rightarrow$ invertibile e $a_{ii}>0$ (esercizio 3.5), quindi GS è applicabile; parte 1: $A-G^*AG$ è hermitiana e, con $F=E^{-1}A$, $A-G^*AG=F^*(AF^{-1}+F^{-*}A-A)F=F^*(E+E^*-A)F=F^*DF$ ($E^*$ è la parte triangolare superiore perché $A$ è hermitiana), da cui $y^*(A-G^*AG)y=u^*Du=\sum a_{ii}|u_i|^2>0$ con $u=Fy\neq0$; parte 2: se $Gy=\lambda y$, $0<y^*(A-G^*AG)y=y^*Ay\,(1-|\lambda|^2)$ e $y^*Ay>0$, quindi $|\lambda|<1$.

> [!warning] Il teorema delle hermitiane non è per tutte le matrici
> Due passaggi usano in modo essenziale che $A$ è hermitiana: $A^*=A$ (nella hermitianità di $A-G^*AG$ e nel calcolo di $F^{-*}A$) ed $E^*$ uguale alla parte triangolare superiore di $A$ (per avere $E+E^*-A=D$).

**Fine della teoria.** Da qui alla fine del corso solo esercizi: prima esercizi sugli ultimi argomenti, poi esercizi di riepilogo su tutti gli argomenti in preparazione all'esame. La lezione finisce cinque minuti prima del previsto (contrariamente ai timori del docente di sforare); prossima lezione giovedì.

> [!warning] Da verificare
> Nella trascrizione il primo blocco di esercizi è "su Giacomo": probabilmente esercizi sui metodi di Jacobi (e Gauss-Seidel).
