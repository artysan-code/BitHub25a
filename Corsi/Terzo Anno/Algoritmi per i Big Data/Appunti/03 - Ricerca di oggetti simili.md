---
tags:
  - algoritmi-big-data
  - similarita
  - data-mining
  - min-hashing
  - lsh
slide:
  - "Ch03-ABD-Andy_SLIDES 3.pdf"
  - "SLIDES_LSH_PREZZA_11_2026.pdf"
  - "Esercitazione1.pdf"
---
# Ricerca di oggetti simili
## Trovare oggetti simili
Lezione 6 (22/10/2026), seconda parte: comincia il data mining con il problema di **trovare oggetti simili** in grandi dataset (slide Ch03-ABD-Andy_SLIDES 3, pp. 10-20: pp. 10-18 per il problema, la distanza di Jaccard e l'applicazione ai documenti, pp. 19-20 per la pipeline; i numeri di pagina sono quelli del PDF).
Il primo argomento di data mining del corso è trovare **oggetti simili** in un dataset molto grande. Le slide e gli aggiornamenti sono sul sito del libro, mmds.org, utile anche per fare esperimenti. Gli oggetti possono essere foto, documenti di testo, sequenze di DNA, proteine; in ogni caso ci sono due passi fondamentali:
1. **rappresentare** gli oggetti in memoria, in strutture dati;
2. definire cosa significa **simile**, cioè scegliere una **distanza** (una misura della similarità) efficace per l'esigenza dell'utente. Cosa vuol dire che due proteine, due immagini o due documenti sono simili dipende dall'applicazione.

Esempi:
- **nearest neighbor**: data un'immagine target e una collezione di un terabyte di immagini, trovare la più simile. Il processo può selezionarne una quarantina di potenzialmente simili e poi scegliere la migliore (lo *scene completion problem* delle slide);
- **pagine web**: un operatore che raccoglie pagine sul meteo non vuole 200 link a pagine sostanzialmente identiche, e deve farlo su miliardi di pagine che cambiano di continuo;
- **e-commerce**: trovare utenti con acquisti simili, per proporre a un utente quello che hanno comprato gli utenti simili a lui.

Un'immagine si rappresenta come una matrice di valori numerici (il colore di ogni pixel). Oltre al nearest neighbor, un'altra query importante è **all similar pairs**: data una distanza $d$ e una soglia $s$, trovare tutte le coppie di oggetti a distanza al più $s$ (nella parte sul locality-sensitive hashing $s$ sarà invece una soglia sulla similarità: coppie con similarità almeno $s$). Di solito la distanza è tra 0 e 1 e la similarità è il suo complemento, $1-d$.

Il corso si concentra sui **documenti** di testo.

> [!info] Il problema nelle slide (dalle slide)
> Le slide (p. 14-15) formulano il problema così: dati i punti $x_1,\dots,x_N$ ad alta dimensionalità e una funzione distanza $d(x_i,x_j)$, trovare tutte le coppie con $d(x_i,x_j)\leq s$. La soluzione ingenua costa $O(N^2\cdot h)$, con $h$ la dimensione dei dati; la "magia" è farlo in $O(N\cdot h')$ con $h'\ll h$ e con alta confidenza. Nella mappa dei temi di p. 11 questo filone (*high dim. data*) comprende locality-sensitive hashing, clustering, riduzione della dimensionalità, rilevamento di documenti duplicati.
### La barriera quadratica
Se confrontare due oggetti costa $h$, il metodo banale confronta tutte le coppie e costa $O(N^2h)$. Nel mondo dei big data la barriera quadratica è come la differenza tra polinomiale ed esponenziale in teoria della complessità: con $N=10^9$ un algoritmo lineare va bene, uno quadratico ($10^{18}$) è impensabile. L'obiettivo, che richiederà circa un mese, è arrivare a $O(N\,h')$ con $h'$ molto più piccolo di $h$, con metodi randomizzati.

Le difficoltà per i documenti: come capire se due documenti sono simili, come rappresentarli in memoria, e il fatto che spesso sono troppo grandi per stare interamente in memoria.
### Distanza di Jaccard
La **distanza di Jaccard** (che è anche una metrica *(extra, non da slide)*) è definita sui **sottoinsiemi** di un universo invece che su uno spazio vettoriale:

$$\mathrm{Sim}(C_1,C_2)=\frac{|C_1\cap C_2|}{|C_1\cup C_2|}\qquad d(C_1,C_2)=1-\mathrm{Sim}(C_1,C_2)$$

La similarità è sempre tra 0 (intersezione vuota) e 1 (insiemi coincidenti, unione uguale all'intersezione). Nell'esempio delle slide l'intersezione ha 3 elementi e l'unione 8: similarità $\frac38$, distanza $\frac58$.
### La pipeline
Resta da capire che relazione c'è tra documenti e sottoinsiemi. La soluzione, sviluppata nel mese successivo, ha più passi:
1. **shingling**: ogni documento viene spezzettato in "mattoncini" (*shingle*), che diventano gli elementi di un sottoinsieme;
2. **min-hashing**: gli insiemi così ottenuti sono enormi, e vengono **compressi** in oggetti esponenzialmente più piccoli che **preservano** la similarità di Jaccard: se i documenti erano simili, con alta probabilità lo sono anche le loro versioni compresse, e viceversa. Così si passa da $h$ a $h'$, ma restano $N^2$ confronti;
3. **locality-sensitive hashing**: si mappano i documenti compressi in una **tabella hash** con funzioni hash particolari, tali che nelle **[liste di trabocco](04%20-%20Funzioni%20hash%20universali.md#Il%20problema%20del%20dizionario)** finiscano tutti e soli gli elementi simili tra loro. Ogni documento si inserisce una volta sola, con costo lineare, e le liste di trabocco danno direttamente le coppie candidate.

La figura di p. 20 (dalle slide) riassume i passi e che cosa esce da ciascuno: lo shingling produce l'**insieme di stringhe di lunghezza $k$** che compaiono nel documento; il min-hashing produce le **firme**, vettori brevi di interi che rappresentano gli insiemi e ne riflettono la similarità di Jaccard; il locality-sensitive hashing produce le **coppie candidate**, cioè le coppie di firme da sottoporre a un test di similarità.

Il dettaglio di shingling e min-hashing è nella [lezione successiva](#Shingling%20e%20min-hashing).

> [!info] Output sensitive
> Rispondendo a una domanda a fine lezione: per essere confidenti si usano molte funzioni hash (ad esempio 100), quindi un documento compare in più bucket. Il costo è comunque sotto $N^2$, ma l'algoritmo è **output sensitive**: se le coppie simili fossero dell'ordine di $N^2$, bisognerebbe comunque restituirle tutte. Nelle applicazioni pratiche le coppie simili sono molte meno di tutte le coppie. Per trovare gli oggetti simili a un dato oggetto basta calcolarne l'hash e leggere la lista di trabocco corrispondente.
### Note organizzative
La lezione del martedì finisce di solito un po' prima perché alle 11 il docente ha un altro impegno istituzionale a cui deve essere presente; come compromesso si può iniziare alle 9:05, non prima.
## Shingling e min-hashing
Lezione 7 (27/10/2026), slide Ch03-ABD-Andy_SLIDES 3 (capitolo 3 *Finding Similar Items in Large Data Sets*), pp. 11-41 del PDF (le pp. 11-20 riprendono e ripetono quanto visto alla fine della lezione 6; il materiale nuovo va da p. 21, shingling, a p. 41; adattamento del docente delle slide di Leskovec, Rajaraman e Ullman, *Mining of Massive Datasets*, mmds.org): dopo un riepilogo dell'ingresso nel data mining ([Trovare oggetti simili](#Trovare%20oggetti%20simili)), si affronta il primo passo concreto per il problema della **similarità tra documenti**: trasformare un testo in un insieme con lo **shingling**, confrontare gli insiemi con la **similarità di Jaccard**, e comprimere la rappresentazione con il **min-hashing**, uno sketch randomizzato che preserva la similarità di Jaccard. Qui comincia a servire tutta la parte di probabilità vista nelle lezioni precedenti ([02 - Algoritmi randomizzati e probabilità > Concentrazione attorno al valore atteso](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Concentrazione%20attorno%20al%20valore%20atteso)).
### Dove ci collochiamo nel data mining
Il data mining comprende moltissimi problemi, che si possono organizzare per **tipo di dati** da gestire o per **metodologia** applicata. Il corso si colloca soprattutto su:
- **dati ad alta dimensionalità** (*high dimensional data*): ogni oggetto è un vettore in uno spazio metrico con moltissime dimensioni. In geometria computazionale nel piano la dimensione $d=2$ è una costante e si analizza l'algoritmo solo rispetto al numero di punti $n$ (come per il minimo albero ricoprente su punti del piano). Qui invece anche $d$ è un parametro rilevante: un'immagine, ad esempio, è un vettore con tante componenti quanti sono i pixel di uno schermo 4K, e un film è una sequenza enorme di questi vettori;
- **grafi**, quando bisogna modellare anche le connessioni tra i dati;
- **data stream**, in cui i dati sono potenzialmente infiniti, arrivano come un flusso, non si possono memorizzare tutti e bisogna rispondere alle query man mano ([01 - Introduzione al corso e al data mining > Data stream](01%20-%20Introduzione%20al%20corso%20e%20al%20data%20mining.md#Data%20stream)).

Il **machine learning** (algoritmi che imparano da dati di addestramento per rispondere su input con una distribuzione statistica simile, reti neurali, LLM) non è trattato: è materia di corsi della magistrale. Di ogni argomento il corso fa vedere "l'ABC": le basi e le prime applicazioni.
### Il problema della similarità
Uno strumento centrale è il **locality-sensitive hashing**, che serve a trovare oggetti simili tra loro rispetto a una nozione di similarità ben definita. Molti problemi si riducono a **trovare insiemi simili**:
- pagine con una grande frazione di parole in comune (rilevamento dei duplicati, classificazione per argomento);
- clienti che hanno comprato una grande frazione degli stessi prodotti, o prodotti con insiemi di clienti simili;
- immagini con caratteristiche simili, utenti che hanno visitato siti simili.

In generale l'input sono punti $x_1,\dots,x_N$ ad alta dimensionalità (un'immagine è un lungo vettore di colori dei pixel, $x\in\{0,1,\dots,c\}^h$ con $h$ la dimensione del dato) con una funzione distanza $d(x_i,x_j)$. Due query collegate:
- **nearest neighbor**: dato un oggetto (ad esempio una foto) e un database di milioni di oggetti, trovare il più simile. Esempio delle slide: lo *scene completion problem* (Hays e Efros, SIGGRAPH 2007), che completa una parte mancante di una foto cercando le immagini più simili in un'enorme collezione;
- **all similar pairs** (*all documents*): dato l'intero database e una **soglia** $s$, fissata una metrica, trovare tutte le coppie di oggetti con similarità almeno $s$ (equivalentemente, con distanza $d(x_i,x_j)\leq s$ per una soglia sulla distanza); le *coppie candidate* sono invece l'output approssimato dell'LSH, da verificare.

Chi sa risolvere una delle due di solito sa risolvere anche l'altra.
#### La barriera quadratica sulle coppie
Con $N$ oggetti e un costo $h$ per confrontare una coppia, il metodo banale (ricerca esaustiva su tutte le coppie, con una matrice di bit $N\times N$ o con un vettore degli oggetti) costa tempo e/o spazio

$$O(N^2\,h)$$

Entrambi i fattori sono inaccettabili:
- con un miliardo di oggetti, $N^2$ è insostenibile;
- $h$ è enorme, perché ogni oggetto è un vettore con moltissime dimensioni (vedremo ordini come $27^{10}$).

L'obiettivo delle prossime lezioni (la "magia" delle slide) è un costo $O(N\,h')$ con $h'\ll h$, con alta confidenza e non nel caso peggiore: quasi **lineare** in $N$ e con un costo per confronto **logaritmico** in $h$.
#### Similarità tra documenti
L'applicazione studiata è questa: dato un numero enorme $N$ di documenti (milioni o miliardi), trovare le coppie **quasi duplicate**:
- siti mirror, esatti o approssimati, da non mostrare entrambi nei risultati di una ricerca;
- articoli simili su molti siti di notizie, da raggruppare per "stessa notizia";
- molti piccoli pezzi di un documento che compaiono, in ordine diverso, in un altro.

Le difficoltà: troppi documenti per confrontare tutte le coppie, e documenti così grandi o così tanti da non stare in memoria principale.

La soluzione è una pipeline:
1. **input**: un universo enorme di documenti;
2. **shingling**: trasforma i documenti in insiemi (grandi);
3. **min-hashing**: trasforma gli insiemi grandi in **firme** corte, vettori di interi, preservando la similarità di Jaccard;
4. **locality-sensitive hashing**: si concentra sulle coppie di firme che probabilmente vengono da documenti simili, superando la barriera $\Theta(N^2)$;
5. **output**: le coppie candidate, da verificare.

Questa lezione copre i passi 2 e 3.
### Similarità di Jaccard
Siano $C_1,C_2$ due sottoinsiemi di uno stesso universo finito, tipicamente molto grande: per i documenti, l'insieme $U^k$ di tutti i $k$-shingle possibili, con $U$ l'alfabeto dei token (notazione delle slide, pp. 18-24).

> [!quote] Similarità e distanza di Jaccard
>
> $$\mathrm{Sim}(C_1,C_2)=\frac{|C_1\cap C_2|}{|C_1\cup C_2|}\qquad d(C_1,C_2)=1-\mathrm{Sim}(C_1,C_2)$$

Per ogni applicazione bisogna prima decidere cosa significa "distanza": la scelta del corso è la distanza di Jaccard su una famiglia di sottoinsiemi. Esempio delle slide: due insiemi con 3 elementi nell'intersezione e 8 nell'unione hanno similarità $\frac38$ e distanza $\frac58$.

Con la distribuzione uniforme sui punti dell'universo, la similarità di Jaccard è la **[probabilità condizionata](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Richiami%20di%20probabilit%C3%A0)** di pescare un punto dell'intersezione sapendo di averlo pescato nell'unione:

$$\mathrm{Sim}(C_1,C_2)=\Pr[x\in C_1\cap C_2\mid x\in C_1\cup C_2]$$

(esercizio: basta applicare la definizione di probabilità condizionata). Restringendosi ai casi possibili dentro l'unione, si misura quanta "area" occupa l'intersezione.

Il passaggio fondamentale è da **oggetti concreti** (testi in Word) a **oggetti matematici** (sottoinsiemi di un universo), su cui la distanza è ben definita.
### Shingling
#### La prima idea: le parole in comune
A lezione è stato proposto di confrontare due documenti contando le **parole in comune**: un vettore di bit con una componente per ogni parola del vocabolario inglese, a 1 se la parola compare nel documento. Due obiezioni:
- **la frequenza**: un bit 0/1 non distingue una parola che compare 20 volte da una che ne compare 2000, e due testi così non sono simili. Le parole molto comuni ("the") vanno poi pesate meno o tolte, il che richiede già una statistica delle frequenze;
- **l'ordine**: due testi sono tanto più simili quanto più compaiono nello stesso ordine sequenze di parole o di caratteri, e l'insieme delle parole lo perde.
#### Documenti come stringhe
Sia $U$ l'alfabeto dei token, nelle slide *Alphabet* (per testi in inglese circa 27 caratteri, spazio compreso). Un documento è un **elemento** di $U^*$, l'insieme di tutte le stringhe finite su $U$ (non un sottoinsieme). Da qui in poi "documento" significa questo.

> [!quote] $k$-shingle
> Un **$k$-shingle** (o $k$-gramma) di un documento è una sequenza di $k$ **token** consecutivi che compare nel documento; i token possono essere caratteri, parole o altro. L'insieme dei $k$-shingle di $D\in U^*$, indicato con $S(D)$, è l'**insieme** (non ordinato, senza ripetizioni) di tutti i suoi $k$-shingle.

Rappresentare un documento come l'insieme delle sue parole, o delle sue parole "importanti", non funziona bene per questa applicazione: bisogna tenere conto dell'**ordine** delle parole, ed è quello che fanno gli shingle.

> [!example] Esempio
> Con $U=\{a,b,c\}$ e $D_1=abcab$, scorrendo il testo da sinistra a destra si incontrano $ab$, $bc$, $ca$ e di nuovo $ab$, che è già nell'insieme. Il 2-shingle di $D_1$ è
>
> $$\{ab,\ bc,\ ca\}$$

Si calcola con una scansione lineare del testo: nessun problema computazionale.
#### Varianti
- **Multi-insiemi**: nella pratica conta anche **quante volte** compare uno shingle, e si usa un multi-insieme: nell'esempio $S'(D_1)=\{ab,bc,ca,ab\}$, con $ab$ due volte. Tutto quello che si farà nel corso si estende a questo caso, ma per semplicità non lo si fa.
- **Parole come atomi**: invece dei caratteri, gli atomi possono essere le **parole** (sequenze separate da spazi). L'alfabeto diventa il vocabolario (decine di migliaia di parole) e un 3-shingle è l'insieme delle triple di parole consecutive che compaiono nel testo. Cambiano molto i parametri, ma il metodo è identico.
- **Ripulitura**: le sequenze troppo frequenti si pesano meno o si eliminano, e a volte si analizzano "col cacciavite" le frasi strutturali del dominio (testi di medicina, di geografia...). Queste scelte dipendono fortemente dall'applicazione.

> [!info] Quanto deve essere grande $k$
> L'ipotesi di lavoro è che documenti con molti $k$-shingle in comune abbiano testo simile, anche se il testo compare in ordine diverso. In teoria $k$ è arbitrario e le soluzioni del corso valgono per ogni $k$, ma la dimensione della rappresentazione cresce **esponenzialmente** in $k$. D'altra parte $k$ va scelto **abbastanza grande**: con $k$ piccolo quasi tutti i documenti contengono quasi tutti gli shingle, l'intersezione è grande e la similarità di Jaccard risulta alta senza significare nulla. Un $k$ più grande cattura meglio l'**ordine** in cui compaiono le cose: interi periodi identici come sequenza, non solo come parole presenti. Indicazione empirica, non una legge: $k=5$ va bene per documenti brevi come le email (ordine di 100 KB), $k=10$ è meglio per documenti lunghi come i libri.

> [!warning] Modellare conta quanto gli algoritmi
> Secondo il docente il vero lavoro del data mining è questo: davanti a una nuova applicazione, trasformare un problema reale in un problema computazionale ben definito, a cui poi applicare gli algoritmi noti. La parte di modellazione è importante quanto l'analisi delle strutture dati, o di più. Il docente consiglia di leggere sul libro il capitolo sulla similarità tra documenti: sulle slide un discorso occupa tre righe, sul libro dieci pagine di esempi ed esercizi.
### La matrice delle caratteristiche
Fissati $U$ e $k$, gli shingle possibili sono $m=|U|^k$. Ogni documento $D$ è rappresentato da un **vettore binario** $C(D)\in\{0,1\}^m$ (slide p. 24; la rappresentazione non è iniettiva: documenti diversi possono avere lo stesso insieme di shingle, ad esempio $abcab$ e $abcabcab$ hanno entrambi $\{ab,bc,ca\}$): una componente per ogni possibile $k$-shingle (in ordine lessicografico), a 1 se lo shingle compare in $D$. Insiemi di $k$-shingle e vettori binari sono invece in corrispondenza biunivoca.

> [!example] Esempio
> Con $U=\{a,b,c\}$ e $k=2$ i possibili shingle sono $3^2=9$: $aa,ab,ac,ba,bb,bc,ca,cb,cc$. Per $D=abcab$:
>
> $$C(D)=(0,1,0,0,0,1,1,0,0)$$
>
> Con $|U|=27$ e $k=10$ il vettore di una sola email ha $27^{10}$ componenti.

Mettendo i vettori dei documenti $1,\dots,N$ come colonne si ottiene la **matrice** (la "matriciona"): $m$ righe, una per ogni shingle possibile, e $N$ colonne, una per ogni documento.
- Il numero di righe **cresce esponenzialmente** con $k$: per questo $k$ va tenuto piccolo.
- La matrice è **estremamente sparsa**: la stragrande maggioranza degli shingle non compare mai nei testi reali ("zvczzy" in inglese non c'è). La sparsità conta molto per la compressione dei dati.
#### Jaccard sulle colonne
Codificando gli insiemi come vettori binari, l'intersezione diventa l'**AND** bit a bit e l'unione l'**OR**. Per due colonne:
- **denominatore**: il numero di righe in cui **almeno una** delle due ha 1 (OR), cioè la dimensione dell'unione;
- **numeratore**: il numero di righe in cui **entrambe** hanno 1 (AND), cioè la dimensione dell'intersezione.

> [!example] Esempi
> Con $C_1=10111$ e $C_2=10011$: intersezione 3, unione 4, similarità $\frac34$, distanza $\frac14$.
>
> Nell'esempio della lezione, con 7 shingle e 4 documenti:
>
> $$\begin{array}{cccc}
> 1&1&1&0\\
> 1&1&0&1\\
> 0&1&0&1\\
> 0&0&0&1\\
> 1&0&0&1\\
> 1&1&1&0\\
> 1&0&1&0
> \end{array}$$
>
> (matrice di p. 30 delle slide) le prime due colonne hanno 1 in entrambe in 3 righe (la 1, la 2 e la 6) e in almeno una in 6 righe, quindi $\mathrm{Sim}(C_1,C_2)=\frac36=\frac12$ e $d(C_1,C_2)=\frac12$: con una soglia $s=0{,}7$ quella coppia non va restituita.

Il calcolo esatto per una coppia costa $O(m)$ (si scorrono tutte le righe), e per tutte le coppie $O(N^2m)$. Con $m=27^{10}$ anche un solo confronto è proibitivo.

> [!info] Gli ordini di grandezza
> Con $N=10^6$ documenti le coppie sono circa $\frac{N^2}{2}\approx5\cdot10^{11}$. Il min-hashing **non** evita questi $\Theta(N^2)$ confronti, ma rende ogni confronto molto più efficiente: il confronto ingenuo di due colonne in $\{0,1\}^{|U|^k}$ costa $\Theta(|U|^k)$, e con $|U|=27$ e $k=10$ è fuori portata.
### Sketch e firme
Le colonne vanno **compresse**, accettando una certa probabilità di errore: non si ottiene più la similarità di Jaccard esatta, ma una **stima** buona con una certa confidenza, mentre la rappresentazione diventa **esponenzialmente** più piccola e il confronto molto più efficiente.

Due termini da qui in poi centrali:
- **sketch** (*data sketch*): una rappresentazione con molti meno bit che conserva solo i "punti essenziali" dell'oggetto, come lo sketch di una dimostrazione;
- **firma** (*signature*): una stringa che dipende fortemente dall'oggetto; se l'oggetto cambia un po', cambia un po' anche la firma.

> [!info] Lo sketch dipende dalla distanza
> Di uno stesso vettore si possono fare infiniti sketch: la scelta dipende da cosa si vuole preservare. Per la similarità di Jaccard si vuole che, con alta probabilità, colonne con similarità **alta** abbiano sketch **uguali** e colonne con similarità **bassa** sketch **diversi**. Per verificare l'**uguaglianza** esatta servirebbe uno sketch del tutto diverso, e lo stesso vale cambiando distanza (ad esempio le distanze di Hamming, euclidea o di Manhattan, citate a lezione ma non trattate nel corso).

Lo schema, in tre passi:
1. si calcolano le **firme** delle colonne, piccoli riassunti delle colonne;
2. si esaminano le coppie di firme per trovare le colonne simili. È essenziale che la similarità delle firme sia legata a quella delle colonne;
3. facoltativo: si verifica che le colonne con firme simili siano davvero simili, tornando alle colonne originali e calcolando la similarità esatta.

Il fattore $N^2$ **resta** (confrontare tutte le coppie può richiedere troppo tempo: è il compito del locality-sensitive hashing), ma ogni confronto diventa molto più economico. Questi metodi possono produrre **falsi negativi** (coppie simili non trovate) e anche **falsi positivi** (coppie candidate che in realtà non sono simili), se si salta la verifica del passo 3 (slide p. 32). La verifica elimina i falsi positivi ma non i falsi negativi, che richiederebbero di ricontrollare tutte le coppie.

L'idea è una **funzione hash** $h$ che mappa ogni colonna $C$ di $m$ bit in una firma $h(C)$ con $|h(C)|\ll|C|=m$, tale che:
1. $h(C)$ sia abbastanza piccola da far stare le firme in RAM (memoria veloce);
2. se $\mathrm{Sim}(C_1,C_2)$ è alta, con alta probabilità $h(C_1)=h(C_2)$; se è bassa, con alta probabilità $h(C_1)\neq h(C_2)$.

Intuitivamente si mettono i documenti in **bucket**, aspettandosi che la maggior parte delle coppie di quasi duplicati finisca nello stesso bucket: le colonne nello stesso bucket sono le coppie **candidate**. La funzione hash dipende dalla metrica, e non tutte le metriche hanno una funzione hash adatta. Per la similarità di Jaccard c'è, ed è il min-hashing.
### Min-hashing
L'unica componente casuale è una **permutazione $\pi$ delle righe** della matrice, scelta uniformemente tra le $m!$ permutazioni. Lo spazio di probabilità su cui si analizza tutto è questo.

> [!quote] Min-hash
> Fissata una permutazione $\pi$ delle righe, il **min-hash** di una colonna $C$ è
>
> $$h_\pi(C)=\text{l'indice, nell'ordine permutato da }\pi\text{, della prima riga in cui }C\text{ ha un }1$$

Una volta fissata $\pi$, $h_\pi$ è deterministica; al variare di $\pi$ casuale, $h_\pi(C)$ è una [variabile aleatoria](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Variabili%20aleatorie). Nelle slide si scrive anche $h_\pi(C)=\min(\pi(C))$. La strategia pratica è usare **più** permutazioni casuali indipendenti (ad esempio 100) per costruire la firma di $C$.

Rappresentare una colonna richiede $m$ bit, rappresentarne il min-hash solo $O(\log m)$ bit, perché è soltanto un indice di riga della matrice: con $m=27^{10}$ si passa da $27^{10}$ bit a circa $10\log_227\approx48$ bit.
#### Esempio
L'esempio della lezione (slide 37 e 41) ha 4 documenti e 7 shingle:

$$\begin{array}{c|cccc}
 & C_1 & C_2 & C_3 & C_4\\\hline
1 & 1 & 0 & 1 & 0\\
2 & 1 & 0 & 0 & 1\\
3 & 0 & 1 & 0 & 1\\
4 & 0 & 1 & 0 & 1\\
5 & 0 & 1 & 0 & 1\\
6 & 1 & 0 & 1 & 0\\
7 & 1 & 0 & 1 & 0
\end{array}$$

Le permutazioni si scrivono indicando per ogni riga la posizione in cui finisce. Ad esempio la prima (marrone alla lavagna), $\pi_1=(2,3,7,6,1,5,4)$, manda la riga 1 in posizione 2, la riga 2 in posizione 3, la riga 3 in posizione 7, e così via. Il min-hash di una colonna è allora la **più piccola posizione** tra le righe in cui la colonna ha 1.
- $C_1$ ha 1 nelle righe 1, 2, 6, 7, che finiscono nelle posizioni 2, 3, 5, 4: $h_{\pi_1}(C_1)=2$.
- $C_2$ ha 1 nelle righe 3, 4, 5, che finiscono nelle posizioni 7, 6, 1: $h_{\pi_1}(C_2)=1$.

Con le altre due permutazioni $\pi_2=(4,2,1,3,6,7,5)$ e $\pi_3=(3,4,7,2,6,1,5)$ si ottiene la **matrice delle firme** (una riga per permutazione, una colonna per documento):

$$\begin{array}{c|cccc}
 & C_1 & C_2 & C_3 & C_4\\\hline
\pi_1 & 2 & 1 & 2 & 1\\
\pi_2 & 2 & 1 & 4 & 1\\
\pi_3 & 1 & 2 & 1 & 2
\end{array}$$

Ad esempio $h_{\pi_2}(C_3)=4$ e $h_{\pi_3}(C_4)=2$, come verificato a lezione.

> [!warning] Refusi nelle slide dell'esempio
> Nella slide 37 l'intestazione della matrice delle firme riporta $\langle\pi_1,\pi_2,\pi_2\rangle$: è un refuso per $\langle\pi_1,\pi_2,\pi_3\rangle$. Nella tabella finale (slide 41) la similarità vera della coppia $C_1$-$C_3$ è scritta $6/7$, ma dalla matrice risulta $\frac34$ ($C_1$ ha 1 nelle righe 1, 2, 6, 7, $C_3$ nelle righe 1, 6, 7: intersezione 3, unione 4).

> [!question] Domanda tipica d'esame
> Qual è il dominio e il codominio del min-hash $h_\pi$? Traccia: fissata $\pi$, $h_\pi:\{0,1\}^m\to\{1,\dots,m\}$. Il dominio non sono le permutazioni né la matrice: sono **tutti** i possibili vettori binari di $m$ componenti, anche se in un'applicazione le colonne sono poche. Il docente avverte che domande come questa le fa, e che non basta sapere la definizione a memoria.
### Il teorema del min-hashing
> [!quote] Teorema
> Per ogni coppia di colonne $C_1,C_2\in\{0,1\}^m$, scegliendo $\pi$ uniformemente tra le permutazioni delle righe,
>
> $$\Pr_\pi\big[h_\pi(C_1)=h_\pi(C_2)\big]=\mathrm{Sim}(C_1,C_2)$$

Le due colonne sono arbitrarie, anche le peggiori; lo spazio di probabilità è dato solo dalla scelta di $\pi$. L'evento non è che le colonne siano uguali, ma che i loro **min-hash** coincidano, cioè che finiscano nello stesso bucket. La probabilità di collisione cresce **linearmente** con la similarità: proprio quello che si voleva.
#### Dimostrazione
A lezione il docente ha detto di "lasciar perdere la dimostrazione" per concentrarsi sull'uso del teorema: la dimostrazione (slide, pagina 39) è stata fatta nella lezione successiva, ed è in [03 - Ricerca di oggetti simili > Dimostrazione del teorema del min-hashing](#Dimostrazione%20del%20teorema%20del%20min-hashing).
#### Uno stimatore non distorto
Per una coppia di colonne $i,j$ sia

$$Z_{ij}=\begin{cases}1&\text{se }h_\pi(C_i)=h_\pi(C_j)\\0&\text{altrimenti}\end{cases}$$

È una variabile [bernoulliana](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Bernoulliana%20e%20binomiale) e per il teorema

$$\mathbb{E}[Z_{ij}]=\Pr[Z_{ij}=1]=\mathrm{Sim}(C_i,C_j)$$

Per questo il min-hashing si chiama uno **stimatore non distorto** (*unbiased*) della similarità di Jaccard.
#### Stimare la similarità con più permutazioni
Il teorema non dà da solo un metodo per **stimare** la similarità, ad esempio per decidere se supera $0{,}7$. Con una sola permutazione l'esito è solo "stesso bucket o no": è come una moneta truccata che fa testa con probabilità ignota $0{,}7$, e dopo un solo lancio non si sa nulla di quel valore. Per aumentare la **confidenza** si usano più firme min-hash, mutuamente indipendenti: la firma di $C$ diventa il vettore $\mathrm{SIG}(C)=\langle h_{\pi_1}(C),\dots,h_{\pi_t}(C)\rangle$.

> [!quote] Similarità tra firme
> La similarità $\text{Sign-Sim}(C_1,C_2)$ di due firme $\mathrm{SIG}(C_1)$ e $\mathrm{SIG}(C_2)$ è la frazione delle funzioni min-hash scelte su cui le due firme coincidono:
>
> $$\text{Sign-Sim}(C_1,C_2)=\frac{\big|\{\ell: h_{\pi_\ell}(C_1)=h_{\pi_\ell}(C_2)\}\big|}{t}$$

È una media delle $t$ variabili $Z$, il cui valore atteso è la similarità di Jaccard: l'obiettivo è stimare $\Pr[Z=1]$.
Per la [legge dei grandi numeri](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Media%20di%20pi%C3%B9%20campioni%20e%20legge%20dei%20grandi%20numeri) e per le disuguaglianze di concentrazione ([Chebyshev](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Disuguaglianza%20di%20Chebyshev), con la varianza di una somma di variabili binarie indipendenti, e i bound di Chernoff) questa frazione converge al valore atteso, cioè alla similarità vera, e si può quantificare la probabilità di errore in funzione di $t$.

L'algoritmo lavora sulla **matrice delle firme**, non sulla matrice originale: stesse $N$ colonne, ma $t$ righe invece di $27^{10}$. Questo è il punto decisivo: una tecnica di sketching serve solo se le query si possono rispondere **usando soltanto gli sketch**, senza tornare a leggere i dati originali.

> [!example] Stime e valori veri nell'esempio
> Dalla matrice delle firme, la stima per $C_1,C_2$ è $\frac03=0$, come la similarità vera ($C_1$ e $C_2$ non hanno shingle in comune). In generale le stime sbagliano: per $C_1,C_3$ la similarità vera è $\frac34=0{,}75$ e la stima $\frac23\approx0{,}67$; per $C_2,C_4$ la similarità vera è $0{,}75$ e la stima $1$; per $C_3,C_4$ entrambe valgono 0 (la tabella di slide 41 riassume tutto: per le coppie 1-3, 2-4, 1-2, 3-4 la similarità vera è $0{,}75$, $0{,}75$, $0$, $0$ e la stima dalle firme $\frac23$, $1$, $0$, $0$; per la coppia 1-3 la slide scrive $6/7$ al posto di $0{,}75$, vedi sopra). Aumentando il numero di permutazioni le stime convergono ai valori veri.

> [!question] Domanda tipica d'esame
> Definisci il min-hash di una colonna e dimostra che la probabilità che due colonne abbiano lo stesso min-hash è la loro similarità di Jaccard. Come si usa questo fatto per stimare la similarità, e con quale confidenza? Traccia: matrice shingle × documenti, permutazione casuale delle righe, prima riga con 1; stimatore non distorto; $t$ permutazioni indipendenti, frazione di coincidenze, concentrazione (Chebyshev, Chernoff).
### Prossimi passi
La lezione si interrompe qui, a pagina 41 delle slide: la discussione sulla stima con più permutazioni continua giovedì (dalla pagina 42: l'algoritmo randomizzato che restituisce $\text{Sign-Sim}$ con $t$ permutazioni, la concentrazione, lo spazio $\Theta(t\log m)$ della firma e il trucco di sostituire le permutazioni con funzioni hash sulle righe). Il min-hashing riduce il costo del singolo confronto, ma non il fattore $N^2$ delle coppie: è il compito del locality-sensitive hashing.
## Locality-sensitive hashing
Lezione 8 (29/10/2026), slide Ch03-ABD-Andy_SLIDES 3, pp. 42-63 del PDF (più la dimostrazione di p. 39 e, dalla tecnica delle bande, i valori di pp. 61 e 65; le pp. 64-69, algoritmo, S-curve e riepilogo, sono riassunte in fondo come "dalle slide"): si dimostra il [teorema del min-hashing](#Il%20teorema%20del%20min-hashing), si discute il costo di generare permutazioni casuali e come le si sostituisce in pratica con funzioni hash, e si affronta l'ultimo passo della pipeline: il **locality-sensitive hashing** (LSH) con la tecnica delle **bande**, che supera la barriera quadratica.
### Ripresa: una funzione hash con località
Si riparte dalla matrice shingle × documenti: $m=|U|^k$ righe, una per ogni $k$-shingle possibile, e $N$ colonne, una per documento, con 1 nella riga $i$ e colonna $j$ se l'$i$-esimo shingle compare nel $j$-esimo documento. La matrice è sparsa, e calcolare la similarità di Jaccard di due colonne è banale (righe con 1 in entrambe diviso righe con 1 in almeno una), ma la matrice è enorme: già con $k$ tra 5 e 10 il numero di righe è impresentabile.

> [!info] Due idee di hashing opposte
> Nelle funzioni hash dei **dizionari** ([il problema del dizionario](04%20-%20Funzioni%20hash%20universali.md#Il%20problema%20del%20dizionario)) si vuole che, **qualunque** sia la coppia di chiavi, la probabilità che finiscano nello stesso slot sia bassa: la collisione non deve dipendere da come si chiamano le chiavi. Qui serve una proprietà di **località**: se due colonne si assomigliano (hanno molti 1 in comune) la probabilità di collisione deve **aumentare**, se sono distanti deve diminuire. Le funzioni hash dei dizionari serviranno comunque, più avanti.
### Dimostrazione del teorema del min-hashing
La dimostrazione, saltata nella lezione precedente, è quella delle slide (pagina 39).
- Sia $X$ una colonna (l'insieme dei suoi shingle) e $y\in X$ una riga in cui $X$ ha 1. Con una permutazione uniforme, $y$ è la prima riga con 1 nell'ordine permutato con probabilità $\Pr[\pi(y)=\min(\pi(X))]=\frac1{|X|}$, dove $|X|$ è il **numero di 1** della colonna: tra tutti gli 1 di $X$ c'è un solo caso favorevole, che $y$ venga prima di tutti gli altri, e la permutazione non favorisce nessuno. Gli 0 non contano, possono finire dove vogliono.
- Per due colonne $C_1,C_2$, i casi possibili per la posizione del primo 1 dell'**unione** sono le righe con 1 in almeno una delle due colonne, tutti equiprobabili: sia $y$ la riga tale che $\pi(y)=\min(\pi(C_1\cup C_2))$, uniforme su $C_1\cup C_2$ per il punto precedente. Le righe con 0 in entrambe le colonne non contano.
- Allora $\pi(y)=\min(\pi(C_1))$ se $y\in C_1$, oppure $\pi(y)=\min(\pi(C_2))$ se $y\in C_2$: una delle due colonne deve avere 1 nella riga $y$.
- Se $y\in C_1\cap C_2$ valgono entrambe e i due min-hash coincidono (valgono entrambi $\pi(y)$). Se invece $y$ appartiene a una sola delle due colonne, ad esempio solo a $C_1$, allora $\min(\pi(C_1))=\pi(y)<\min(\pi(C_2))$, perché $\pi$ è iniettiva e $y$ ha la posizione minima in $C_1\cup C_2$: i due min-hash sono diversi. I due min-hash coincidono quindi se e solo se $y\in C_1\cap C_2$, e i casi favorevoli sono le righe di $C_1\cap C_2$.

$$\Pr[\min(\pi(C_1))=\min(\pi(C_2))]=\frac{|C_1\cap C_2|}{|C_1\cup C_2|}=\mathrm{Sim}(C_1,C_2)\qquad\blacksquare$$

Tutto si basa sul fatto che la permutazione sia scelta **uniformemente**: se alcuni indici fossero privilegiati, ogni posizione avrebbe una probabilità diversa e non basterebbe contare casi favorevoli su casi possibili.
### Stima con $t$ permutazioni
Con una sola permutazione la stima è 1 o 0: se la similarità vera è $0{,}7$ si direbbe 1 oppure 0, con una varianza enorme. Si usano allora $t$ permutazioni indipendenti e si fa la media:

```pseudo
\begin{algorithm}
\caption{Doc-Pair-Check($C_1$, $C_2$, $t$)}
\begin{algorithmic}
\For{$j = 1$ \textbf{to} $t$}
	\State scegli uniformemente a caso una permutazione $\pi_j$ delle $m$ righe
	\State calcola $h_{\pi_j}(C_1)$ e $h_{\pi_j}(C_2)$
\EndFor
\State \Return $\text{Sign-Sim}(C_1, C_2) = |\{j : h_{\pi_j}(C_1) = h_{\pi_j}(C_2)\}| / t$
\end{algorithmic}
\end{algorithm}
```

$\text{Sign-Sim}(C_1,C_2)$ non è uguale a $\mathrm{Sim}(C_1,C_2)$, ma per il teorema ne è il valore atteso, quindi converge a $\mathrm{Sim}(C_1,C_2)$ per $t\to\infty$ (corollario del teorema). Le $t$ variabili binarie "le due colonne collidono con la permutazione $j$" sono indipendenti, quindi valgono i risultati di concentrazione (Chebyshev, [Chernoff](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#I%20bound%20di%20Chernoff)) e la convergenza è esponenziale *(extra, non da slide: segue dai bound di Chernoff; le slide, p. 42, parlano solo di "concentration results")*.

Nella pratica bastano circa **100** permutazioni. Ogni elemento della firma è un indice di riga, quindi occupa $\Theta(\log m)$ bit, e la firma di una colonna $\Theta(t\log m)$ bit: con $t=100$ e indici da 4 byte, circa 400 byte (come nelle slide, p. 43). Il passaggio da $m$ a $\log m$ ha quindi una costante davanti, $t\approx100$, del tutto accettabile visto che $m$ è dell'ordine dei miliardi. La matrice originale $M$ con $m$ righe diventa la **matrice delle firme** $\mathrm{SIG}$ con $t$ righe da $\log m$ bit.
### Il costo delle permutazioni casuali
Per calcolare i min-hash bisogna generare e tenere in memoria le permutazioni (le slide, p. 44, dicono solo che permutare le $m$ righe, anche una volta sola, è troppo costoso). Le permutazioni di $m$ elementi sono $m!$; numerandole (ad esempio per numero di inversioni) e mettendole in corrispondenza biunivoca con stringhe binarie, il modo migliore per sceglierne una uniformemente è generare a caso, bit per bit, una stringa di

$$\log_2(m!)\approx m\log m\ \text{bit}$$

(con l'approssimazione di Stirling), cioè un costo **superlineare** in $m$. Con $m=27^{10}$ anche generare e memorizzare una sola permutazione è un problema, e ne servono $t$ indipendenti.

In pratica si sostituiscono le $t$ permutazioni delle righe con $t$ **funzioni hash** sulle righe: ordinare le righe secondo $f_i(j)$ dà una permutazione "quasi" casuale. Una funzione hash casuale classica è

$$h_{a,b}(x)=\big((a\cdot x+b)\bmod p\big)\bmod m$$

con $a,b$ interi casuali e $p$ un numero primo maggiore di $m$ (è una [famiglia universale](04%20-%20Funzioni%20hash%20universali.md#Seconda%20costruzione%20una%20retta%20casuale), slide p. 45; attenzione: nella nota 04 $p\geq N$ e $m$ è il numero di bucket, qui, come nelle slide, $p>m$ con $m$ numero di righe): per rappresentarla bastano $O(\log m)$ bit invece di $m\log m$.

```pseudo
\begin{algorithm}
\caption{Signature-Matrix($M$, $f_1, \dots, f_t$)}
\begin{algorithmic}
\For{ogni colonna $C = 1, \dots, N$ e ogni $i = 1, \dots, t$}
	\State $\mathrm{SIG}(i, C) \gets \infty$
\EndFor
\For{ogni riga $j = 1, \dots, m$ di $M$}
	\For{ogni colonna $C = 1, \dots, N$}
		\If{$M(j, C) = 1$}
			\For{$i = 1$ \textbf{to} $t$}
				\If{$f_i(j) < \mathrm{SIG}(i, C)$}
					\State $\mathrm{SIG}(i, C) \gets f_i(j)$
				\EndIf
			\EndFor
		\EndIf
	\EndFor
\EndFor
\end{algorithmic}
\end{algorithm}
```

Le iterazioni sono $\Theta(mN)$, ma i $t$ hash si calcolano solo dove $M(j,C)=1$, che in una matrice sparsa capita raramente.

> [!warning] Teoria e pratica
> Una permutazione non crea **collisioni**: indici diversi finiscono sempre in posizioni diverse. Una funzione hash che manda $m$ indici in circa $m$ bucket con probabilità uniforme (lo stesso esperimento delle [palline nelle scatole](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Bilanciamento%20del%20carico)) invece ne crea qualcuna: due righe possono avere lo stesso valore, e due colonne possono risultare con lo stesso min-hash non perché sono simili ma per una collisione. In pratica questi errori si trascurano: con un centinaio di funzioni hash sono rari e la media funziona bene. Il min-hashing è progettato e analizzato con le permutazioni, ed è usato con funzioni hash che minimizzano le collisioni, molto più efficienti; empiricamente funziona bene.
### Perché serve il locality-sensitive hashing
Il quadro: documenti → $k$-shingle → matrice $M$ di $m$ righe → matrice delle firme $\mathrm{SIG}$ di $t$ righe, ciascuna da $\log m$ bit (in tutto $t\log m$ bit per colonna; la slide p. 47 scrive "$t\log m$ rows", intendendo i bit). Il min-hashing ha reso efficiente il confronto di **una** coppia fissata, ma per rispondere alla domanda originale, tutte le coppie candidate con similarità almeno $s$, bisogna ancora confrontare tutte le coppie: il fattore $N^2$ resta.

> [!example] Gli ordini di grandezza
> Con $N=10^6$ documenti le coppie sono $\binom N2\approx5\cdot10^{11}$. Con $10^6$ confronti al secondo e circa $10^5$ secondi in un giorno servono circa 5 giorni; con $N=10^7$ più di un anno.

L'obiettivo dell'LSH: data una soglia $s$ (ad esempio $0{,}8$, un parametro di input), una funzione che dice se due documenti sono una **coppia candidata**, da verificare poi in modo più accurato. Da qui in poi si lavora solo sulla matrice delle firme $\mathrm{SIG}(i,C)$, dimenticando la matrice $M$.

> [!quote] Coppia candidata
> Fissata una soglia $0<s<1$, le colonne $x$ e $y$ di $\mathrm{SIG}$ sono una coppia candidata se
>
> $$\frac{|\{i\in[t]:\mathrm{SIG}(i,x)=\mathrm{SIG}(i,y)\}|}{t}\geq s$$

L'ipotesi di lavoro è che due documenti abbiano la stessa similarità delle loro firme (grazie al corollario del teorema). La similarità di due firme non viene da piccole differenze nei valori: la distanza tra due indici non ha alcun significato. Contano solo i valori **identici**.
### Hashing delle firme intere
L'idea più semplice: si considera la firma di un documento (ad esempio $(2,1,2)$) come la sua **chiave** e la si manda, con una normale funzione hash dei dizionari ([il problema del dizionario](04%20-%20Funzioni%20hash%20universali.md#Il%20problema%20del%20dizionario)), in una tabella con abbastanza bucket da rendere improbabili le collisioni tra chiavi diverse. Firme identiche finiscono sicuramente nello stesso bucket, firme diverse con alta probabilità in bucket diversi. Le coppie candidate si leggono dalle **liste di trabocco**: il costo è lineare per inserire i documenti, e poi **proporzionale all'output**, cioè al numero di coppie simili, che in un dataset grande sono molte meno di $N^2$.

Il problema è che il criterio è troppo forte: due firme sono considerate uguali solo se coincidono in **tutte** le $t$ componenti (un AND). Due colonne con similarità $0{,}75$ superano il test con probabilità $0{,}75^{100}\approx3\cdot10^{-13}$ *(extra, non da slide)*, e anche due firme uguali in 99 componenti su 100 finiscono quasi certamente in bucket diversi.

Il problema "tutte le coppie con similarità almeno $s$" ha una risposta **a gradino**: la funzione ideale vale 0 sotto la soglia e 1 sopra (slide p. 59, "Ideal Performance"). Il min-hashing da solo dà una retta (la probabilità di collisione è la similarità); l'AND su $t$ componenti dà una curva che crolla verso zero al crescere di $t$. Serve una combinazione di AND e OR.
### La tecnica delle bande
Si divide la matrice delle firme in $b$ **bande** di $r$ righe ciascuna, con $b\cdot r=t$ (ad esempio 20 bande da 5 righe). La numerazione delle righe è fissata una volta per tutte e le bande non si sovrappongono.
- Per **ogni banda**, la porzione di ogni colonna in quella banda si manda con una funzione hash in una tabella con $c$ bucket, con $c$ abbastanza grande rispetto a $r$ da evitare con alta probabilità le collisioni tra porzioni diverse.
- Due colonne sono **candidate** se finiscono nello stesso bucket in **almeno una** banda.

Dentro una banda si fa l'AND sulle righe, tra le bande l'OR. Per l'analisi si assume che "stesso bucket" significhi "identiche in quella banda" (*perfect hashing*): l'ipotesi serve solo a semplificare l'analisi, non alla correttezza dell'algoritmo; nelle applicazioni reali si usa l'hashing universale.

Nella figura di p. 54 ogni banda è mandata in una propria tabella di bucket: le colonne 2 e 6 finiscono nello stesso bucket in almeno una banda e sono quindi una coppia candidata (probabilmente simili), mentre le colonne 6 e 7 non condividono nessun bucket e vengono scartate.

> [!example] Esempio: $N=10^5$, $t=100$, $b=20$, $r=5$, $s=0{,}8$
> Con 100.000 documenti e firme di 100 interi, le firme occupano 40 MB. Si vogliono le coppie con similarità almeno $0{,}8$.
> - **Coppia simile**, $\mathrm{Sim}(C_1,C_2)=0{,}8$: si vuole che sia candidata. La probabilità che sia identica in una banda è $0{,}8^5\approx0{,}328$; che non sia identica in nessuna delle 20 bande è $(1-0{,}328)^{20}\approx0{,}00035$ (esatto $0{,}000356$). Solo circa una coppia su 3000 (le slide arrotondano; esattamente una su circa 2800) è un **falso negativo**: si trova il 99,965% delle coppie simili (esattamente 99,964%).
> - **Coppia dissimile**, $\mathrm{Sim}(C_1,C_2)=0{,}3$: si vuole che non sia candidata. La probabilità che sia identica in una banda è $0{,}3^5=0{,}00243$; che lo sia in almeno una banda è $1-(1-0{,}00243)^{20}\approx0{,}0474$. Circa il 4,75% di queste coppie diventa candidato (le slide scrivono 0,0474, troncando $0{,}04749$): sono **falsi positivi**, da esaminare per scoprire che sono sotto la soglia.
### La curva a S
In generale, se due documenti hanno similarità $x$:

$$\Pr[\text{tutte le righe di una banda uguali}]=x^r\qquad\Pr[\text{nessuna banda identica}]=(1-x^r)^b$$

$$\Pr[\text{coppia candidata}]=1-(1-x^r)^b$$

Questa funzione di $x$ non è un gradino, ma ha una forma a **S** con un flesso vicino alla soglia

$$s\approx\left(\frac1b\right)^{1/r}$$

Con $b=20$ e $r=5$ la soglia è circa $0{,}55$, e il salto è netto: la probabilità di essere candidata passa da circa $0{,}19$ con similarità $0{,}4$ a circa $0{,}80$ con similarità $0{,}6$. Con una sola banda di una sola riga ($r=1$) si torna alla retta del min-hashing, un pessimo comportamento a soglia.

> [!example] Tabella per $b=20$, $r=5$ (dalle slide, p. 65)
> Probabilità che almeno una banda sia identica, $1-(1-x^5)^{20}$, in funzione della similarità $x$ (i valori coincidono con quelli delle slide):
>
> | $x$ | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 | 0,7 | 0,8 |
> |---|---|---|---|---|---|---|---|
> | probabilità | 0,006 | 0,047 | 0,186 | 0,470 | 0,802 | 0,975 | 0,9996 |
>
> La soglia teorica $(1/20)^{1/5}\approx0{,}549$ è un'approssimazione della zona in cui la curva sale più rapidamente (la pendenza massima è intorno a $0{,}5$-$0{,}55$).

> [!warning] Soglia e valori citati a lezione
> A lezione il flesso per $b=20$, $r=5$ è stato indicato a $0{,}5$, e la probabilità a $0{,}4$ a $0{,}1$ (e "da $0{,}2$ a $0{,}8$" tra $0{,}4$ e $0{,}6$). Con le formule la soglia approssimata è circa $0{,}55$ (la pendenza massima è intorno a $0{,}5$) e la probabilità vale $0{,}186$ a $0{,}4$ e $0{,}802$ a $0{,}6$, come nella tabella delle slide: i valori a voce sono approssimazioni del docente, quelli della tabella sono esatti.

> [!info] Come si scelgono $b$ e $r$
> Si fa "reverse engineering": data la soglia $s$ desiderata, si scelgono $b$ e $r$ tali che $(1/b)^{1/r}\approx s$; le coppie possibili sono infinite. Poi:
> - aumentare $t=b\cdot r$ rende la curva più ripida, sempre più simile a un gradino (non lo diventa mai, è continua), ma la firma diventa più grande;
> - a $t$ fissato (ad esempio una memoria che regge 100 hash), aumentare $b$ (e diminuire $r$) riduce i **falsi negativi** e aumenta i **falsi positivi**, perché si fa l'OR su più bande; aumentare $r$ fa il contrario, perché l'AND dentro ogni banda è più severo (dalle slide, p. 61: $\Pr[\exists\text{ banda identica}]=1-(1-x^r)^b$ **cresce con $b$** e **decresce con $r$**). Ad esempio con 15 bande da 5 righe invece di 20 i falsi positivi diminuiscono e i falsi negativi aumentano.
>
> I falsi positivi si possono eliminare verificando le coppie candidate sulle colonne vere; i falsi negativi no, se non tornando al metodo esaustivo. Per ridurli al massimo si aumenta $b$ e si diminuisce $r$.

> [!info] Esercizio delle slide: perché l'LSH supera la barriera $\Theta(N^2)$ (p. 51; risposta *(extra, non da slide)*)
> Ogni documento viene inserito una volta per banda ($b$ inserimenti per documento, lineari in $N$) e le coppie candidate si leggono dalle liste di trabocco: il costo è lineare in $N$ più il numero di candidate, cioè **output sensitive**. Funziona quando le coppie davvero simili sono molte meno di $N^2$, come nelle applicazioni pratiche.

> [!info] Similarità e transitività
> Rispondendo a una domanda: se $A$ è simile all'80% a $B$ e a $C$, non segue che $B$ e $C$ siano simili all'80%. Per questo il criterio è sulle **coppie**: due colonne sono candidate se almeno una delle loro $b$ sottofirme finisce nello stesso bucket. Per ogni documento si guardano dove finiscono tutte le sue $b$ sottofirme, non una sola firma.

> [!question] Domanda tipica d'esame
> Perché il min-hashing da solo non basta a trovare tutte le coppie simili? Descrivi la tecnica delle bande e calcola la probabilità che due documenti con similarità $x$ diventino una coppia candidata. Come scegli $b$ e $r$ per una soglia $s$, e come influiscono su falsi positivi e falsi negativi? Traccia: il fattore $N^2$ resta; $b$ bande di $r$ righe, AND dentro la banda e OR tra le bande; $\Pr=1-(1-x^r)^b$, curva a S con soglia $\approx(1/b)^{1/r}$; esempio $b=20$, $r=5$; aumentare $b$ riduce i falsi negativi, aumentare $r$ riduce i falsi positivi.
### Dalle slide, non visto a lezione
Pagine 64-69 delle slide, riassunte in modo sintetico (la tecnica è quella di [La tecnica delle bande](#La%20tecnica%20delle%20bande)).
- **Obiettivo algoritmico** (p. 64). Dati le colonne della matrice delle firme $\mathrm{SIG}$ e la soglia $s$ ($0<s\leq1$), trovare le coppie con similarità delle firme almeno $s$: si applica la tecnica delle bande scegliendo $b$ e $r$ con $b\cdot r\leq t$ (le slide scrivono $\leq$, mentre sopra si è usato $b\cdot r=t$, il caso in cui si usano tutte le righe) e $(1/b)^{1/r}\approx s$. L'output sono le coppie con le $r$ righe identiche in **almeno una** banda. Taratura: aumentare $b$ diminuisce i falsi negativi, aumentare $r$ diminuisce i falsi positivi.
- **Scelta di $r$ e $b$: la S-curve** (p. 66). Con $t=50$ ($r=5$, $b=10$) la curva è quella a S, con soglia $(1/10)^{1/5}\approx0{,}63$ (nella figura il gradino ideale è tracciato a $0{,}6$); l'**area blu** (a destra della soglia, tra la curva a S e il valore 1 del gradino ideale) è il tasso di falsi negativi, l'**area verde** (a sinistra della soglia, tra il valore 0 del gradino ideale e la curva a S) è il tasso di falsi positivi.
- **Riepilogo LSH** (p. 67). Si tarano $b$ e $r$ per prendere quasi tutte le coppie con firme simili ed eliminare la maggior parte delle altre, scelta più bilanciata $s\approx(1/b)^{1/r}$. Poi si controlla in memoria centrale che le coppie candidate abbiano davvero firme simili (stessi valori in molte righe) e, facoltativamente, con un ulteriore passaggio sui dati, che i documenti siano davvero simili, per evitare i falsi positivi.
- **Riepilogo dei tre passi** (pp. 68-69). Shingling: ogni $k$-shingle riceve un identificativo tramite hashing (una riga della matrice grande $M$); la similarità di Jaccard è definita su sottoinsiemi. Min-hashing: hashing che preserva la similarità, con $\Pr[h_\pi(C_1)=h_\pi(C_2)]=\mathrm{sim}(C_1,C_2)$, e funzioni hash al posto delle permutazioni. LSH: hashing per trovare le coppie candidate con similarità $\geq s$ (tecnica delle bande).
## LSH su spazi metrici generali
Lezione 10 (05/11/2026), ultima parte, slide SLIDES_LSH_PREZZA_11_2026, pp. 35-60 (più pp. 70, 73 e 83 per le considerazioni finali): si generalizza il [locality-sensitive hashing](#Locality-sensitive%20hashing) a una **distanza qualsiasi**, con la definizione di famiglia $(d_1,d_2,p_1,p_2)$-sensitive; si amplifica una famiglia con le costruzioni **AND**, **OR** e **AND-OR**; si analizza la **curva di accettazione** con i suoi falsi positivi e falsi negativi, e si applica tutto alla distanza di Jaccard.

> [!warning] Ricostruita dalle slide
> Di questa lezione non c'è registrazione. Gli argomenti e la data sono **certi**, perché vengono dal diario ufficiale del docente: "LSH su spazi metrici generali: definizioni e costruzioni mediante la combinazione AND + OR. Analisi della curva di accettazione: falsi positivi e negativi. Considerazioni finali". Quali pagine siano state proiettate è invece una **nostra deduzione**, e manca tutto ciò che è stato detto a voce. I passaggi marcati *(nostra aggiunta)* non sono nelle slide; dove indicato vengono dalle note di Prezza (*Algorithms for Massive Data*, versione V14 2025, sezione 4.5; le slide la citano come 4.6 perché seguono la versione del 27/02/2026).
>
> I numeri di pagina sono quelli del **PDF**: da p. 23 in poi il numero stampato in fondo alla slide è più piccolo di uno.

### Dalle bande a una teoria generale
Il punto di partenza è lo stesso della lezione 8 ([perché serve l'LSH](#Perch%C3%A9%20serve%20il%20locality-sensitive%20hashing)): con $m$ oggetti le coppie sono $\binom m2=\Theta(m^2)$, e uno sketch rende economico il **singolo** confronto ma lascia quadratico il **numero** di confronti (slide p. 35). Si vogliono bucket in cui gli oggetti vicini finiscano insieme con alta probabilità e quelli lontani raramente, per calcolare la distanza esatta solo dentro i bucket.

Lo schema di base (slide p. 36):
1. si sceglie una funzione hash $h$ dalla famiglia LSH;
2. si inserisce ogni oggetto $x$ nel bucket $H[h(x)]$;
3. per ogni bucket si generano le coppie di oggetti che vi compaiono (le **candidate**);
4. si verificano le candidate con la distanza originale.

La novità è che qui non si parla più di documenti e firme: serve solo un insieme $U$ di oggetti con una **distanza** $d$.

> [!info] Metrica
> $d:U\times U\to\mathbb R$ è una metrica se è non negativa, vale $d(x,y)=0$ se e solo se $x=y$, è simmetrica e soddisfa la disuguaglianza triangolare $d(x,z)\leq d(x,y)+d(y,z)$. La slide p. 12 elenca queste proprietà per la distanza di Jaccard $d_J=1-J$. Nelle dimostrazioni qui sotto non si usano mai *(nostra aggiunta)*: conta solo come la probabilità di collisione dipende da $d(x,y)$.

> [!info] Notazione
> Qui $m$ è il **numero di oggetti** (era $N$ nella lezione 8, dove $m$ erano le righe della matrice), e si ragiona con la **distanza**: vicini significa $d$ piccola, cioè similarità grande.

### Famiglie sensibili alla distanza
Fissata una soglia $t$ sulla distanza, la funzione ideale sarebbe un gradino (slide p. 37):

$$\Pr[h(x)=h(y)]=\begin{cases}1&d(x,y)\leq t\\0&d(x,y)>t\end{cases}$$

In generale è irrealistica: ci si accontenta di una transizione probabilistica, con **due** soglie al posto di una.

> [!quote] Famiglia $(d_1,d_2,p_1,p_2)$-sensitive (slide p. 38)
> Una famiglia $\mathcal H$ di funzioni hash è $(d_1,d_2,p_1,p_2)$-sensitive se, per $g$ scelta uniformemente da $\mathcal H$:
>
> $$d(x,y)\leq d_1\implies\Pr[g(x)=g(y)]\geq p_1$$
>
> $$d(x,y)\geq d_2\implies\Pr[g(x)=g(y)]\leq p_2$$
>
> Parametri desiderabili: $d_1<d_2$, $p_1$ alto, $p_2$ basso.

- $d_1$ è il raggio entro cui si vogliono **riconoscere** i vicini, $d_2$ la distanza oltre cui si vogliono **respingere** gli oggetti.
- $p_1$ è una garanzia **minima** di collisione per le coppie vicine, $p_2$ un limite **massimo** per le coppie lontane (slide p. 39).
- La zona $d_1<d(x,y)<d_2$ **non è vincolata** dalla definizione: su quelle coppie non si promette nulla. Idealmente $d_1$ e $d_2$ sono il più vicini possibile (note di Prezza).
- La probabilità è sulla scelta di $g$, non sui dati: $x$ e $y$ sono fissati, e la garanzia vale per **ogni** coppia *(nostra aggiunta)*.

> [!quote] Due tipi di errore (slide p. 39)
> - **Falso negativo**: coppia vicina che non collide.
> - **Falso positivo**: coppia lontana che collide e diventa candidata.
>
> L'LSH non elimina gli errori: ne controlla probabilisticamente il compromesso.

> [!warning] Refuso nella slide p. 39
> La slide scrive "coppia vicina che non collidere": va letto "che non collide".

#### Il min-hashing è già una famiglia sensibile
> [!quote] MinHash per la distanza di Jaccard (slide p. 54)
> Per qualunque $0\leq d_1\leq d_2\leq1$, MinHash è una famiglia $(d_1,\ d_2,\ 1-d_1,\ 1-d_2)$-sensitive rispetto alla distanza di Jaccard.

**Dimostrazione.**
- Per il [teorema del min-hashing](#Il%20teorema%20del%20min-hashing), $\Pr[\hat h(A)=\hat h(B)]=J(A,B)$, dove $\hat h(A)=\min_{x\in A}h(x)$ e $h$ è una permutazione uniforme.
- Poiché $d_J(A,B)=1-J(A,B)$, si ha $\Pr[\hat h(A)=\hat h(B)]=1-d_J(A,B)$.
- La funzione $1-d$ è decrescente *(passaggio esplicitato, nostra aggiunta)*: se $d_J(A,B)\leq d_1$ la probabilità è almeno $1-d_1$; se $d_J(A,B)\geq d_2$ è al più $1-d_2$. $\blacksquare$

La curva di collisione è quindi una **retta**, $p(d)=1-d$ (slide p. 55): 1 a distanza 0, $0{,}5$ a distanza $0{,}5$, 0 a distanza 1. È una LSH naturale, ma ben lontana dal gradino. Per esempio, con $d_1=0{,}4$ e $d_2=0{,}7$ si ottiene una famiglia $(0{,}4,\ 0{,}7,\ 0{,}6,\ 0{,}3)$-sensitive: perde fino al 40% dei vicini e accetta fino al 30% dei lontani.

> [!example] Un'altra distanza: Hamming *(nostra aggiunta)*
> Per stringhe di lunghezza $n$, la distanza di Hamming $d_H(x,y)$ è il numero di posizioni in cui differiscono (slide p. 5). Si prenda la famiglia delle $n$ funzioni "leggi la coordinata $i$", $h_i(x)=x_i$. Con $i$ uniforme:
>
> $$\Pr[h_i(x)=h_i(y)]=1-\frac{d_H(x,y)}n$$
>
> quindi, con lo stesso ragionamento di prima, la famiglia è $\left(d_1,\ d_2,\ 1-\frac{d_1}n,\ 1-\frac{d_2}n\right)$-sensitive. L'idea di campionare coordinate è nelle slide (p. 6), ma come sketch per **stimare** la distanza. Le note di Prezza avvertono che qui le funzioni disponibili sono solo $n$: se $n$ è piccolo e servono molte funzioni, lo schema non è buono.

### Costruzione AND
> [!quote] AND construction (slide p. 40)
> Siano $h_1,\dots,h_r$ indipendenti e appartenenti a $\mathcal H$. Si definisce
>
> $$h^{\mathrm{AND}}(x)=(h_1(x),\dots,h_r(x))$$
>
> Due oggetti collidono se collidono in **tutte** le $r$ coordinate. Se $\mathcal H$ è $(d_1,d_2,p_1,p_2)$-sensitive, la famiglia ottenuta è $(d_1,\ d_2,\ p_1^r,\ p_2^r)$-sensitive.

**Dimostrazione** *(la formula $p^r$ è nella slide, i passaggi sono nostra aggiunta)*.
- Si fissi una coppia $x,y$ e sia $p=\Pr_{h\in\mathcal H}[h(x)=h(y)]$ la sua probabilità di collisione di base.
- Due tuple sono uguali se e solo se lo sono in ogni coordinata, e le $h_i$ sono indipendenti:

$$\Pr[h^{\mathrm{AND}}(x)=h^{\mathrm{AND}}(y)]=\Pr\Big[\bigwedge_{i=1}^r h_i(x)=h_i(y)\Big]=\prod_{i=1}^r\Pr[h_i(x)=h_i(y)]=p^r$$

- La funzione $p\mapsto p^r$ è crescente su $[0,1]$. Se $d(x,y)\leq d_1$ allora $p\geq p_1$, quindi $p^r\geq p_1^r$; se $d(x,y)\geq d_2$ allora $p\leq p_2$, quindi $p^r\leq p_2^r$. $\blacksquare$

**Effetto** (slide p. 41): poiché $0\leq p\leq1$, **tutte** le probabilità scendono.
- Le collisioni dei vicini diminuiscono: aumenta il rischio di **falsi negativi**.
- Quelle dei lontani diminuiscono in modo più drastico: il rapporto $p_2^r/p_1^r=(p_2/p_1)^r$ tende a 0 *(il rapporto è nostra aggiunta)*.
- I bucket sono più selettivi: meno candidati, meno verifiche.

Numeri della slide: con $p_1=0{,}8$, $p_2=0{,}2$, $r=3$ si ha $p_1^r=0{,}512$ e $p_2^r=0{,}008$.

> [!info] Una chiave sola invece di $r$ (note di Prezza)
> $h^{\mathrm{AND}}(x)$ è una tupla di $r$ interi. Per usarla come indice di una tabella la si comprime in un solo intero con un'ulteriore funzione hash $h'$ (nell'analisi supposta senza collisioni): si risparmia un fattore $r$ di spazio.

### Costruzione OR
> [!quote] OR construction (slide p. 42)
> Si scelgono $b$ funzioni indipendenti $h_1,\dots,h_b$ da $\mathcal H$, una per ciascuna di $b$ tabelle. Una coppia è candidata se collide in **almeno una** delle $b$ tabelle. Se $\mathcal H$ è $(d_1,d_2,p_1,p_2)$-sensitive, la famiglia risultante è
>
> $$\big(d_1,\ d_2,\ 1-(1-p_1)^b,\ 1-(1-p_2)^b\big)\text{-sensitive}$$

**Dimostrazione** *(passaggi dalle note di Prezza, monotonia esplicitata da noi)*.
- Per una coppia con probabilità di base $p$, nella tabella $i$ si ha $\Pr[h_i(x)\neq h_i(y)]=1-p$.
- Per indipendenza $\Pr[\text{nessuna collisione}]=(1-p)^b$, quindi passando al complementare

$$\Pr[\text{almeno una collisione}]=1-(1-p)^b$$

- $p\mapsto1-(1-p)^b$ è crescente su $[0,1]$: da $p\geq p_1$ segue $1-(1-p)^b\geq1-(1-p_1)^b$, da $p\leq p_2$ segue $1-(1-p)^b\leq1-(1-p_2)^b$. $\blacksquare$

**Effetto** (slide p. 43): **tutte** le probabilità salgono.
- I vicini hanno più occasioni di essere recuperati: meno falsi negativi.
- Anche i lontani hanno più occasioni di diventare candidati: più **falsi positivi**.
- Più tabelle significano più spazio e più lavoro.

Numeri della slide: con $p_1=0{,}5$, $p_2=0{,}05$, $b=4$ si ha $1-(1-p_1)^b=0{,}9375$ e $1-(1-p_2)^b\approx0{,}1855$.

> [!info] "Collidere" dopo l'OR non è avere lo stesso hash *(nostra aggiunta)*
> $h^{\mathrm{AND}}$ è ancora una funzione hash. Con l'OR invece non c'è un'unica funzione il cui valore coincida: "collidere" è **definito** come "coincidere in almeno una tabella", e non è una relazione transitiva ($x$ e $y$ possono coincidere nella tabella 1, $y$ e $z$ nella 2, senza che $x$ e $z$ coincidano mai). La definizione di famiglia sensitive si applica leggendo "$g(x)=g(y)$" come "$x$ e $y$ sono candidati".

### Amplificazione AND-OR
Nessuna delle due costruzioni basta: l'AND abbassa $p_2$ ma anche $p_1$, l'OR alza $p_1$ ma anche $p_2$. Si combinano (slide p. 44): AND di $r$ hash per rendere selettivo ciascun bucket, poi OR su $b$ tabelle per recuperare i vicini persi da una singola tabella.

> [!quote] Amplificazione AND-OR (slide p. 44)
> Se la probabilità di collisione di base è $p$, la probabilità finale di diventare candidati è
>
> $$P_{r,b}(p)=1-(1-p^r)^b$$
>
> I parametri diventano
>
> $$p_1'=1-(1-p_1^r)^b\qquad p_2'=1-(1-p_2^r)^b$$
>
> e si usano $rb$ funzioni hash di base.

**Dimostrazione** *(nostra aggiunta)*.
- Per la costruzione AND, la famiglia $\mathcal H^{\mathrm{AND}}$ è $(d_1,d_2,p_1^r,p_2^r)$-sensitive.
- Si estraggono $b$ funzioni indipendenti da $\mathcal H^{\mathrm{AND}}$, usando $r$ funzioni di base **nuove** per ciascuna ($rb$ in tutto), e si applica la costruzione OR, il cui enunciato vale per qualunque famiglia di partenza.
- Sostituendo $p_1^r$ a $p_1$ e $p_2^r$ a $p_2$ si ottiene una famiglia $\big(d_1,\ d_2,\ 1-(1-p_1^r)^b,\ 1-(1-p_2^r)^b\big)$-sensitive. $\blacksquare$

Le soglie $d_1$ e $d_2$ non cambiano mai: l'amplificazione migliora solo le probabilità.

```pseudo
\begin{algorithm}
\caption{Coppie-Candidate($\mathcal{D}$, $\mathcal{H}$, $r$, $b$) (nostra formalizzazione delle pp. 36 e 44)}
\begin{algorithmic}
\State scegli $rb$ funzioni $h_{i,j}$ indipendenti e uniformi da $\mathcal{H}$, con $i = 1,\dots,b$ e $j = 1,\dots,r$
\State $C \gets \emptyset$
\For{$i = 1$ \textbf{to} $b$}
	\State $H_i \gets$ tabella hash vuota
	\For{ogni $x \in \mathcal{D}$}
		\State inserisci $x$ nel bucket $H_i[(h_{i,1}(x), \dots, h_{i,r}(x))]$
	\EndFor
	\State aggiungi a $C$ tutte le coppie che condividono un bucket di $H_i$
\EndFor
\State \Return le coppie $(x, y) \in C$ che superano la verifica con la distanza $d(x, y)$
\end{algorithmic}
\end{algorithm}
```

#### La tecnica delle bande come caso particolare
La [tecnica delle bande](#La%20tecnica%20delle%20bande) della lezione 8 è esattamente l'AND-OR applicato alla famiglia MinHash *(corrispondenza esplicitata da noi)*:

| Bande (lezione 8) | Teoria generale |
|---|---|
| una riga della matrice delle firme | una funzione $\hat h$ estratta dalla famiglia MinHash |
| una banda di $r$ righe | una funzione $h^{\mathrm{AND}}$, cioè una tabella |
| identiche in tutte le righe della banda | collisione AND |
| stesso bucket in almeno una delle $b$ bande | collisione OR |
| firma di $t=br$ righe | $rb$ funzioni hash di base |
| similarità $x$ della coppia | probabilità di base $p=1-d_J$ |
| $1-(1-x^r)^b$ | $P_{r,b}(p)$ |

Cosa si guadagna: la formula della [curva a S](#La%20curva%20a%20S) non dipende da Jaccard. Per usare un'altra distanza basta trovare **una** famiglia di base sensitive, anche debole; l'amplificazione è sempre la stessa.

#### Esempio numerico
Si parte da MinHash con $d_1=0{,}4$ e $d_2=0{,}7$, cioè $p_1=0{,}6$ e $p_2=0{,}3$: sono i valori delle slide pp. 45 e 68. Per vedere gli errori come numeri di coppie, si supponga di avere $1000$ coppie vicine, tutte a distanza esattamente $0{,}4$, e $10^6$ coppie lontane, tutte a distanza esattamente $0{,}7$ *(scenario, conteggi e righe non citate dalle slide: nostra aggiunta, valori verificati al calcolatore)*.

| Costruzione | $r$ | $b$ | hash $rb$ | $p_1'$ | $p_2'$ | falsi negativi attesi | falsi positivi attesi |
|---|---|---|---|---|---|---|---|
| base | 1 | 1 | 1 | 0,6 | 0,3 | 400 | 300.000 |
| solo AND | 5 | 1 | 5 | 0,0778 | 0,00243 | 922 | 2.430 |
| solo OR | 1 | 20 | 20 | $\approx1$ | 0,9992 | $\approx0$ | 999.202 |
| AND-OR (slide p. 45) | 5 | 20 | 100 | 0,802 | 0,0475 | 198 | 47.494 |
| AND-OR (slide p. 68) | 10 | 1200 | 12.000 | 0,9993 | 0,00706 | 0,7 | 7.061 |

Il calcolo per $r=5$, $b=20$, passo per passo:
- **Vicini**: $p_1^r=0{,}6^5=0{,}07776$. Una singola tabella li perde il 92% delle volte, ma con 20 tabelle $p_1'=1-(1-0{,}07776)^{20}\approx1-0{,}198=0{,}802$. Falsi negativi: $1-p_1'\approx19{,}8\%$, cioè circa 198 coppie su 1000.
- **Lontani**: $p_2^r=0{,}3^5=0{,}00243$ e $p_2'=1-(1-0{,}00243)^{20}\approx0{,}0475$. Falsi positivi: circa 47.500 su un milione.

Come leggerlo:
- Il solo AND quasi azzera i falsi positivi ma perde 9 vicini su 10; il solo OR trova tutti i vicini ma accetta praticamente tutto. Solo la combinazione migliora **entrambi** gli errori rispetto alla base.
- Con $r=10$, $b=1200$ entrambi gli errori scendono ancora, ma si calcolano 120 volte più hash che con $r=5$, $b=20$.
- I falsi positivi restano molti in assoluto perché le coppie lontane sono tante: con $r=5$, $b=20$ solo circa l'1,7% delle candidate è davvero vicino (con $r=10$, $b=1200$ circa il 12%). Per questo la **verifica finale** è necessaria. In cambio si verificano circa 48.300 coppie invece di 1.001.000.

> [!warning] Sono garanzie sul caso peggiore *(nostra aggiunta)*
> $1-p_1'$ e $p_2'$ sono gli errori **alle soglie** $d_1$ e $d_2$. Una coppia più vicina di $d_1$ si perde più raramente, una più lontana di $d_2$ si accetta più raramente. Per questo la slide p. 45 dice che il valore effettivo dipende dalla curva di collisione della famiglia di partenza.

### La curva di accettazione
$P_{r,b}(p)=1-(1-p^r)^b$ come funzione della probabilità di base $p$ è la **curva di accettazione** (slide p. 48). "Accettare" significa includere tra i candidati, **non** dichiarare simili: quello lo decide la verifica.

La slide confronta la retta di un MinHash singolo con la curva $r=5$, $b=20$, a forma di S. Le due si incrociano in $p^*\approx0{,}51$ *(valore calcolato da noi)*: sotto $p^*$ l'amplificazione **abbassa** la probabilità, sopra la **alza**. L'AND-OR migliora quindi entrambi gli errori solo se $p_2<p^*<p_1$, e $r$ e $b$ servono a mettere $p^*$ nel posto giusto *(nostra aggiunta)*.

#### Variare $r$ e $b$
> [!quote] Effetto dei parametri (slide pp. 46, 49 e 50)
> - **Aumentare $r$** (AND) sposta la transizione verso probabilità di base più **elevate**: meno falsi positivi, più falsi negativi.
> - **Aumentare $b$** (OR) sposta la transizione verso probabilità di base più **basse**: più recall, cioè meno falsi negativi, ma più candidati da verificare.

**Dimostrazione della monotonia** *(nostra aggiunta)*. Sia $0<p<1$.
- Se $r$ cresce, $p^r$ decresce, $1-p^r$ cresce, $(1-p^r)^b$ cresce e quindi $P_{r,b}(p)$ **decresce**.
- Se $b$ cresce, poiché $0<1-p^r<1$, $(1-p^r)^b$ decresce e quindi $P_{r,b}(p)$ **cresce**. $\blacksquare$

In funzione della **distanza** di Jaccard la curva si specchia, perché $p=1-d_J$ (slide pp. 51 e 56):

$$P_{r,b}(d_J)=1-\big[1-(1-d_J)^r\big]^b$$

A sinistra stanno le coppie simili, a destra le dissimili, e la S è decrescente. Alcuni valori per le tre curve della slide p. 51 *(calcolati da noi)*:

| $d_J$ | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 | 0,7 | 0,8 |
|---|---|---|---|---|---|---|---|
| MinHash singolo | 0,8 | 0,7 | 0,6 | 0,5 | 0,4 | 0,3 | 0,2 |
| $r=3$, $b=10$ | 0,999 | 0,985 | 0,912 | 0,737 | 0,484 | 0,239 | 0,077 |
| $r=5$, $b=20$ | 1,000 | 0,975 | 0,802 | 0,470 | 0,186 | 0,047 | 0,006 |
| $r=10$, $b=50$ | 0,997 | 0,761 | 0,262 | 0,048 | 0,005 | 0,000 | 0,000 |

#### Falsi positivi e falsi negativi sulla curva
Con le soglie $d_1<d_2$ l'asse delle distanze si divide in tre zone *(lettura della curva: nostra aggiunta, a partire dalle definizioni di p. 39)*:
- **$d\leq d_1$**: qui la curva dovrebbe valere 1. Lo spazio **sopra** la curva è la probabilità di falso negativo, al più $1-p_1'=(1-p_1^r)^b$.
- **$d\geq d_2$**: qui la curva dovrebbe valere 0. Lo spazio **sotto** la curva è la probabilità di falso positivo, al più $p_2'=1-(1-p_2^r)^b\leq b\,p_2^r$ (per lo [union bound](02%20-%20Algoritmi%20randomizzati%20e%20probabilit%C3%A0.md#Richiami%20di%20probabilit%C3%A0) sulle $b$ tabelle).
- **$d_1<d<d_2$**: la zona di transizione, senza garanzie.

I due errori non pesano allo stesso modo: un falso positivo costa una verifica in più, un falso negativo è perso, perché la coppia non viene mai esaminata.

> [!example] Perché l'OR conviene quando i lontani sono molto lontani (slide p. 52)
> Con $p_{\text{vicini}}=0{,}8$, $p_{\text{lontani}}=0{,}2$ e $r=5$ fisso, al crescere di $b$ *(valori calcolati da noi, la slide ha solo il grafico)*:
>
> | $b$ | 1 | 5 | 10 | 20 | 50 |
> |---|---|---|---|---|---|
> | vicini $P_{5,b}(0{,}8)$ | 0,328 | 0,863 | 0,981 | 0,9996 | $\approx1$ |
> | lontani $P_{5,b}(0{,}2)$ | 0,0003 | 0,0016 | 0,0032 | 0,0064 | 0,0159 |
>
> I vicini saturano presto, i lontani crescono quasi linearmente in $b$ ma restano rari. Dopo $b\approx20$ altre tabelle non servono: con $r$ fisso si calcolano $rb$ hash per oggetto, e si aggiungono solo costo e falsi positivi.

#### Centrare la transizione su una distanza
> [!quote] Scelta di $r$ dati $b$ e la distanza target (slide p. 58)
> Perché la probabilità finale sia circa $\frac12$ alla distanza $d$ si prende
>
> $$r=\frac{\ln(1-2^{-1/b})}{\ln(1-d)}$$
>
> arrotondando a un intero e verificando la curva ottenuta.

**Dimostrazione.** Si impone il valore $\frac12$ e si isola $r$:

$$1-\big(1-(1-d)^r\big)^b=\tfrac12\iff\big(1-(1-d)^r\big)^b=\tfrac12\iff(1-d)^r=1-2^{-1/b}$$

Passando ai logaritmi, $r\ln(1-d)=\ln(1-2^{-1/b})$, e si divide per $\ln(1-d)\neq0$. $\blacksquare$

Il legame con la soglia $(1/b)^{1/r}$ della lezione 8 *(nostra aggiunta)*: per $b$ grande $1-2^{-1/b}\approx\frac{\ln2}b$, quindi la curva vale $\frac12$ alla similarità $\left(\frac{\ln2}b\right)^{1/r}$, poco sotto $\left(\frac1b\right)^{1/r}$, dove invece vale $1-(1-\frac1b)^b\approx1-\frac1e\approx0{,}63$. Con $r=5$, $b=20$ i due punti sono $0{,}51$ e $0{,}55$.

> [!example] Distanza target $0{,}9$ (slide p. 59)
> Con $d=0{,}9$ e $b=100000$ la formula dà $5{,}16$, arrotondato per difetto a $r=5$. Servono $rb=500000$ MinHash per insieme. La famiglia ottenuta è $(0{,}85,\ 0{,}95,\ 0{,}9995,\ 0{,}031)$-sensitive (note di Prezza): transizione molto ripida, costo elevato.

> [!warning] Precisazioni sulla slide p. 59
> - La slide scrive $\lfloor\dots\rfloor\approx5$: la parte intera inferiore vale **esattamente** 5, è l'argomento a valere circa $5{,}16$.
> - Parla di insiemi "con distanza Jaccard circa $0{,}9$"; le note di Prezza dicono "distanza **al più** $0{,}9$", che è il senso corretto: l'LSH accetta tutte le coppie sotto la soglia. La "soglia alta" del titolo è alta come distanza, quindi accetta anche coppie poco simili (similarità $0{,}1$).
> - Per l'arrotondamento, alla distanza $0{,}9$ la probabilità non è $\frac12$ ma circa $0{,}63$ *(calcolo nostro)*.

> [!warning] Chi controlla la ripidità
> La slide p. 57 (come le note di Prezza) dice che $b$ controlla soprattutto la **ripidità** e $r$ soprattutto la **posizione** della transizione, ma aggiunge che i due parametri vanno letti insieme. Le pp. 49-50 mostrano infatti che anche $b$, a $r$ fisso, sposta la curva. Le due cose si conciliano così *(nostra aggiunta)*: si fissa la posizione $d$, si sceglie $b$ grande e **poi** si ricava $r$ dalla formula di p. 58; $r$ cresce allora con $\ln b$, e la curva diventa più ripida restando centrata in $d$.

#### Vicini quanto si vuole al gradino
Le note di Prezza affermano che, scegliendo $r$ e $b$, ci si avvicina quanto si vuole alla funzione ideale. Ecco perché *(enunciato e dimostrazione: nostra aggiunta)*.

> [!quote] Proposizione
> Sia $\mathcal H$ una famiglia $(d_1,d_2,p_1,p_2)$-sensitive con $0<p_2<p_1<1$, e sia $s$ con $p_2<s<p_1$. Con $b=\lceil s^{-r}\rceil$, per $r\to\infty$ si ha $p_1'\to1$ e $p_2'\to0$.

**Dimostrazione.**
- **Falsi negativi**: con $1-x\leq e^{-x}$ e $b\geq s^{-r}$,

$$1-p_1'=(1-p_1^r)^b\leq e^{-b\,p_1^r}\leq e^{-(p_1/s)^r}\to0$$

perché $p_1/s>1$.
- **Falsi positivi**: per lo union bound e $b\leq s^{-r}+1$,

$$p_2'\leq b\,p_2^r\leq\left(\frac{p_2}s\right)^r+p_2^r\to0$$

perché $p_2/s<1$ e $p_2<1$. $\blacksquare$

Il prezzo è che $b$ cresce **esponenzialmente** in $r$. Con $p_1=0{,}6$, $p_2=0{,}3$, $s=0{,}45$: per $r=5$ bastano $b=55$ tabelle, con falsi negativi $1{,}2\%$ e falsi positivi $12{,}5\%$; per $r=10$ ne servono $2937$, con falsi negativi circa $2\cdot10^{-8}$ e falsi positivi $1{,}7\%$.

### Come scegliere i parametri e quanto costa
Non esiste una scelta ottima di $r$ e $b$ indipendente dal problema (slide p. 46). Si cerca una regione operativa in cui $P_{r,b}(p_1)$ sia alto e $P_{r,b}(p_2)$ basso, e poi si misura il costo su dati rappresentativi.

> [!quote] Il prezzo dell'amplificazione (slide p. 60)
> Per un insieme $A$, calcolare $t=rb$ MinHash in modo diretto costa $O(|A|\cdot t)=O(|A|\,rb)$ valutazioni di hash. Una curva migliore non è gratuita: richiede più hash, memoria e/o parallelismo.

Le $t$ funzioni sono indipendenti, quindi il calcolo si parallelizza bene. Le note di Prezza citano anche un algoritmo di Dahlgaard e altri che scende a $O(|A|+t\log t)$.

### Considerazioni finali
**Sketch e LSH hanno ruoli complementari** (slide p. 70):

| Sketch MinHash | LSH |
|---|---|
| stima la similarità di Jaccard | genera candidati |
| riduce costo e memoria del **singolo** confronto | riduce il **numero** di confronti |
| errore statistico controllabile con il numero $k$ di hash | falsi positivi e negativi controllati probabilisticamente |
| da solo non evita di guardare tutte le coppie | richiede tabelle e parametri di amplificazione |

In una pipeline concreta si usa l'LSH per filtrare e poi MinHash o la distanza esatta per verificare.

**Vantaggi** (slide p. 73): evita molti confronti inutili, è parallelizzabile e adatto a dataset grandi, i parametri si interpretano in termini di probabilità.

**Limiti** (slide p. 73): nessuna garanzia di recuperare ogni vicino; bucket che possono essere molto grandi e sbilanciati; taratura sensibile a dataset, soglia e famiglia hash; costo di memoria e di hashing multiplo. La complessità **subquadratica non è automatica**: dipende dalla distribuzione dei dati e dai parametri. Caso estremo *(nostra aggiunta)*: se tutti gli oggetti sono vicini tra loro finiscono negli stessi bucket, e le candidate tornano a essere $\Theta(m^2)$.

> [!info] Da portare a casa (slide p. 83)
> L'AND riduce le collisioni, l'OR aumenta la probabilità di recupero, l'AND-OR modella il compromesso tra falsi positivi e falsi negativi. La verifica finale resta necessaria: una collisione non è una prova di vicinanza.

> [!info] Nelle stesse slide, ma non risulta dal diario
> - **Nearest-neighbour search** (pp. 61-69): dato un dataset e una soglia $D$, rispondere a query "trova un punto a distanza al più $D$ da $x$" usando le $b$ tabelle dell'AND-OR.
> - **Applicazione** ai documenti Web quasi duplicati ed esempio sugli shingle (pp. 71-72).
> - **Esercizi** (pp. 75-81): utile per questa parte l'esercizio 3 (pp. 79-80), amplificazione con $p_1=0{,}8$, $p_2=0{,}2$, $r=2$, $b=5$; risultati $p_1'\approx0{,}994$ e $p_2'\approx0{,}185$.

> [!question] Domanda tipica d'esame
> Definisci una famiglia $(d_1,d_2,p_1,p_2)$-sensitive e mostra che MinHash lo è per la distanza di Jaccard. Descrivi le costruzioni AND, OR e AND-OR, dimostra come cambiano $p_1$ e $p_2$ e spiega l'effetto di $r$ e $b$ su falsi positivi e falsi negativi. In che senso la tecnica delle bande è un caso particolare?
>
> Traccia:
> 1. le due implicazioni della definizione, e nessun vincolo tra $d_1$ e $d_2$;
> 2. MinHash: $\Pr[\text{collisione}]=J=1-d_J$, quindi $(d_1,d_2,1-d_1,1-d_2)$-sensitive;
> 3. AND: indipendenza, $p^r$, scendono entrambe; OR: complementare, $1-(1-p)^b$, salgono entrambe; in tutti e due i casi serve la monotonia in $p$;
> 4. AND-OR: $1-(1-p^r)^b$ con $rb$ hash; esempio $0{,}6\to0{,}802$ e $0{,}3\to0{,}047$ con $r=5$, $b=20$;
> 5. $r$ grande: meno falsi positivi, più falsi negativi; $b$ grande: il contrario; i falsi positivi si eliminano con la verifica, i falsi negativi no;
> 6. bande: famiglia MinHash, una banda è un AND di $r$ righe, le $b$ bande sono l'OR.

### Prossimi passi
Con questa parte si chiude il problema degli oggetti simili. La lezione 11 (10/11/2026) cambia modello di input: i dati non sono più tutti in memoria ma arrivano uno alla volta, nel **modello stream** ([il modello stream](05%20-%20Data%20stream.md#Il%20modello%20stream%20pattern%20matching%20e%20campionamento), nella nota [05 - Data stream](05%20-%20Data%20stream.md)).
## Esercitazione sul min-hashing
Lezione 21 (17/12/2026), esercitazione del dott. Luca Pepè Sciarria, `Esercitazione1.pdf` (5 pagine): ripasso del **min-hashing** con esercizi dal libro di Leskovec, Rajaraman e Ullman (*Mining of Massive Datasets*, MMDS), le **distanze metriche** e il loro legame con le funzioni LSH, e l'errore nella stima della similarità di Jaccard con il bound di **Chernoff-Hoeffding**.

> [!warning] Ricostruita dal PDF dell'esercitazione
> Non c'è registrazione: la sezione viene dal PDF, creato il giorno stesso della lezione. Il diario del docente elenca gli esercizi 3.3.2 e 3.3.5, l'errore con Chernoff-Hoeffding e la parte su LSH e metriche; l'esercizio 3.3.7, le similarità Overlap e Dice e la velocizzazione del min-hashing sono nel PDF ma non nel diario. I passaggi segnati "(nostra aggiunta)" completano soluzioni che nel PDF sono solo accennate.
### Esercizio 3.3.2, similarità e permutazioni
Quattro insiemi su cinque righe:

| Riga | $S_1$ | $S_2$ | $S_3$ | $S_4$ |
| --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 0 | 1 |
| 2 | 0 | 0 | 1 | 0 |
| 3 | 0 | 1 | 0 | 1 |
| 4 | 1 | 0 | 1 | 1 |
| 5 | 0 | 0 | 1 | 0 |

**(a)** Calcolare la similarità di Jaccard di ogni coppia di colonne. **(b)** Per ogni coppia, quale frazione delle $5!=120$ permutazioni delle righe dà lo stesso min-hash?

| Coppia | $\lvert S_i\cap S_j\rvert$ | $\lvert S_i\cup S_j\rvert$ | Jaccard | Permutazioni che collidono | Frazione |
| --- | --- | --- | --- | --- | --- |
| $S_1,S_2$ | 0 | 3 | 0 | 0 | 0 |
| $S_1,S_3$ | 1 | 4 | 1/4 | 30 | 1/4 |
| $S_1,S_4$ | 2 | 3 | 2/3 | 80 | 2/3 |
| $S_2,S_3$ | 0 | 4 | 0 | 0 | 0 |
| $S_2,S_4$ | 1 | 3 | 1/3 | 40 | 1/3 |
| $S_3,S_4$ | 1 | 5 | 1/5 | 24 | 1/5 |

La frazione coincide sempre con la similarità: è il [teorema del min-hashing](#Il%20teorema%20del%20min-hashing). Il PDF svolge solo $S_1,S_4$ e $S_2,S_4$; le altre quattro coppie le abbiamo contate noi, enumerando tutte le permutazioni.

**Come si contano.** Siano $n$ il numero di righe, $a=|S_i\cap S_j|$ e $z=n-|S_i\cup S_j|$ il numero di righe con zero in entrambe le colonne, che sono **irrilevanti**. I due min-hash coincidono quando la prima riga rilevante nella permutazione è una riga in comune.

> [!quote] Numero di permutazioni che danno collisione
>
> $$a\sum_{k=0}^{z}\frac{z!}{(z-k)!}\,(n-k-1)!$$

**Dimostrazione** (nostra aggiunta). Si classificano le permutazioni secondo il numero $k$ di righe irrilevanti che precedono la prima riga rilevante. Le prime $k$ posizioni si riempiono con righe irrilevanti in ordine: $\frac{z!}{(z-k)!}$ modi. La posizione $k+1$ deve essere una delle $a$ righe in comune. Le restanti $n-k-1$ righe vanno in ordine qualsiasi: $(n-k-1)!$ modi. $\blacksquare$

Per $S_1,S_4$: $a=2$, $z=2$, quindi $2\,(1\cdot4!+2\cdot3!+2\cdot2!)=2\,(24+12+4)=80$. Per $S_2,S_4$: $a=1$, $z=2$, quindi $40$.

> [!warning] Arrotondamenti nel PDF
> Il PDF scrive le frazioni come 0.6 e 0.3: sono $\frac{80}{120}=\frac23\approx0{,}667$ e $\frac{40}{120}=\frac13\approx0{,}333$, altrimenti non coinciderebbero con le similarità del punto (a).

**Quali funzioni hash sono vere permutazioni?** Su $x\in\{0,\dots,5\}$, una funzione è una permutazione se i sei valori sono tutti diversi:

| Funzione | Valori per $x=0,\dots,5$ | Permutazione? |
| --- | --- | --- |
| $h_1(x)=(2x+1)\bmod6$ | 1, 3, 5, 1, 3, 5 | no |
| $h_2(x)=(3x+2)\bmod6$ | 2, 5, 2, 5, 2, 5 | no |
| $h_3(x)=(5x+2)\bmod6$ | 2, 1, 0, 5, 4, 3 | **sì** |

In generale $(ax+b)\bmod m$ è una permutazione di $\{0,\dots,m-1\}$ se e solo se $a$ e $m$ sono **coprimi**: qui $\gcd(2,6)=2$, $\gcd(3,6)=3$, $\gcd(5,6)=1$ (nostra aggiunta).
### Esercizio 3.3.5, similarità zero
> [!quote] Enunciato
> Se la similarità di Jaccard di due colonne è 0, il min-hashing ne dà **sempre** la stima corretta.

**Dimostrazione.**
1. Similarità 0 significa $C_1\cap C_2=\emptyset$: nessuna riga ha 1 in entrambe le colonne.
2. Il min-hash di una colonna è il valore di una riga in cui quella colonna ha 1. Quindi $h(C_1)=h(c_1)$ con $c_1\in C_1$ e $h(C_2)=h(c_2)$ con $c_2\in C_2$, e $c_1\neq c_2$.
3. Se $h$ è una permutazione è iniettiva, quindi $h(c_1)\neq h(c_2)$: i due min-hash sono diversi per **ogni** $h$. La stima, cioè la frazione di min-hash uguali, vale esattamente 0. $\blacksquare$

> [!warning] Serve che $h$ sia una permutazione
> Il PDF dice "per qualunque funzione hash", ma il passo 3 usa l'iniettività. Con una funzione hash qualsiasi due righe diverse possono avere lo stesso valore, e la stima può non essere 0: ad esempio con $h_1$ qui sopra le righe 0 e 3 collidono (nostra aggiunta).

Per una similarità strettamente tra 0 e 1, invece, una singola permutazione sbaglia sempre, perché dà solo 0 o 1: serve la media su più permutazioni (nostra aggiunta).
### Esercizio 3.3.7, min-hashing in parallelo
Con $p$ processi, una matrice di $m$ righe e $n$ colonne si può dividere in due modi:
- **per colonne**: $n/p$ colonne a processo. Ognuno calcola i min-hash delle sue colonne, senza altro lavoro;
- **per righe**, in due round: nel primo ogni processo riduce le sue $m/p$ righe a **una sola**, con il minimo parziale di ogni colonna; nel secondo un unico processo prende le $p$ righe ottenute e tiene il minimo di ogni colonna.

La divisione per righe è corretta perché il minimo di un insieme è il minimo dei minimi delle sue parti (nostra aggiunta). Si preferiscono le righe per sfruttare la **cache**.
### Distanze metriche e LSH
Una **distanza metrica** soddisfa quattro proprietà: $d(x,y)\geq0$; $d(x,y)=0\iff x=y$; $d(x,y)=d(y,x)$; disuguaglianza triangolare $d(x,z)\leq d(x,y)+d(y,z)$.

> [!quote] Teorema (Charikar)
> Sia $s$ una similarità a valori in $[0,1]$. Se esiste una famiglia $\mathcal H$ di funzioni hash con $\Pr_{h\in\mathcal H}[h(x)=h(y)]=s(x,y)$ per ogni coppia, allora $d(x,y)=1-s(x,y)$ soddisfa la disuguaglianza triangolare.

**Dimostrazione.**
1. $d(x,y)=1-s(x,y)=\Pr_h[h(x)\neq h(y)]$. Sia $\Delta_h(x,y)$ l'indicatrice dell'evento $h(x)\neq h(y)$, così che $d(x,y)=\mathbb{E}_h[\Delta_h(x,y)]$.
2. Per **ogni** $h$ fissata vale $\Delta_h(x,z)\leq\Delta_h(x,y)+\Delta_h(y,z)$. I valori sono 0 o 1, quindi potrebbe fallire solo se a destra fossero entrambi 0. Ma allora $h(x)=h(y)=h(z)$, e anche $\Delta_h(x,z)=0$.
3. Si prende il valore atteso e si usa la linearità:

$$d(x,z)=\mathbb{E}_h[\Delta_h(x,z)]\leq\mathbb{E}_h[\Delta_h(x,y)]+\mathbb{E}_h[\Delta_h(y,z)]=d(x,y)+d(y,z)\qquad\blacksquare$$

#### La distanza di Jaccard è una metrica
Sia $d_J(A,B)=1-J(A,B)$ su insiemi non vuoti.
1. $d_J(A,B)\geq0$, ed è $>0$ se $A\neq B$, perché allora $|A\cap B|<|A\cup B|$.
2. $d_J(A,A)=0$, perché $A\cap A=A\cup A=A$.
3. È simmetrica, perché lo sono unione e intersezione.
4. **Triangolare**: per il teorema del min-hashing $\Pr_h[h(A)=h(B)]=J(A,B)$, quindi si applica il teorema di Charikar.

**Dimostrazione diretta della triangolare**, senza hashing. Siano $U=A\cup B\cup C$ e $\triangle$ la differenza simmetrica, con $d_J(A,B)=\frac{|A\triangle B|}{|A\cup B|}$.
1. $A\cup B\subseteq U$ e $B\cup C\subseteq U$: aumentando i denominatori le frazioni diminuiscono, quindi

$$d_J(A,B)+d_J(B,C)\geq\frac{|A\triangle B|+|B\triangle C|}{|U|}$$

2. $U\setminus(A\cap C)\subseteq(A\triangle B)\cup(B\triangle C)$. Infatti un elemento di $U$ fuori da entrambe le differenze simmetriche sta in $B$ se e solo se sta in $A$, e se e solo se sta in $C$: sta quindi in tutti e tre gli insiemi, cioè in $A\cap C$ (giustificazione nostra). Dunque $|A\triangle B|+|B\triangle C|\geq|U|-|A\cap C|$.
3. Mettendo insieme, e usando $A\cup C\subseteq U$:

$$d_J(A,B)+d_J(B,C)\geq1-\frac{|A\cap C|}{|U|}\geq1-\frac{|A\cap C|}{|A\cup C|}=d_J(A,C)\qquad\blacksquare$$

#### Overlap e Dice non hanno una famiglia LSH

$$s_{Overlap}(A,B)=\frac{|A\cap B|}{\min\{|A|,|B|\}}\qquad s_{Dice}(A,B)=\frac{2|A\cap B|}{|A|+|B|}$$

> [!example] Controesempio
> $A=\{1,2,3,4,5\}$, $B=\{1,2,6,7,8\}$, $C=\{1,2,3,4,6,8\}$.
>
> | Distanza $1-s$ | $d(A,B)$ | $d(B,C)$ | $d(A,C)$ | $d(A,B)\leq d(B,C)+d(A,C)$? |
> | --- | --- | --- | --- | --- |
> | Overlap | 3/5 | 1/5 | 1/5 | no: $0{,}6>0{,}4$ |
> | Dice | 3/5 | 3/11 | 3/11 | no: $0{,}6>0{,}545$ |
> | Jaccard (nostra aggiunta) | 3/4 | 3/7 | 3/7 | sì: $0{,}75\leq0{,}857$ |

Violano la triangolare, quindi per il teorema di Charikar letto al contrario **non esiste** nessuna famiglia di funzioni hash con $\Pr[h(A)=h(B)]=s(A,B)$. Il PDF dice che non si possono usare "come misura di similarità": più precisamente, restano similarità legittime, ma non hanno un loro min-hashing (nostra precisazione).
### Quante funzioni hash servono
> [!quote] Lemma (Chernoff-Hoeffding, forma additiva)
> Siano $Y_1,\dots,Y_k$ Bernoulliane di parametro $p$ **indipendenti** e $\hat Y=\frac1k\sum_iY_i$. Per ogni $0<\varepsilon<1$:
>
> $$\Pr\big[|\hat Y-p|\geq\varepsilon\big]\leq2e^{-\varepsilon^2k/2}$$

Con $k$ permutazioni indipendenti $h_1,\dots,h_k$, lo **sketch** di $A$ è la $k$-upla $h_{\min}(A)=(\hat h_1(A),\dots,\hat h_k(A))$ dei minimi, calcolabile in tempo $O(k|A|)$. Lo stimatore è la frazione di componenti uguali, calcolabile in $O(k)$ dai due sketch:

$$J^+(A,B)=\frac1k\sum_{i=1}^k\hat J_{h_i}(A,B),\qquad\hat J_{h_i}(A,B)=\begin{cases}1&\text{se }\hat h_i(A)=\hat h_i(B)\\0&\text{altrimenti}\end{cases}$$

> [!quote] Teorema
> Fissati un errore assoluto $0<\varepsilon\leq1$ e una probabilità di fallimento $0<\delta\leq1$, con
>
> $$k=\left\lceil\frac2{\varepsilon^2}\ln\frac2\delta\right\rceil=O\!\left(\frac{\log(1/\delta)}{\varepsilon^2}\right)$$
>
> funzioni hash si ha $\Pr\big[|J^+(A,B)-J(A,B)|\geq\varepsilon\big]\leq\delta$.

**Dimostrazione.** Per il teorema del min-hashing ogni $\hat J_{h_i}(A,B)$ è una Bernoulliana di parametro $J(A,B)$, e sono indipendenti perché lo sono le permutazioni. Per il lemma la probabilità di errore è al più $2e^{-\varepsilon^2k/2}$, e imponendo $2e^{-\varepsilon^2k/2}\leq\delta$ si ricava $k\geq\frac2{\varepsilon^2}\ln\frac2\delta$. $\blacksquare$

> [!example] Numeri (nostra aggiunta)
> Con $\delta=0{,}05$: per $\varepsilon=0{,}1$ bastano $k=738$ funzioni, per $\varepsilon=0{,}01$ ne servono $73\,778$. Dividere l'errore per 10 costa 100 volte tante funzioni; $k$ non dipende dalla dimensione degli insiemi.

È lo stesso risultato della [stima con $t$ permutazioni](#Stima%20con%20t%20permutazioni) della lezione 8, con le costanti esplicite.
### Velocizzare il min-hashing
L'errore atteso è dell'ordine di $\frac1{\sqrt k}$: per l'1% servono circa $10\,000$ funzioni hash, e scorrere tutte le righe per ognuna è costoso. L'idea è guardare, per ogni permutazione, solo le **prime $m$ righe** delle $n$ totali, con un risparmio di un fattore $\frac nm$. Se in quelle righe una colonna non ha nessun 1, il suo min-hash è $\infty$. Nel confronto tra due colonne ci sono tre casi (dall'esercitazione dell'anno scorso, che li elenca):
1. nessun $\infty$: si confrontano normalmente;
2. un solo $\infty$: i due valori sono **diversi**, perché il minimo vero della colonna con $\infty$ viene dopo;
3. entrambi $\infty$: non si sa nulla, e quella funzione **non si conta**, né tra le uguali né tra le diverse.

Sia $T$ l'insieme degli elementi delle prime $m$ righe. Se almeno uno tra $S_1\cap T$ e $S_2\cap T$ non è vuoto, la probabilità che i due min-hash coincidano è

$$\frac{|S_1\cap S_2\cap T|}{|(S_1\cup S_2)\cap T|}$$

e se $T$ è casuale il suo valore atteso è la similarità di Jaccard. Il compromesso è tra $m$ e il numero di funzioni: con $m$ piccolo ogni funzione costa meno, ma il caso 3 capita più spesso e ne servono di più. Il valore migliore si trova sperimentando.

> [!warning] Notazione del PDF
> Il PDF usa $n$ per il numero di funzioni hash, poi $k$ sia per le funzioni sia per le righe della matrice. Qui $k$ sono le funzioni, $n$ le righe e $m$ le righe esaminate.

> [!question] Domanda tipica d'esame
> Quante funzioni hash servono perché la stima della similarità di Jaccard abbia errore al più $\varepsilon$ con probabilità almeno $1-\delta$? Dimostra che la distanza di Jaccard soddisfa la disuguaglianza triangolare. Perché la similarità di Dice non può avere una famiglia LSH?
>
> *Traccia (nostra).* $k=\frac2{\varepsilon^2}\ln\frac2\delta$, da Chernoff-Hoeffding su $k$ Bernoulliane indipendenti di parametro $J$. Triangolare: $\Delta_h(x,z)\leq\Delta_h(x,y)+\Delta_h(y,z)$ per ogni $h$, poi valore atteso. Dice: $1-s$ viola la triangolare (controesempio), quindi per Charikar non esiste $\mathcal H$ con $\Pr[h(x)=h(y)]=s$.
