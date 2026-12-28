---
tags:
  - algoritmi-big-data
  - hashing
  - algoritmi-randomizzati
slide:
  - "HASH_FUNCTIONS_LUCIO_ANDY_11-25.pdf"
---
# Funzioni hash universali
## Hashing universale
Lezione 9 (03/11/2026), slide *The Dictionary Problem and the Hash Functions* di Luciano Gualà e Andrea Clementi, pagine 1-18 (riferimenti: Kleinberg e Tardos, *Algorithm Design*, par. 13.6, citato a lezione, e la lezione 8 del corso MIT 6.046J; una versione più breve è l'appendice *Hash functions* in testa alle slide del capitolo 3, pagine 1-9): le funzioni hash sono state usate più volte ([al posto delle permutazioni](03%20-%20Ricerca%20di%20oggetti%20simili.md#Il%20costo%20delle%20permutazioni%20casuali) nel min-hashing, nel [locality-sensitive hashing](03%20-%20Ricerca%20di%20oggetti%20simili.md#Locality-sensitive%20hashing)) senza dire cosa sia una **buona** funzione hash. Si riprendono il problema del dizionario, le **famiglie universali** di funzioni hash e due costruzioni algebriche, con la gestione di insiemi dinamici. Poi si tornerà alla similarità generalizzando il locality-sensitive hashing (LSH).
### Rappresentare l'universo
L'universo $U$ degli elementi possibili (merci, proteine, clienti...) è finito, di cardinalità $N$, e lo si può sempre mettere in corrispondenza biunivoca con vettori su un alfabeto: con l'alfabeto binario servono vettori di $\log_2N$ bit (si lavora in $\mathbb{Z}_2$). Più in generale si usa una base **prima** $m$ (si lavora in $\mathbb{Z}_m=\{0,1,\dots,m-1\}$, con somma e prodotto modulo $m$), perché con un modulo primo i numeri formano un **campo**: somma e prodotto hanno tutte le proprietà dell'algebra, in particolare ogni elemento non nullo ha un **unico inverso**.
### Il problema del dizionario
Si vuole mantenere un sottoinsieme $S\subseteq U$, qualunque, con le operazioni di **creazione** del dizionario vuoto (*make-dictionary*), **inserimento** (*insert*), **cancellazione** (*delete*) e **ricerca** (*look-up*) (slide, p. 3). Un array indicizzato direttamente da $U$ funziona, ma occupa memoria $N$, intrattabile. Si vuole invece:
- spazio quasi **lineare** in $|S|=n$;
- operazioni efficienti: idealmente tempo atteso **costante**.

Le soluzioni deterministiche come gli alberi di ricerca bilanciati (ad esempio gli AVL) danno $O(\log n)$ per operazione con spazio lineare. Le **tabelle hash** randomizzate danno spazio lineare e tempo atteso costante, e sono molto più semplici da implementare, soprattutto in contesti dinamici come gli stream di dati, con inserimenti e cancellazioni rapidissimi.

Una **funzione hash** $h:U\to\{0,1,\dots,m-1\}$ manda gli elementi in una tabella di $m$ slot; ogni slot ha una **lista di trabocco** (*separate chaining*) con gli elementi che ci finiscono. Per inserire, cancellare o cercare un elemento si calcola $h$ e si scorre la sua lista. Si ha una **collisione** quando $h(u)=h(v)$ con $u\neq v$; per il paradosso del compleanno, con inserimenti casuali la prima collisione arriva dopo $\Theta(\sqrt m)$ elementi (appendice del capitolo 3, p. 2).

Si sceglie $m$ circa uguale a $n$, la dimensione prevista di $S$ (non di $U$). Si vuole che:
- $h$ sia **facile da rappresentare**: se per sapere quale $h$ si sta usando serve una tabella grande come $S$, tanto vale memorizzare $S$;
- $h$ distribuisca bene gli elementi, così che la lunghezza attesa delle liste sia **costante**.
### Una funzione deterministica non basta
Se $N\geq m^2$ (e spesso l'universo è addirittura esponenzialmente più grande di $S$), per **qualunque** funzione deterministica $h:U\to\{0,\dots,m-1\}$ c'è uno slot in cui finiscono almeno $N/m\geq m$ elementi: come mettere $m^2$ palline in $m$ scatole, una scatola ne prende almeno $m$. Un **avversario** che conosce $h$ sceglie $S$ proprio tra quegli elementi, e con $|S|=m$ tutti finiscono nella stessa lista: la ricerca diventa lineare.

> [!info] Hashing deterministico nelle slide
> Le slide (p. 6) ricordano la scelta deterministica classica: si rappresentano gli elementi come interi in $[N]$, si prende un primo $p$ con $m\leq p\leq2m$ e si pone $h(u)=u\bmod p$. Il fatto appena visto vale ancora, ma gli elementi dell'universo risultano ben distribuiti, e per applicazioni **statiche** funziona abbastanza bene.

Si usa allora la **randomizzazione**: $h$ viene scelta a caso in una **famiglia** di funzioni. L'avversario conosce l'algoritmo e la famiglia, ma non la scelta casuale.
### La funzione perfettamente casuale
La funzione casuale "ideale" manda ogni elemento in uno slot scelto uniformemente e indipendentemente dagli altri: è l'esperimento delle [palline nelle scatole](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Bilanciamento%20del%20carico), e la lunghezza attesa di una lista è $\frac nm$, costante se $m\approx n$. Il problema è **rappresentarla**: non è comprimibile, e per ogni elemento bisogna memorizzare il suo slot, cioè $|S|\log m$ bit. Per sapere dove va un elemento bisogna rileggere una tabella grande come $S$: non si è risolto niente. Serve una nozione di casualità più **debole**, che però permetta una rappresentazione esponenzialmente più compatta.
### Famiglie universali
> [!quote] Famiglia universale (Carter e Wegman, anni '80)
> Una famiglia $\mathcal H$ di funzioni $h:U\to\{0,1,\dots,m-1\}$ è **universale** se per ogni coppia di elementi $u\neq v$
>
> $$\Pr_{h\in\mathcal H}\big[h(u)=h(v)\big]\leq\frac1m$$
>
> dove $h$ è scelta **uniformemente** in $\mathcal H$. Inoltre deve essere possibile scegliere $h$ a caso in modo efficiente e calcolare $h(u)$ in modo efficiente.

Non è più una singola funzione a essere universale, ma una **famiglia**. La probabilità di collisione è la migliore possibile: lo slot di $v$ è equiprobabile tra tutti gli $m$.

> [!example] Universale o no
> Con $U=\{a,b,c,d,e,f\}$ e $m=2$:
> - la famiglia $\{h_1,h_2\}$ con $h_1=(0,1,0,1,0,1)$ e $h_2=(0,0,0,1,1,1)$ (i valori su $a,\dots,f$) **non** è universale: $\Pr[h(a)=h(c)]=1>\frac12$;
> - aggiungendo $h_3=(0,0,1,0,1,1)$ e $h_4=(1,0,0,1,1,0)$ la famiglia $\{h_1,h_2,h_3,h_4\}$ è universale: ogni coppia collide con probabilità al più $\frac12$ (ad esempio $\Pr[h(a)=h(f)]=0$).

> [!quote] Proposizione (liste di trabocco)
> Sia $\mathcal H$ una famiglia universale, $h$ scelta uniformemente in $\mathcal H$, $S\subseteq U$ con $|S|=n$, $u\in U$ e $X$ il numero di elementi di $S$ che finiscono nello slot $h(u)$, cioè la lunghezza della lista di trabocco di $u$. Allora:
> - se $u\in S$ (l'enunciato delle slide, p. 10): $\mathbb{E}[X]\leq1+\frac nm$;
> - se $u\notin S$ (appendice del capitolo 3, p. 5): $\mathbb{E}[X]\leq\frac nm$, quindi al più 1 se $m\geq n$.
>
> Con $m=\Theta(n)$ il tempo atteso per operazione è $O(1)$.

**Dimostrazione.** Per $s\in S$ sia $X_s=1$ se $h(s)=h(u)$ e 0 altrimenti, e $X=\sum_{s\in S}X_s$. Per la linearità del valore atteso, e poiché ogni $X_s$ è una variabile binaria, $\mathbb{E}[X]=\sum_{s\in S}\mathbb{E}[X_s]=\sum_{s\in S}\Pr[h(s)=h(u)]$. Se $u\notin S$ ogni termine riguarda un elemento diverso da $u$ ed è al più $\frac1m$ per l'universalità:

$$\mathbb{E}[X]\leq\sum_{s\in S}\frac1m=\frac nm$$

Se $u\in S$ il termine $s=u$ vale 1 e gli altri $n-1$ sono al più $\frac1m$:

$$\mathbb{E}[X]=1+\sum_{s\in S\setminus\{u\}}\Pr[h(s)=h(u)]\leq1+\frac{n-1}m\leq1+\frac nm\qquad\blacksquare$$

Con $m\approx|S|$ la lunghezza attesa è **costante**: la famiglia universale dà lo stesso carico atteso di una funzione perfettamente casuale.
### Prima costruzione: prodotto scalare modulo $m$
Si sceglie un **primo** $m$ con $n\leq m\leq2n$ (esiste sempre per un risultato di teoria dei numeri, il *postulato di Bertrand*, dimostrato da Chebyshev nel 1850 come citano le slide, e lo si trova facilmente con un algoritmo randomizzato). Ogni $x\in U$ si rappresenta come un vettore di $r$ cifre in base $m$, $x=(x_1,\dots,x_r)$ con $0\leq x_i<m$: elementi distinti hanno codifiche distinte, cioè $U$ si immerge in $\mathbb{Z}_m^r$ (con $m^r\geq N$). Per ogni vettore $a=(a_1,\dots,a_r)$ con $0\leq a_i<m$ si definisce

$$h_a(x)=\left(\sum_{i=1}^ra_ix_i\right)\bmod m\qquad\mathcal H=\{h_a: a\in\mathbb{Z}_m^r\}$$

Il risultato è tra $0$ e $m-1$, cioè proprio un indice della tabella. Scegliere $h$ a caso significa scegliere $a$ uniformemente, cioè ogni componente $a_i$ uniformemente e indipendentemente.

**Spazio.** Perché $m^r\geq N$ servono $r=\frac{\log N}{\log m}$ cifre, ciascuna di $\log m$ bit: per memorizzare $h_a$ basta memorizzare $a$, cioè

$$r\log m=\log N\ \text{bit}$$

logaritmico nella dimensione dell'universo, invece di $|S|\log m$. La rappresentazione di $h$ deve dipendere dall'universo e non da $S$, che cambia nel tempo. La famiglia ha $|\mathcal H|=m^r=\Theta(n^r)$ funzioni (slide, p. 11), tante quante i vettori $a$, cioè almeno quanti gli elementi di $U$ (esponenzialmente molte), ma per sceglierne e memorizzarne una basta un vettore. Il calcolo di $h_a(x)$ richiede $r$ prodotti e somme modulo $m$. Nel modello **word-RAM** delle slide (manipolare un numero costante di parole macchina costa tempo costante e ogni oggetto d'interesse sta in una parola), memorizzare $h_a$ significa memorizzare un solo valore $a$, e calcolare $h_a(x)$ costa $O(1)$. Esempio delle slide: scelto $a$ a caso, per inserire 10 elementi si calcola $h_a$ 10 volte, sempre con lo stesso $a$, e si ottengono i 10 slot.

> [!quote] Teorema
> $\mathcal H=\{h_a:a\in\mathbb{Z}_m^r\}$ è una famiglia universale.

**Dimostrazione.** Siano $x=(x_1,\dots,x_r)\neq y=(y_1,\dots,y_r)$, scelti dall'avversario guardando la famiglia. Bisogna mostrare che $\Pr[h_a(x)=h_a(y)]\leq\frac1m$, dove l'unica variabile aleatoria è $a$.
- Poiché $x\neq y$, esiste un indice $j$ con $x_j\neq y_j$.
- $h_a(x)=h_a(y)$ se e solo se $\sum_ia_ix_i\equiv\sum_ia_iy_i\pmod m$, cioè, portando a sinistra il termine $j$-esimo:

$$a_j\underbrace{(y_j-x_j)}_{z}\equiv\underbrace{\sum_{i\neq j}a_i(x_i-y_i)}_{\alpha}\pmod m\qquad(1)$$

con $z\not\equiv0$.
- **Principio delle decisioni rimandate** (*principle of deferred decisions*): le componenti $a_i$ sono indipendenti, quindi si può immaginare di scegliere prima tutte le $a_i$ con $i\neq j$ e solo alla fine $a_j$. Fissate le altre, $\alpha$ è un numero fissato tra $0$ e $m-1$.
- Poiché $m$ è primo e $z\not\equiv0$, $z$ ha un unico inverso $z^{-1}$, e la (1) equivale a $a_j\equiv\alpha z^{-1}\pmod m$: tra gli $m$ valori possibili di $a_j$ ce n'è **al più uno** cattivo.
- È come lanciare un dado a $m$ facce con una sola faccia cattiva: $\Pr[h_a(x)=h_a(y)]\leq\frac1m$. $\blacksquare$

> [!info] Il fatto di teoria dei numeri
> Se $m$ è primo e $z\not\equiv0\pmod m$, allora $\gamma z\equiv\beta\pmod m$ ha al più una soluzione $0\leq\gamma<m$ (nelle slide dell'appendice, p. 8, l'incognita si chiama $\alpha$; qui $\gamma$, per non confonderla con la somma $\alpha$ della dimostrazione). Infatti, se $\gamma_1\neq\gamma_2$ fossero due soluzioni, $(\gamma_1-\gamma_2)z\equiv0$, cioè $m$ divide $(\gamma_1-\gamma_2)z$; poiché $m$ è primo e non divide $z$, divide $\gamma_1-\gamma_2$, quindi $\gamma_1=\gamma_2$. Qui si usa che $m$ è primo. In realtà la soluzione è esattamente una (algoritmo di Euclide), e la probabilità è proprio $\frac1m$.

> [!info] Una domanda a lezione
> $a_j$ può valere anche 0: è solo uno dei casi possibili, e non serve escluderlo. La disuguaglianza $\leq\frac1m$ (invece di $=$) riguarda il caso generale; con le $a_i$ uniformi su tutto $\mathbb{Z}_m$ la probabilità di collisione è esattamente $\frac1m$.

Con questa famiglia, usando la proposizione, il carico atteso di ogni slot è $O(n/m)$: spazio $\Theta(m)$ e, con $m\approx n$, tempo atteso $O(1)$ per inserimento, cancellazione e ricerca.

> [!question] Domanda tipica d'esame
> Definisci una famiglia universale di funzioni hash e dimostra che, per $u\in S$, la lunghezza attesa della lista di trabocco di $u$ è al più $1+|S|/m$. Costruisci la famiglia $h_a(x)=\sum_ia_ix_i\bmod m$: quanto spazio serve per rappresentare una funzione e quanto per calcolarla? Dimostra che è universale. Il docente chiede di saper costruire e usare la famiglia (inserire, cancellare, cercare un elemento) e di saperne analizzare spazio e tempo.
### Seconda costruzione: una retta casuale
Si sceglie un primo $p\geq N$, così che $U$ si possa mettere in corrispondenza biunivoca con $\mathbb{Z}_p=\{0,1,\dots,p-1\}$, e un primo $m$ con $n\leq m\leq2n$. Per $a\neq0$ e $b$ in $\mathbb{Z}_p$:

$$h_{a,b}(x)=\big((a\cdot x+b)\bmod p\big)\bmod m\qquad\mathcal H=\{h_{a,b}:a\in\mathbb{Z}_p\setminus\{0\},\ b\in\mathbb{Z}_p\}$$

(fare $\bmod\ 7$ di 178 significa dividere per 7 e prendere il resto). Geometricamente si sceglie una **retta casuale** $y=ax+b$ in $\mathbb{Z}_p$: è iniettiva, quindi elementi distinti vanno in punti distinti, e l'avversario che sceglie $S$ non sa quale retta verrà scelta. Il valore $y$ è ancora in $\mathbb{Z}_p$, troppo grande, e lo si riduce $\bmod\ m$ per trovare il bucket. Per calcolarla si memorizzano $a$ e $b$, cioè $O(\log p)=O(\log N)$ bit. Poiché $p\approx N=|U|$, le slide (p. 14) valutano il costo di ogni operazione di base in $\Theta(\log N)$ (nella prima famiglia, invece, il modello word-RAM dà costo $O(1)$).

Questa famiglia è **universale** e anche **a due a due indipendente** (*2-wise independent*, lemma delle slide a p. 14). A lezione la proprietà è stata enunciata in forma semplificata: per ogni $x\neq y$ e ogni coppia di slot $i,j$

$$\Pr_h\big[h(x)=i\land h(y)=j\big]\leq\Pr[h(x)=i]\cdot\Pr[h(y)=j]=\frac1{m^2}$$

cioè sapere dove è finito un elemento non dice nulla su dove finisce un altro. Per $h_{a,b}$ questa disuguaglianza vale solo approssimativamente: l'enunciato preciso è nel riquadro sotto. *(extra, non da slide)* L'indipendenza a coppie è importante quando si analizza la **varianza** delle liste di trabocco, non solo il valore atteso: la probabilità degli eventi congiunti non supera il prodotto.

> [!warning] L'enunciato preciso nelle slide
> La definizione detta a lezione è una semplificazione. Nelle slide (pp. 14-17, con la nota del docente "rivedere e correggere bene!!!") il lemma è dimostrato **prima** della riduzione $\bmod\ m$, per $X=(ax+b)\bmod p$ e $Y=(ay+b)\bmod p$ con $x\neq y$:
> - **Claim 1**: $X$ e $Y$ sono uniformi su $\mathbb{Z}_p$, perché $a,b$ sono uniformi e $x\mapsto ax+b$ è iniettiva per $a\neq0$;
> - **Claim 2**: $X$ e $Y$ sono **quasi** indipendenti a coppie, $\Pr[X=i\land Y=j]=\frac{1}{(p-1)p}$ per $i\neq j$, perché il sistema $ax+b\equiv i$, $ay+b\equiv j$ ha un'unica soluzione $(a,b)$ (le due equazioni sono indipendenti, dato che $x\neq y$); e $X\neq Y$ sempre.
>
> L'universalità segue così: da Claim 2 si ha $\Pr[Y=j\mid X=i]=\frac1{p-1}$; fissato $i$, i valori $j\neq i$ di $\mathbb{Z}_p$ con $j\equiv i\pmod m$ sono al più $\lceil p/m\rceil-1\leq\frac{p-1}{m}$; per lo [union bound](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Richiami%20di%20probabilit%C3%A0) $\Pr[Y\equiv i\ (\mathrm{mod}\ m)\mid X=i]\leq\frac{p-1}m\cdot\frac1{p-1}=\frac1m$, e sommando su $i$ con peso $\Pr[X=i]=\frac1p$ si ottiene $\Pr[h_{a,b}(x)=h_{a,b}(y)]\leq\frac1m$.
>
> Dopo la riduzione $\bmod\ m$ gli slot non sono esattamente uniformi (se $m$ non divide $p$, alcuni resti hanno una controimmagine in più in $\mathbb{Z}_p$), quindi la condizione $\leq\frac1{m^2}$ per $h_{a,b}$ vale solo **approssimativamente**. All'esame bastano gli enunciati, come detto dal docente.

> [!info] Cosa sapere
> Per la prima famiglia: la costruzione, come si usa (arriva un elemento, come lo si inserisce, lo si cancella, lo si cerca), l'analisi di spazio e tempo, la definizione di universalità con il corollario sulle liste di trabocco e la dimostrazione. Per la seconda: la costruzione (la corrispondenza tra $U$ e $\mathbb{Z}_p$, poi il modulo $m$), l'analisi di spazio e tempo e gli enunciati di universalità e indipendenza a coppie, senza dimostrazioni.

> [!question] Domanda tipica d'esame
> Definisci la famiglia $h_{a,b}(x)=\big((ax+b)\bmod p\big)\bmod m$: quanti bit servono per rappresentare una funzione e quanto costa calcolarla? Enuncia il lemma di universalità e di indipendenza a coppie.
### Insiemi dinamici: raddoppio e dimezzamento
L'analisi assume che $|S|$ resti all'incirca $n$, la dimensione con cui si è dimensionata la tabella. In un ambiente dinamico può cambiare molto: partendo con 20 elementi e facendo 2000 inserimenti, le liste non sono più costanti rispetto alla dimensione vera di $S$. Si usa la tecnica del **raddoppio e dimezzamento** (*doubling/halving*):
- un contatore tiene il numero di elementi presenti;
- quando **raddoppia**, si sceglie una nuova funzione hash casuale per una tabella di dimensione doppia (nuovi parametri, $m$ doppio) e si reinseriscono tutti gli elementi, con costo $O(n)$;
- quando si **dimezza**, lo stesso con una tabella più piccola.

Il costo $O(n)$ si paga solo quando la dimensione raddoppia o si dimezza, quindi il costo **ammortizzato** per operazione (il costo totale di una sequenza di operazioni diviso per il loro numero) resta $O(1)$ (slide, p. 18). *(extra, non da slide)* Tra due ricostruzioni passano almeno $\frac n2$ operazioni.

Nelle slide (p. 18) la regola è più precisa. I parametri sono $n=|S|$, il numero di elementi presenti, una dimensione "virtuale" $N$ della tabella e la dimensione reale $m$, un primo tra $N$ e $2N$:
- all'inizio $n=N=1$;
- quando $n>N$: $N:=2N$, si sceglie un nuovo $m$ e si rifà l'hashing di tutti gli elementi, in tempo $O(n)$;
- quando $n<\frac N4$: $N:=\frac N2$, nuovo $m$ e nuovo hashing.

Si dimezza quando gli elementi scendono sotto un **quarto**, non sotto la metà: così, dopo un raddoppio, ci vogliono molte cancellazioni prima di dover dimezzare, e una sequenza che oscilla attorno alla soglia non provoca un ricalcolo a ogni operazione *(extra, non da slide: le slide indicano solo il costo ammortizzato $O(1)$ per inserimento e cancellazione)*.

> [!question] Domanda tipica d'esame
> Come si mantiene la tabella quando $|S|$ cambia nel tempo? Enuncia la regola di raddoppio e dimezzamento (soglie $n>N$ e $n<N/4$) e spiega perché il costo ammortizzato per operazione è $O(1)$.
### Prossimi passi
Le famiglie universali limitano le liste di trabocco solo **in valore atteso**: con sfortuna possono essere molto più lunghe. La prossima volta si vedrà il **doppio hashing randomizzato** (*perfect hashing*): la costruzione diventa lineare solo con alta probabilità, ma una volta costruita la struttura la ricerca costa $O(1)$ nel **caso peggiore**. È la parte *Perfect (Randomized) Hashing* delle stesse slide, pagine 19-26.
## Hashing perfetto
Lezione 10 (05/11/2026), slide *The Dictionary Problem and the Hash Functions* di Luciano Gualà e Andrea Clementi, parte *Perfect (Randomized) Hashing*, pp. 19-26: il **dizionario statico ottimo**. Con l'[hashing universale](#Hashing%20universale) le liste di trabocco sono corte solo in valore atteso; con un hashing a **due livelli** si ottiene ricerca in tempo $O(1)$ nel **caso peggiore**, spazio $O(n)$ e costruzione quasi lineare con alta probabilità.

> [!warning] Ricostruita dalle sole slide
> Di questa lezione non c'è registrazione: la sezione è ricostruita dalle slide. Argomenti e data vengono dal **diario ufficiale delle lezioni** del docente, quindi sono certi; manca ciò che ha detto a voce. Le slide sono le pp. 19-26 di HASH_FUNCTIONS_LUCIO_ANDY_11-25, con le note scritte a mano dal docente. Dal diario, il 05/11 la lezione è cominciata con l'analisi dettagliata della famiglia con doppio modulo $p$ e $m$, che negli appunti è già in [Seconda costruzione: una retta casuale](#Seconda%20costruzione%20una%20retta%20casuale) con la dimostrazione delle slide, e si è chiusa con l'LSH su spazi metrici generali, in fondo alla nota [03 - Ricerca di oggetti simili](03%20-%20Ricerca%20di%20oggetti%20simili.md).

### Il problema del dizionario statico
Il **dizionario statico** (slide p. 20): dato un insieme $S$ di $n$ elementi (chiavi), fissato una volta per tutte, costruire una struttura dati che supporti la **ricerca**. Rispetto al [problema del dizionario](#Il%20problema%20del%20dizionario) della lezione 9 non ci sono inserimenti e cancellazioni.

> [!quote] Hashing perfetto (slide p. 20)
> Una struttura per il dizionario statico con:
> - tempo $O(1)$ **nel caso peggiore** per ogni ricerca;
> - spazio $O(n)$;
> - tempo di costruzione **quasi** lineare **con alta probabilità**.

La randomizzazione si sposta tutta nella costruzione: una volta costruita la struttura, ogni ricerca costa $O(1)$ senza eccezioni. Con le sole famiglie universali, invece, il costo $O(1)$ era garantito solo [in valore atteso](#Famiglie%20universali).

### L'idea: hashing a due livelli
- **Primo livello**: una funzione $h_1:U\to\{0,\dots,m-1\}$ con $m=\Theta(n)$ distribuisce $S$ in una tabella $H$ di $m$ celle.
- **Secondo livello**: al posto della lista di trabocco, ogni cella $j$ di $H$ punta a una **seconda tabella hash** di dimensione $m_j$, con la sua funzione $h_{2,j}$ (nota a mano: "1 hash table for each cell of $H$", slide p. 20).

Il trucco è la dimensione delle tabelle di secondo livello: se nella cella $j$ finiscono $n_j$ elementi, la tabella ha $m_j\approx n_j^2$ celle, abbastanza perché $h_{2,j}$ non provochi **nessuna collisione**.

### Costruzione del dizionario
> [!quote] Costruzione (slide pp. 21-22)
> - **Step 1**: si sceglie $h_1:U\to\{0,1,\dots,m-1\}$ uniformemente a caso da una famiglia universale, con $m=\Theta(n)$ (ad esempio un primo vicino a $n$), e si inseriscono tutti gli elementi con liste di trabocco usando $h_1$.
> - **Step 1.5** (controllo della dimensione): se $\sum_{j=0}^{m-1}n_j^2>cn$, per una costante $c$ scelta dopo, si ripete lo Step 1.
> - **Step 2**: per ogni $j\in\{0,1,\dots,m-1\}$:
>     - $n_j$ è il numero di elementi mandati in $j$ da $h_1$;
>     - si sceglie $h_{2,j}:U\to\{0,1,\dots,m_j-1\}$ uniformemente a caso da una famiglia universale, con $n_j^2\leq m_j\leq O(n_j^2)$;
>     - si sostituisce la lista di trabocco della cella $j$ con una tabella hash di dimensione $m_j$ che usa $h_{2,j}$.
> - **Step 2.5**: finché $h_{2,j}(u)=h_{2,j}(v)$ per qualche $u\neq v$ con $h_1(u)=h_1(v)$, si risceglie $h_{2,j}$ e si rifà l'hashing di quegli $n_j$ elementi.
>
> Risultato: **nessuna collisione al secondo livello** e **dimensione lineare**.

```pseudo
\begin{algorithm}
\caption{CostruisciDizionarioPerfetto($S$)}
\begin{algorithmic}
\State $n \gets |S|$, $m \gets$ un primo con $m = \Theta(n)$
\Repeat
  \State scegli $h_1$ uniformemente a caso da una famiglia universale $U \to \{0,\dots,m-1\}$
  \State inserisci ogni $u \in S$ nella lista della cella $h_1(u)$ di $H$
  \State $n_j \gets$ lunghezza della lista $j$, per $j = 0,\dots,m-1$
\Until{$\sum_{j=0}^{m-1} n_j^2 \leq c\,n$}
\For{$j = 0$ \textbf{to} $m-1$}
  \State $m_j \gets$ un valore con $n_j^2 \leq m_j \leq O(n_j^2)$
  \Repeat
    \State scegli $h_{2,j}$ uniformemente a caso da una famiglia universale $U \to \{0,\dots,m_j-1\}$
    \State inserisci gli $n_j$ elementi della lista $j$ nella tabella $T_j$ di $m_j$ celle con $h_{2,j}$
  \Until{in $T_j$ non ci sono collisioni}
  \State la cella $j$ di $H$ memorizza $h_{2,j}$ e un puntatore a $T_j$
\EndFor
\end{algorithmic}
\end{algorithm}
```

Le note a mano (slide pp. 21-22) sottolineano due cose:
- $n_j$ è una **variabile aleatoria** che dipende dalla scelta di $h_1\in\mathcal H$;
- anche la struttura associata a ogni cella è una tabella hash ("this is also a 2nd hash table"); al secondo livello $n_j$ elementi finiscono in $\Theta(n_j^2)$ celle, quindi le collisioni sono **improbabili**.

#### Perché serve lo Step 1.5
Nota a mano del docente (slide p. 23): poiché $|S|=n$, vale $\sum_{j=0}^{m-1}n_j=n$, ma le tabelle di secondo livello hanno $m_j=\Theta(n_j^2)$ celle, e la loro dimensione totale

$$\sum_jm_j=\sum_j\Theta(n_j^2)$$

potrebbe essere $\omega(n)$, **superlineare**: è l'errore da evitare. Il punto è che $n_j$ è una variabile aleatoria che l'algoritmo **non controlla**, mentre $m_j$ è un parametro **scelto** dall'algoritmo, $m_j:=\Theta(n_j^2)$. Ad esempio, se $h_1$ mandasse tutti gli elementi nella stessa cella, servirebbe una tabella di $\Theta(n^2)$ celle *(nostra aggiunta)*. Lo Step 1.5 scarta le $h_1$ che portano a una somma dei quadrati troppo grande.

### La ricerca
Le slide non scrivono l'algoritmo di ricerca; segue dalla struttura *(nostra aggiunta)*: per cercare $u$ si calcola $j=h_1(u)$, poi $k=h_{2,j}(u)$, e si confronta $u$ con l'unico elemento eventualmente presente nella cella $k$ della tabella $T_j$. Poiché al secondo livello non ci sono collisioni, ogni cella contiene al più un elemento di $S$: due valutazioni di funzioni hash e un confronto, cioè $O(1)$ nel caso peggiore (con il modello word-RAM della [prima costruzione](#Prima%20costruzione%20prodotto%20scalare%20modulo%20m), dove calcolare una funzione hash costa $O(1)$).

```pseudo
\begin{algorithm}
\caption{Cerca($u$) (nostra aggiunta)}
\begin{algorithmic}
\State $j \gets h_1(u)$
\If{$n_j = 0$}
  \State \Return "assente"
\EndIf
\State $k \gets h_{2,j}(u)$
\If{$T_j[k] = u$}
  \State \Return "presente"
\Else
  \State \Return "assente"
\EndIf
\end{algorithmic}
\end{algorithm}
```

**Spazio** *(nostra aggiunta, le slide riportano solo l'enunciato "space $O(n)$")*: la tabella $H$ ha $m=\Theta(n)$ celle, ciascuna con la descrizione di $h_{2,j}$ (un numero costante di parole nel modello word-RAM) e un puntatore; le tabelle di secondo livello occupano $\sum_jm_j=\sum_jO(n_j^2)=O(cn)=O(n)$ grazie allo Step 1.5.

### Tempo di costruzione: lo Step 2.5
Gli Step 1 e 2 costano $O(n)$; il controllo dello Step 1.5 si analizza a parte (slide p. 24).

> [!quote] Lemma (slide p. 24)
> Fissati $h_1$ e la cella $j$, scegliendo $h_{2,j}$ uniformemente a caso in una famiglia universale con $m_j\geq n_j^2$:
>
> $$\Pr_{h_{2,j}}\big[\exists\,u\neq v\in S,\ h_1(u)=h_1(v)=j:\ h_{2,j}(u)=h_{2,j}(v)\big]<\frac12$$

**Dimostrazione.**
- Sia $S_j$ l'insieme degli $n_j$ elementi con $h_1(u)=j$, e per ogni coppia $u\neq v$ di $S_j$ sia $\mathcal E_{u,v}$ l'evento $h_{2,j}(u)=h_{2,j}(v)$.
- Poiché $h_{2,j}$ è universale su $m_j\geq n_j^2$ celle, $\Pr[\mathcal E_{u,v}]\leq\frac1{m_j}\leq\frac1{n_j^2}$ (la slide sottolinea: "Universal Hashing on $m=n^2$ !!!!!").
- Le coppie non ordinate di $S_j$ sono $\binom{n_j}2=\frac12n_j(n_j-1)$.
- Per lo [union bound](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Richiami%20di%20probabilit%C3%A0):

$$\Pr[\text{errore}]\leq\sum_{\substack{u,v\in S_j\\u\neq v}}\Pr[\mathcal E_{u,v}]\leq\frac12n_j(n_j-1)\cdot\frac1{n_j^2}<\frac12\qquad\blacksquare$$

Quindi ogni tentativo dello Step 2.5 sulla cella $j$ riesce con probabilità almeno $\frac12$, indipendentemente dai tentativi precedenti (ogni volta $h_{2,j}$ è scelta di nuovo). Per ogni $j$ (con $h_1$ fissata):
- il numero di tentativi è dominato da una [variabile geometrica](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Distribuzione%20geometrica) di parametro $\frac12$, quindi $\mathbb E[\#\text{tentativi}]\leq2$;
- con alta probabilità bastano $O(\log n)$ tentativi *(nostra aggiunta: la probabilità che servano più di $k$ tentativi è al più $2^{-k}$, che per $k=2\log_2n$ vale $\frac1{n^2}$; con lo union bound sulle $m=\Theta(n)$ celle, tutte le celle finiscono entro $2\log_2n$ tentativi con probabilità almeno $1-O(\frac1n)$)*;
- ogni tentativo costa $O(n_j)$ (si rifà l'hashing degli $n_j$ elementi).

Il tempo totale dello Step 2.5 è

$$\sum_j(\#\text{tentativi per }j)\cdot O(n_j)=O(\log n)\sum_jO(n_j)=O(n\log n)\quad\text{con alta probabilità.}$$

Nota a mano del docente: in valore atteso il tempo dello Step 2.5 è $\Theta(n)$ *(nostra aggiunta: per la linearità del valore atteso, $\sum_j\mathbb E[\#\text{tentativi per }j]\cdot O(n_j)\leq2\sum_jO(n_j)=O(n)$)*.

### Tempo di costruzione: lo Step 1.5
**Idea** (slide p. 25): si mostra che $\mathbb E\big[\sum_jn_j^2\big]=\Theta(n)$ e poi si usa la [disuguaglianza di Markov](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Disuguaglianza%20di%20Markov).

Per ogni coppia ordinata $(u,v)\in S\times S$ (anche con $u=v$) sia $X_{u,v}$ la variabile di collisione: $X_{u,v}=1$ se $h_1(u)=h_1(v)$, $0$ altrimenti.

> [!quote] Fatto A (slide p. 25)
>
> $$\sum_{j=0}^{m-1}n_j^2=\sum_{u\in S}\sum_{v\in S}X_{u,v}$$

**Dimostrazione** (nota a mano, slide p. 26).
- Le coppie $(u,v)$ con $u$ e $v$ in celle diverse hanno $X_{u,v}=0$ e non contribuiscono.
- Si fissi una cella $j$ e siano $z_1,\dots,z_{n_j}$ gli elementi mandati in $j$. Per tutte le coppie $(z_\ell,z_k)$ con $\ell,k=1,\dots,n_j$ la variabile $X_{z_\ell,z_k}$ vale 1, e le coppie sono $n_j\cdot n_j=n_j^2$.
- Sommando su tutte le celle: $\sum_{u\in S}\sum_{v\in S}X_{u,v}=n_0^2+n_1^2+\dots+n_{m-1}^2$. $\blacksquare$

> [!quote] Lemma (slide p. 25)
> Se $m\geq n$, allora $\mathbb E\big[\sum_jn_j^2\big]\leq2n$, e per $c\geq4$
>
> $$\Pr\Big[\sum_{j=0}^{m-1}n_j^2>cn\Big]\leq\frac12$$

**Dimostrazione.**
- Per il Fatto A e la linearità del valore atteso, e poiché ogni $X_{u,v}$ è binaria:

$$\mathbb E\Big[\sum_jn_j^2\Big]=\sum_{u\in S}\sum_{v\in S}\mathbb E[X_{u,v}]=\sum_{u\in S}\underbrace{\sum_{v\in S}\Pr[h_1(u)=h_1(v)]}_{\leq1+\frac nm}$$

- La somma interna è la lunghezza attesa della lista di trabocco di $u\in S$: per la [proposizione sulle liste di trabocco](#Famiglie%20universali) (il "THM 1" della nota a mano) è al più $1+\frac nm$.
- Quindi $\mathbb E\big[\sum_jn_j^2\big]\leq n\big(1+\frac nm\big)=n+\frac{n^2}m\leq2n$, perché $m\geq n$. (1)
- $\sum_jn_j^2$ è non negativa, e per la disuguaglianza di Markov e la (1):

$$\Pr\Big[\sum_jn_j^2>cn\Big]\leq\frac{\mathbb E\big[\sum_jn_j^2\big]}{cn}\leq\frac{2n}{cn}=\frac2c\leq\frac12\quad\text{scegliendo }c\geq4\qquad\blacksquare$$

Come per lo Step 2.5: il numero atteso di ripetizioni dello Step 1 è al più 2, con alta probabilità ne bastano $O(\log n)$, e ognuna costa $O(n)$; quindi lo Step 1 con il suo controllo costa $O(n\log n)$ con alta probabilità.

> [!info] Riassunto
> | | costo |
> |---|---|
> | ricerca | $O(1)$ nel caso peggiore |
> | spazio | $O(n)$ |
> | costruzione | $O(n\log n)$ con alta probabilità, $O(n)$ in valore atteso |
>
> La riga sul valore atteso della costruzione combina le note a mano ($\mathbb E[\#\text{tentativi}]\leq2$ per entrambi i controlli e $\mathbb E(\text{tempo}(2.5))=\Theta(n)$) *(nostra aggiunta come sintesi)*.

> [!question] Domanda tipica d'esame
> Descrivi l'hashing perfetto a due livelli per il dizionario statico. Perché le tabelle di secondo livello hanno $\Theta(n_j^2)$ celle, e perché serve il controllo $\sum_jn_j^2\leq cn$? Dimostra che lo Step 2.5 riesce con probabilità almeno $\frac12$ per tentativo, e che $\mathbb E[\sum_jn_j^2]\leq2n$ (Fatto A e Markov).
>
> **Traccia su un esempio** *(nostra aggiunta, numeri inventati)*. $n=6$, $m=7$, e $h_1$ distribuisce gli elementi con $(n_0,\dots,n_6)=(3,0,1,2,0,0,0)$.
> - Step 1.5 con $c=4$: $\sum_jn_j^2=9+0+1+4=14\leq cn=24$, si accetta $h_1$.
> - Step 2: $m_0=9$, $m_2=1$, $m_3=4$ (scegliendo $m_j=n_j^2$), le celle vuote non hanno tabella.
> - Step 2.5: per la cella 0 la probabilità di collisione è al più $\binom32\cdot\frac19=\frac13<\frac12$; per la cella 3 è al più $\binom22\cdot\frac14=\frac14$; per la cella 2 (un solo elemento) è nulla.
> - Spazio: $7$ celle di primo livello più $9+1+4=14$ di secondo livello, $21=O(n)$.
> - Ricerca di $u$ con $h_1(u)=0$ e $h_{2,0}(u)=5$: si guarda solo la cella 5 di $T_0$, un confronto.

### Prossimi passi
Le slide sull'hashing finiscono qui (p. 26). La lezione successiva registrata (lezione 11, 10/11) lascia il problema degli oggetti simili e passa al [**modello stream**](05%20-%20Data%20stream.md#Il%20modello%20stream%20pattern%20matching%20e%20campionamento): data sketch, impronte di Karp-Rabin e pattern matching su stream, campionamento uniforme.
