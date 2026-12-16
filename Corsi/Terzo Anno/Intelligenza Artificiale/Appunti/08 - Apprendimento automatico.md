---
tags:
  - intelligenza-artificiale
  - machine-learning
  - apprendimento-automatico
slide: []
---
# Apprendimento automatico
## Dai dati non strutturati all'apprendimento automatico
Lezione 17 (30/11/2026), seconda parte: perché serve l'apprendimento automatico. Si distinguono i dati **strutturati** da quelli **non strutturati** (testi, immagini), dove il formato non dice nulla sul significato; si discute il ruolo della conoscenza (contro il "contesto"), il problema del **retrieval** e l'estrazione di entità dai testi. Poi si costruiscono rappresentazioni sempre più ricche, dai vettori booleani (pixel, *bag of words*) ai multinsiemi e alle **distribuzioni di probabilità**, fino ai **modelli del linguaggio** e all'ipotesi di Markov, con un cenno alla classificazione del sentiment tramite prompt.

> [!warning] Slide da integrare
> Per questa parte non ci sono slide (non sono state pubblicate slide di machine learning): la nota è ricavata dalla sola registrazione, che in diversi punti è molto rumorosa. Gli esempi alla lavagna (il disegno, la frase con Vittorio Sgarbi) sono ricostruiti dall'audio.
### Il problema: dati senza struttura
Il docente dice che in questa parte "fa il linguista" perché il problema degli informatici oggi riguarda i prodotti in linguaggio naturale, le pagine web e tutti i dati semistrutturati: come si lavora su dati che **non stanno in una base di dati**, cioè testi, parole, ma anche immagini? Quando in logica si è introdotta la rappresentazione della conoscenza, si è vista anche la cura delle parole: WordNet dice cosa significano. **Comprendere** un testo significa trovare come le parole si collegano ai sensi del dizionario, cioè **scegliere il senso**, senza vie di mezzo: in *il cane dormiva* il cane non è quello della pistola (a meno di un testo letterario, e anche allora lo capiremmo). Per stabilire se una cosa è vera rispetto a una domanda bisogna averla compresa, cioè averne trovato l'interpretazione giusta.

Con i **dati strutturati** (numeri, colonne e tabelle di una base di dati; secondo il docente circa il 20% dei dati di un'impresa) il significato è dato **a priori** dal sistema informativo: si descrivono entità, relazioni e tabelle, e il valore nella colonna $j$ della tupla $i$ è il valore del $j$-esimo attributo di quella tupla. Nei dati **non strutturati** questa informazione **non c'è**.

> [!example] Il disegno alla lavagna
> Il docente fa un disegno e chiede cosa rappresenti. Gli studenti vedono una cucina, una cappa sopra i fornelli, un cappello; per lui è un **monitor con una tastiera**, l'icona di un PC. Eppure l'immagine **non è ambigua**: è una figura in bianco e nero, alcuni pixel bianchi e il resto nero, e la foto di un telefono è in corrispondenza uno a uno con essa (a meno di un ridimensionamento). Il problema è che il **formato** con cui un oggetto è rappresentato è indipendente dal suo **significato**.

Chi progetta la rappresentazione digitale delle immagini inventa pixel e codifica RGB e magari comprime con MPEG, perché la matrice di pixel si memorizzi in modo economico e si ricostruisca la stessa immagine su qualsiasi schermo (un telefono, un server con GPU). È l'obiettivo di chi fa sistemi software, ma non basta: lì il problema **comincia**, perché quelle elaborazioni non risolvono la corrispondenza tra l'immagine e il suo significato. È quello che serve per una telecamera che dà l'allarme nei luoghi critici di passaggio, per riconoscere i volti o azioni fraudolente (una persona che scassina una vetrina).
#### Contesto o conoscenza?
Uno studente osserva che a una macchina serve un **contesto** per riconoscere qualcosa. Il docente preferisce la parola **conoscenza**: l'immagine resta se stessa, siamo noi a ricondurla a un significato con la nostra conoscenza del mondo e il contesto culturale (l'esempio, poco chiaro nell'audio, è un cartello sul divieto di fumo nei luoghi pubblici). "Contesto" va inteso come in *context-free grammar*: in una grammatica libera dal contesto il significato di un simbolo dipende solo da se stesso, non dai simboli vicini, e un oggetto basta a se stesso per decidere il suo significato.

> [!quote] La funzione con e senza conoscenza
> Una funzione $f(I) = \mathit{sem}$ che, data l'istanza $I$ e la sua rappresentazione, ne decide il significato è una visione **senza contesto**. Dire che serve conoscenza significa usare un'altra funzione $f(I, \mathit{KB})$, che decide in modo accurato, come farebbe una persona, data una base di conoscenza abbastanza grande: non è $f$ resa sensibile al contesto, ma una funzione diversa, con una dimensione in più.

Un altro studente chiede delle parole il cui significato dipende dal contesto. È un'altra storia: il **testo** stesso fa da contesto.

> [!example] "Il cane non c'era"
> - "La mia pistola non funzionava: il cane non c'era" → il cane della pistola;
> - "Sono rientrato a casa ieri sera: il cane non c'era" → l'animale.
>
> Il contesto è il testo che arriva in input, su cui si deve prendere una decisione. *Cane* con *pistola* e *cane* con *casa* sono due contesti tipici della parola. Il senso di una parola si decide grazie alle altre: è la frase intera a scegliere il senso migliore per ogni parola, localmente ma in modo globalmente coerente. È una decisione **congiunta**, presa dopo e non prima.

Non la possono decidere i programmatori: dovrebbero prevedere tutti i casi e scrivere a mano, per ogni parola, quali coppie (*cane*-*casa*, *cane*-*pistola*) servono a disambiguarla. Servono funzioni che lavorano al momento dell'elaborazione, in tempo reale: i sistemi di **machine learning** riescono a mettere insieme le informazioni e a combinarle in tempo reale.
### Perché in questo corso: testi, documenti e retrieval
Oggi il software vive in un ambiente **aperto**, dove non tutto è prevedibile: sul web molta informazione è testuale, e anche un'azienda ha tantissimi dati scritti.

> [!example] Il progetto per l'azienda petrolifera
> Anni fa il docente ha fatto un progetto di IA per un'azienda che produceva apparati da posare sul fondo del mare per estrarre il petrolio: il petrolio arriva attraverso condutture alle petroliere, senza piattaforme in mezzo al mare (che, abbandonate a fine uso, hanno un forte impatto ambientale); a giacimento esaurito si tappa il pozzo. L'azienda aveva esperti di ingegneria chimica, fisica e meccanica molto avanzata, e quasi tutta la documentazione tecnica non era in una base di dati ma **scritta**: ogni progetto aveva la sua relazione in un inglese tecnico, con disegni commentati. Le aziende non hanno il tempo di formalizzare tutto.

Prendere dati di questa natura e usarli con un certo significato è il problema che esiste da quando c'è il web: è il problema di Google, che deve decidere se una pagina, fatta un po' di testo e un po' di immagini, risponde a una domanda.

> [!quote] Il problema del retrieval
> Data un'interrogazione $Q$ e una pagina $P$, decidere se $P$ e $Q$ sono nella relazione "$P$ è **rilevante** per $Q$". Il motore di ricerca deve recuperare le pagine abbastanza rilevanti, ordinarle e mostrare le migliori a blocchi di 10.
#### Entità nei testi
Siccome le pagine sono scritte in linguaggio naturale, bisogna vedere cosa cercare in questi dati, che sono linguistici ma non solo.

> [!example] La frase su Vittorio Sgarbi
> Il docente mostra una frase italiana presa da un commento a notizie RAI, del tipo "... lo affermò anche in un intervento Vittorio Sgarbi ...". Come per *il cane dorme* la frase è una sequenza di categorie grammaticali (pronome, verbo, avverbio, punteggiatura, preposizione, articolo, cioè *determiner* in inglese, nome, nome proprio, ...), e si può vedere come un albero che associa a ogni parola un nodo e mette le parole in relazione. Ne emerge che la frase **cita una persona**, Vittorio Sgarbi: *Vittorio* è un nome proprio di persona maschile in italiano, e un parlante lo capisce anche senza conoscere Sgarbi. Se in futuro si cercano le affermazioni di Vittorio Sgarbi, questa pagina è rilevante, e la frase suggerisce che il testo che segue è una sua affermazione.
>
> Nel testo ci sono altri fenomeni puntuali: una **data** (25 aprile 2023), un'**organizzazione**, un'**espressione monetaria** (miliardi di dollari), **luoghi** (gli USA, Roma). Sono riferimenti a nomi propri che fanno parte della conoscenza del mondo.

Per una stringa di caratteri anonima la domanda "di chi parla questo testo?" non ha risposta (il testo non parla della stringa *intervento*): il significato va prima **estratto**. Le maiuscole da sole non bastano, perché sono maiuscoli anche i nomi di città o di monete.

Perché ci interessa:
- **memorizzare e indicizzare**: per ritrovare ciò che si sa di una persona si può usare una tabella **hash** sul nome proprio; un testo che contiene quel nome deve essere raggiungibile tramite la funzione hash. Prima però bisogna leggere, segmentare, estrarre le entità e poi indicizzarle. L'indicizzazione trova velocemente il *bucket* giusto con il calcolo di una funzione: cercare un file per parola senza indice è lento, e con 50 milioni di articoli di giornale non si può aspettare;
- fare **mining**: da un grande dataset, come da una miniera, si estraggono le gemme separandole dal rumore. Per apprendere serve prima la rappresentazione del **significato** dei dati, e su quella si apprende (ad esempio che *Vittorio* è un nome molto usato in italiano);
- **preservare le competenze**: se le conoscenze degli esperti sono legate a una rappresentazione semantica dei dati e digitalizzate, restano usabili quando l'esperto lascia l'organizzazione. In medicina, la rappresentazione delle decisioni diagnostiche di un medico che va in pensione conserva la sua esperienza per i medici più giovani;
- **imparare a decidere**: per la telecamera che riconosce i ladri, basta un dataset di situazioni precedenti che gli esperti hanno annotato come presenza di ladri, per addestrare la funzione $f$. L'esperienza si trasforma in un **modello** $M$ che, dato l'input, calcola $f$: il modello non è il contesto, è la competenza stessa.
### Dalle rappresentazioni logiche a quelle probabilistiche
#### Immagini come formule booleane
Finora si è rappresentata la conoscenza in logica. Un'immagine in bianco e nero di $1024\times1024$ pixel si può vedere con una variabile booleana $\mathit{bp}_i$ per pixel (0 spento, nero; 1 acceso, bianco), e l'immagine è la **congiunzione** $\bigwedge_{i=1}^{1024\cdot1024}$ dei valori delle variabili: ogni immagine è una **formula**. Regge dal punto di vista logico, ma dice poco, perché non c'è alcuna relazione tra l'indice $i$ e la posizione degli occhi rispetto al naso in un viso, o i colori in un tramonto: è una rappresentazione troppo banale. Si può comunque misurare quanto due immagini sono **simili** con una sorta di AND logico tra i due vettori (contando i pixel accesi in entrambe, ma anche quelli spenti in entrambe). Per ragionare su confini o forme converrebbe aggregare le variabili in **oggetti**, ad esempio righe di pixel o colori.
#### Testi: *bag of words*
La controparte per i testi è una rappresentazione ibrida, a metà tra logica e numerica. Si fissa un **dizionario** e si associa una variabile booleana $w_i$ a ogni parola del dizionario.

> [!example] *Il cane dorme*
> Con un dizionario di 5 parole (*il*, *cane*, *dorme*, poi ad esempio *e*, *gatto*), il documento $D$ = "il cane dorme" diventa il vettore $(1,1,1,0,0)$, cioè la formula $\mathit{il}\land\mathit{cane}\land\mathit{dorme}$: la congiunzione della presenza delle parole. È la rappresentazione *bag of words*.

La **sequenza** non è rappresentata: *il cane dorme*, *dorme il cane* e *il dorme cane* hanno lo stesso vettore. A una domanda di uno studente il docente risponde che non serve a dire se una frase è grammaticale, ma a concentrarsi sul **significato**, banalizzandolo: se si cerca una pagina su *Fedez* e *Fedez* è nel dizionario e nel documento, il documento ha una semantica legata a Fedez. Negazione e altri fenomeni complicano le cose, ma come livello minimo funziona.

Se una parola compare due volte, come in $D_2$ = "il cane dorme dorme" (un rafforzativo, come "pioveva fitto fitto"), il vettore booleano non cambia: le parole sono le stesse di $D$, e $D$ e $D_2$ non si distinguono. Si usa allora una rappresentazione **posizionale**: per ogni posizione del documento si scrive l'indice nel dizionario della parola che la occupa. Per $D_2$: posizione 1 → parola 1 (*il*), posizione 2 → parola 2 (*cane*), posizioni 3 e 4 → parola 3 (*dorme*). Algebricamente non è più un insieme ma un **multinsieme** $\{1,2,3,3\}$, una *bag* ("borsa") in cui la parola numero 3 è messa due volte: per questo si chiama *bag of words*. Così due documenti con le stesse parole restano distinti.
#### Distribuzioni di probabilità
Contando le occorrenze si può dire che *dorme* è due volte più frequente di *il* e *cane*, e si passa a punteggi **probabilistici**: il documento diventa una **distribuzione di probabilità** sulle parole del vocabolario, $(P_D(w_1),\dots,P_D(w_k))$.

> [!example] La distribuzione di $D_2$
> Per "il cane dorme dorme": $P(\mathit{il}) = 0{,}25$, $P(\mathit{cane}) = 0{,}25$, $P(\mathit{dorme}) = 0{,}5$, e 0 per tutte le altre parole del dizionario, qualunque sia la sua dimensione.

Confrontare due documenti significa confrontare due distribuzioni: due documenti significano la stessa cosa se le distribuzioni sono **simili**, e stimare le differenze tra distribuzioni dà punteggi di **similarità**; distribuzioni molto diverse descrivono fenomeni diversi. Come stimare queste probabilità non lo si è ancora visto (con molti documenti si può decidere di dare a priori più fiducia ad alcune parole, ad esempio perché *il* e *cane* sono meno informative), ma la rappresentazione può ospitare punteggi di natura probabilistica, e date due istanze si può applicare una **metrica di similarità** alle loro distribuzioni.

Riassunto del percorso, come lo fa il docente:
1. rappresentazione **simbolica**: le parole compaiono o no, e il documento è una formula congiuntiva;
2. rappresentazione **posizionale**: si distinguono le posizioni delle parole, una dopo l'altra;
3. **multinsieme**: alcune parole ricorrono più spesso;
4. **probabilità** che un token del documento sia una certa parola.

> [!example] Rilevanza con il prodotto scalare
> Uno studente chiede se questa rappresentazione serva più a classificare il tipo di documento che a capirne il significato. Il docente mostra che serve anche alla rilevanza: la query $Q$ = "cane" è $(0,1,0,0,0)$, il documento è $(1,1,1,0,0)$, e si può dire che $D$ è **rilevante** per $Q$ se il prodotto scalare $Q\cdot D$ supera una certa soglia. Con le probabilità al posto degli 1 il discorso è lo stesso.
#### Cosa significa comprendere
Lo studente obietta che due documenti con la stessa distribuzione possono avere le parole in ordine diverso e significati diversi. Il docente chiede di mettersi d'accordo su cosa significhi "significare": dal punto di vista logico, finora, significare vuol dire avere una formula, una teoria; la probabilità si può vedere come una formula logica con una **pesatura probabilistica**. Si comprende allora a un certo **livello di probabilità**, che misura la qualità, la fedeltà della comprensione: tra il comprendere discreto (si capisce o no) e il non capire nulla ci sono **molti gradi**. La probabilità misura quanto bene si decide assumendo un'ipotesi, ad esempio la rilevanza.

> [!quote] Il criterio del docente
> Le rappresentazioni interne consentono alle macchine di prendere **decisioni**. Se le loro decisioni sono **indistinguibili** da quelle degli esperti (la macchina individua un tumore in un'immagine del cervello esattamente come avrebbe fatto il radiologo o l'oncologo), è irrilevante che la macchina usi una rappresentazione probabilistica e che nel cervello dell'oncologo ci sia altro. In termini di IA interessa **automatizzare la decisione razionale**.

Il riferimento è a un test alla Turing: se su cento domande la macchina risponde bene come le persone, chi la interroga da fuori non sa distinguere la macchina dall'uomo.

> [!info] Digressione: coscienza e stati interni
> Il docente accenna al dibattito sulla coscienza ("non so nemmeno cosa sia"; spesso le persone decidono in modo irrazionale). Una macchina che parla in modo comprensibile ha stati interni, come gli stati di un algoritmo di ricerca, così complessi e organizzati su rappresentazioni numeriche che, guardando solo agli esiti, non si può dire che non si comporti in modo razionale: è un'intelligenza diversa, non umana. Ma anche nel nostro cervello gli stati sono attivazioni di neuroni: le sue lezioni non vengono da un database di lezioni passate, ma da un **generatore**, e se si ammalasse non potrebbe più farle.

Morale: il docente ha spinto a ragionare in logica, ma quella logica avrà una controparte **probabilistica** (come distribuiamo le probabilità su certe attivazioni). Un ingegnere dell'IA progetta rappresentazioni di natura logica e poi le manipola in modo **numerico**.

> [!quote] Perché l'apprendimento automatico
> Si introduce l'apprendimento automatico **quando mancano le regole** da scrivere nel software: le si apprende come esito della distribuzione di probabilità che un sistema deve assumere per procedere *come se* avesse delle regole e le usasse in modo consistente, cioè per fare passi di inferenza che preservano la verità.

Un altro studente chiede se $A\land\lnot B$ e $\lnot A\land B$ non finiscano per avere la stessa rappresentazione probabilistica. Il docente risponde che in logica sono rappresentazioni diverse, e anche in probabilità dipende da come si stipulano le probabilità: nessuno obbliga a stimare solo $P(A)$ e $P(B)$, si può stimare anche $P(A\land B)$, e la rappresentazione può avere più parti. Si è passati dalla logica alla **pesatura**: da una rappresentazione di origine logica a una logica pesata, su cui prendere decisioni. Ad esempio la rilevanza $\mathit{rel}(Q,D)$ è una forma funzionale della rappresentazione vettoriale della query e di quella, vettoriale o probabilistica, del documento.
### Modelli del linguaggio
Ci si può chiedere qual è la **probabilità di un documento**, che non è solo la probabilità delle sue parole: un documento è fatto dalla prima parola, poi dalla seconda dopo la prima, poi dalla terza dopo le prime due. Si vuole la rappresentazione probabilistica di *il cane dorme* rispetto al **modello della lingua italiana** (IT), tenendo conto della sequenza: ascoltando, si va da sinistra a destra. Leggere la frase è scoprire un **evento stocastico**: tra tutte le frasi che poteva scrivere, qualcuno ha scelto proprio questa.

1. **Parole indipendenti**: chi scrive sceglie *il* in posizione 1, poi *cane*, poi *dorme*, ognuna con la sua frequenza nella lingua italiana, come estrarre palline da una cesta che contiene tutte le parole dell'italiano:

$$P(\text{il cane dorme}) = P(\mathit{il})\,P(\mathit{cane})\,P(\mathit{dorme})$$

Non va bene, perché *il dorme cane* avrebbe la stessa probabilità: vogliamo che la sequenza rispetti anche la grammatica.
2. **Probabilità condizionate**: la seconda scelta si condiziona alla prima, perché è solo dopo aver scelto *il* che si sceglie la seconda parola:

$$P(\text{il cane dorme}) = P(\mathit{il})\,P(\mathit{cane}\mid\mathit{il})\,P(\mathit{dorme}\mid\mathit{il\ cane})$$

Questo comincia a dar conto della **sintassi**: dopo *il* la probabilità di *cagna* o *gatta* è zero per l'accordo di genere tra articolo e nome, è alta per nomi maschili singolari (*cane*, *gatto*) ed è bassa per i verbi (non si dice *il mangia*).

Per una frase di 40 parole, la quarantesima richiede la probabilità di una parola date le 39 precedenti: il numero di probabilità che servono è **enorme**, e questo dice quanto sia complesso nel nostro cervello generare le parole. È il fenomeno del **language modeling** di cui si parla oggi nell'IA generativa: il sistema predice stocasticamente la **parola successiva**. Quando scriviamo un **prompt** scriviamo il contesto, le informazioni di input da cui il sistema continua generando le parole successive. Se una parola è un nodo di un grafo, queste probabilità dovrebbero stare da qualche parte nella sua conoscenza (quante volte *il* comincia una frase, che *cane* sta a destra di *il*, ...).

> [!quote] Ipotesi di Markov
> Nei sistemi degli anni '90 (e, secondo il docente, anche negli attuali) si fa un'ipotesi semplificativa: a un certo punto si **taglia la storia** ricordata. Si assume che il processo non abbia bisogno di tutta la storia (*memoryless*), e la previsione dipende da un contesto di ampiezza limitata. Sono i modelli **markoviani**: ricordando solo le due parole precedenti, sulla frase scorre una finestra di tre parole, e quando si aggiunge la successiva si dimentica la più vecchia.

Con un modello di ordine 2 (nostra aggiunta, per esplicitare): $P(w_1\dots w_n)\approx\prod_i P(w_i\mid w_{i-2},w_{i-1})$.

Queste tecniche danno distribuzioni di probabilità interessanti sia per i documenti sia per le query: è l'**information retrieval probabilistico**, in cui si parte da una descrizione probabilistica di documenti e query e si stima quanto un ordinamento ($D_1$ prima di $D_2$) sia probabilmente giusto. La probabilità è sia origine dell'informazione sia strumento di **inferenza statistica**.
#### Dalla parola successiva alla classificazione
Uno studente chiede se il meccanismo serva anche per le previsioni. Il docente anticipa un esempio: si scrive un prompt come "il sentiment di questo tweet: «...magico...» è" e si chiede a una macchina addestrata a predire le **continuazioni** di scegliere tra varie continuazioni possibili, tra cui *positivo* e *negativo*. Le parole hanno un **colore emotivo** (*dark*, *obscure* da una parte, *magico* dall'altra): con *magico* è probabile che si parli di qualcosa che entusiasma, e la continuazione più probabile è *positivo*, che è quello che facciamo noi. Così un compito di previsione della parola successiva diventa la risposta a una domanda: il prompt contiene la definizione della domanda e il testo di input (che si può cambiare, ad esempio con "maledetto"), e la continuazione diventa una decisione di **inferenza su una categoria** che, in fondo, numerica non è: l'emotività delle persone.

Tornando alla lezione precedente e ai **grafi della conoscenza**: le entità (ad esempio due persone) e le loro proprietà si possono rappresentare con **vettori**. Le posizioni in questo spazio "neurale" saranno date dall'apprendimento sui testi (si impara a distinguere positivo e negativo dai contesti d'uso), perché le parole hanno significato non a priori, per decisione di un linguista o di un teorico, ma per il **modo in cui le persone le usano**: la similarità tra frasi nasce dall'uso delle parole nei testi.
### Prossimi passi
Si introducono gli **algoritmi di apprendimento** e si mette insieme il modo in cui queste rappresentazioni si apprendono dal loro uso; la lezione di oggi è "un assaggio di NLP", che nel corso si fa solo con qualche seminario ed esempio. Il docente aspetta le soluzioni degli esercizi in Prolog (WordNet, Wumpus) per discuterle, e sull'esercizio WordNet vuole vedere nelle soluzioni il predicato che raggruppa gli antenati.

> [!warning] Da verificare
> In chiusura il docente dice qualcosa come "trovate una lezione per domande, se volete": la frase è troppo rumorosa per capire se si tratti di un ricevimento o di una lezione dedicata alle domande.

> [!question] Domanda tipica d'esame
> Perché i dati non strutturati richiedono l'apprendimento automatico? Descrivi le rappresentazioni di un testo dalla *bag of words* booleana alla distribuzione di probabilità, e come si definisce la rilevanza di un documento per una query. Cos'è un modello del linguaggio e cosa dice l'ipotesi di Markov?
>
> *Traccia:* nei dati strutturati il significato è fissato a priori dallo schema, nei testi e nelle immagini il formato è indipendente dal significato (il disegno PC o cappa). Vettore booleano sul dizionario (formula congiuntiva, senza ordine), rappresentazione posizionale e multinsieme (*il cane dorme dorme* → $\{1,2,3,3\}$), probabilità (0,25; 0,25; 0,5). Rilevanza: $Q\cdot D$ sopra una soglia, o similarità tra distribuzioni. Modello del linguaggio: $P(w_1)\,P(w_2\mid w_1)\cdots$, con la storia troncata a $k$ parole (Markov); la predizione della parola successiva, guidata da un prompt, può diventare una classificazione (sentiment).
## Apprendimento induttivo e spazio delle ipotesi
Lezione 18 (02/12/2026): si entra nell'**apprendimento automatico** (*machine learning*), cioè l'apprendimento induttivo da esempi. Si vede dove sta l'apprendimento nel ciclo di vita di un agente (lo schema con l'elemento critico), la definizione di programma che apprende dall'esperienza (esperienza, task, misura di prestazione), la funzione obiettivo $f$ e l'**ipotesi** $h$ scelta in una famiglia parametrica, gli esempi di addestramento, classificazione e regressione, la retta di regressione con i minimi quadrati, il compromesso tra interpolazione perfetta e generalizzazione (il **rasoio di Ockham**) e la stima delle prestazioni su un **test set** (AIMA cap. 19, *Learning from Examples*).

> [!warning] Slide da integrare
> Per il machine learning non abbiamo slide: la nota è ricavata dalla sola registrazione (whisper, molto rumorosa). Il docente proiettava delle slide (cita "guardate che c'è scritto qua", figure con punti, rette e polinomi, i dataset dell'Università di Torino), che andranno confrontate quando saranno disponibili. I nomi tecnici sono stati controllati su AIMA (4ª ed., cap. 19) e le aggiunte da lì sono segnate "(nostra aggiunta)".

> [!warning] Da verificare: la consegna di stasera
> All'inizio il docente ricorda che **oggi a mezzanotte** scade una consegna sul canale (Teams) del corso, e raccomanda di consegnare prima possibile. La frase è quasi incomprensibile nella trascrizione: con ogni probabilità si tratta della prova generale svolta in aula (vedi la [lezione 13](06%20-%20Ontologie%20e%20reti%20semantiche.md#Prossimi%20passi)) o dell'esercizio discusso il 30/11, ma va controllato sul canale.
### Piano della parte sull'apprendimento
L'apprendimento di cui si parla è l'apprendimento **automatico per esempi**, o **induttivo**. Si chiede che tipo di algoritmi coinvolge e dove nasce la sua **complessità**.

> [!quote] Machine learning
> Lo sviluppo di **macchine ad apprendimento automatico** (*learning machines*), cioè macchine o modelli che risolvono problemi. **Apprendere** significa **selezionare** modelli migliori da uno spazio di modelli: la selezione del modello (*model selection*) è il processo dell'apprendimento.

Come primo esempio di *model selection* si vedrà l'apprendimento degli **alberi di decisione**, e si introdurrà la nozione di **prestazione** (come misurare quanto è buono un modello appreso).
### L'apprendimento nel ciclo di vita dell'agente
Riprendendo lo schema dell'agente: i sensori danno la **percezione**, c'è una parte di **cognizione** (deduzioni e inferenze) e le azioni possono essere:
- **pianificare** ed eseguire un task (come con A\*);
- **decidere** (*decision making*): ad esempio decidere se in un'immagine c'è o non c'è un tessuto tumorale;
- **prevedere** (*forecasting*): decisioni sul futuro, ad esempio predire la malattia (o la non malattia) di un paziente; spesso la predizione è un problema di **regressione**, perché si deve stimare un valore numerico, come un rischio;
- **classificare**: riconoscere a quale tra diverse categorie appartiene ciò che si percepisce. È una forma di decisione, perché ci sono $N$ alternative e se ne sceglie una;
- **riconoscere forme** (*pattern recognition*), tipico per le immagini e i segnali.

Finora l'agente doveva rappresentarsi bene le percezioni e i **mondi possibili**: la base di conoscenza descrive anche l'ambiente non ancora percepito, e le azioni discendono da un **motore inferenziale** che lavora sulla base di conoscenza. Più il compito è complesso, più la conoscenza richiesta è complessa.

L'**apprendimento** è una porzione speciale della cognizione: la capacità di prendere ciò che è stato osservato e
- **generalizzarlo**: da $n$ casi particolari si ricava una regola universale, da usare ogni volta che in futuro si incontrerà una situazione simile (come in LRTA\*, che ricorda ciò che ha imparato visitando le celle);
- **ottimizzare**: ad esempio scoprire che una scorciatoia conviene, e migliorare i percorsi successivi;
- **interpolare**: per analogia con i casi del passato, trovare una soluzione intermedia tra casi diversi.

Tutte partono dall'**esperienza** memorizzata, cioè fatti del passato registrati (come fatti Prolog in una base di dati): generalizzarli permette di trattare il futuro in modo più facile, efficiente e con buone prestazioni.

> [!example] Dove sta l'apprendimento di Google
> Google percepisce le query, decide quali candidati recuperare e pubblica un elenco ordinato, di continuo. L'apprendimento sta nel ciclo percezione dell'esperienza → cognizione → generalizzazione di un modello → applicazione del modello, che **sostituisce** quello che prendeva le decisioni. È un ciclo "a caldo": Google aggiusta pesi e modelli mentre lo usiamo, senza che ce ne accorgiamo, e più esperienza accumula più le decisioni verso gli utenti diventano utili.

#### Lo schema dell'agente che apprende
Nello schema dell'agente che apprende:
- la parte che agisce (l'**elemento esecutivo**, *performance element* in AIMA, nostra aggiunta per il nome) usa conoscenza ed esperienza per scegliere le azioni;
- la sua percezione è inviata anche a un **elemento critico** (*critic*), che giudica secondo un criterio di prestazione;
- l'**elemento di apprendimento** (*learning element*) decide di cambiare alcune delle azioni o delle conoscenze con cui l'agente si comportava, in modo da migliorare rispetto alla prestazione precedente secondo il critico: se un'azione era sbagliata la scoraggia, se il critico la accetta ne aumenta la probabilità di essere scelta in futuro;
- il learning element può anche costruire **problemi sintetici** (simulati), quando non sa discriminare bene se il sistema ha fatto bene o male, per decidere meglio i cambiamenti (in AIMA è il **generatore di problemi**, *problem generator*; nostra aggiunta per il nome).

La conoscenza viene esposta a "pacchi di esperienza". In Google le interazioni (i log delle nostre risposte) vengono memorizzate, e il **critico siamo noi**: se l'utente non clicca su un link, la risposta era inutile. Per questo si dice che siamo noi ad addestrare Google; lo stesso vale per i chatbot come ChatGPT.

Un compito del learning element è anche decidere **quando smettere di apprendere**: si fanno prove con le risposte dell'agente e, se la conoscenza è buona, si trasferiscono i cambiamenti. I *learning goal* possono essere: continuare ad accumulare dati, trovare un modello migliore su tutti i dati, oppure smettere di apprendere e trasferire i cambiamenti.

> [!info] Domande dagli studenti
> - *È un auto-addestramento?* Non proprio: c'è qualcosa di esterno che stabilisce il criterio, l'ambiente. Se l'agente si schianta sul muro, ha deciso male e il critico lo dice.
> - *La generazione di problemi lo fa l'agente stesso?* Dipende dagli scenari: il critico e i criteri possono essere dentro l'agente o fuori, stabiliti da un ingegnere della conoscenza o forniti solo come feedback. Nel *reinforcement learning* usato per ChatGPT il sistema ha un **modello di quanto la risposta piacerà all'utente**: genera un problema, interroga la propria parte operativa, stima se la risposta sarà accettabile e, quando lo è, smette di riaddestrare e va in produzione (*delivery*), passando dal laboratorio alla produzione.
### Apprendere dall'esperienza
Per le persone apprendere è un **processo** (seguire le lezioni, studiare, esercitarsi, sostenere l'esame), non un'azione puntuale. Applicato ai calcolatori è singolare: un programma rilasciato è fisso, quindi serve un **altro programma** che lo addestri.

> [!quote] Programma che apprende dall'esperienza
> Un programma apprende dall'**esperienza** $E$, rispetto a un **task** $T$ e a una **misura di prestazione** $P$, se una sua variante, applicata al task, ottiene secondo $P$ una prestazione migliore dopo l'esperienza. L'apprendimento è un programma che prende un altro programma e l'esperienza, propone modifiche e lo fa diventare "altro da sé".
>
> (Nostra aggiunta: è la definizione di Tom Mitchell, 1997; a lezione il nome non è stato detto.)

Lo permettono le **macchine di von Neumann**: istruzioni e dati stanno nella stessa memoria, quindi un programma può riscrivere il proprio codice, cosa che una caffettiera non può fare.

Esempi di esperienza $E$:
- il ricordo di tutte le mosse di una partita a scacchi;
- per un veicolo autonomo, la segnalazione di incidenti e momenti di rischio, o "in quella curva sono andato troppo veloce, perché ho avuto la percezione di perdere il controllo";
- esperienze **positive** (l'utente mi ha ringraziato, sono arrivato in tempo) e **negative**, cioè gli errori.

Gli esempi **negativi** sono molto importanti: secondo il docente è uno dei motivi per cui essere bocciati all'esame è salutare, perché se so quanto ho fatto male ho molte informazioni per fare meglio; senza feedback non saprò mai se il mio metodo di studio funziona, sto "navigando a vista".

> [!example] Task e prestazione per Google
> Il task di Google è dare le pagine che l'utente giudica migliori, idealmente cliccando la prima tra i **10 hit** di pagina 1, senza andare alle pagine successive (il *time to information*). La misura di prestazione $P$ è che l'utente scelga i miei risultati; se va a pagina 2 o 3, il ranking non era adeguato.

Progettare un sistema che apprende (Google, l'auto a guida autonoma, un programma che gioca a scacchi o che legge l'italiano) significa:
1. **scegliere e rappresentare l'esperienza**: come per le basi di dati si progettano le strutture dei record, serve un modello di ciò che si considera esperienza utile all'addestramento (le mosse migliori di una partita, oppure tutte le mosse di una partita vinta come esempio positivo e di una persa come esempio negativo); l'esperienza non arriva già pronta dalla natura, i sensori danno misure che vanno collegate al resto;
2. **scegliere il task**, cioè la decisione per cui si vuole apprendere: vincere a scacchi, avere la pagina giusta tra i primi 10 hit, oppure la **sentiment analysis**;
3. **scegliere la rappresentazione della funzione** da apprendere (vedi sotto), che per il docente è la sua "ossessione": il corso si è occupato di rappresentazione (il labirinto, le proposizioni, i predicati, i grafi della conoscenza).

> [!example] Sentiment analysis
> Leggere i post di Instagram e dire se chi scrive è **contro** o **a favore** della persona o della cosa di cui parla: "ho visto un film bellissimo, Biancaneve" contro "l'ultima versione dell'Odissea di Nolan fa schifo". Interessa per scopi commerciali e per profilare le persone (a chi non è piaciuta l'Odissea non mostrerò quella pubblicità). Non è facile: ci sono più lingue e c'è l'**ironia**.
### Funzione obiettivo e ipotesi
Una funzione è un oggetto con un **dominio** e un **codominio**. Se decido che la mia funzione di decisione va dai reali non negativi a due classi,

$$f:\mathbb{R}_{\ge 0}\to\{C_1, C_2\},$$

l'input è uno scalare e l'uscita non è un'ordinata ma una delle due classi. Scegliere che $f$ sia fatta "a tratti" significa dire quali intervalli della retta sono caratteristici di $C_1$ e quali di $C_2$:

$$h(x)=\begin{cases} C_1 & x\in[x_{1,1},x_{1,2}]\\ C_2 & x\in[x_{2,1},x_{2,2}]\end{cases}$$

I quattro numeri $x_{1,1},x_{1,2},x_{2,1},x_{2,2}$ (estremi inferiore e superiore degli intervalli) **non si conoscono**: la funzione è definita a tratti proprio perché non si sa dove stanno le classi ("ho le immagini del radiologo e non so dove stanno i tumori"). L'input scalare in realtà può essere un vettore che descrive un'intera immagine: **ogni punto rappresenta un caso**.

> [!quote] Funzione obiettivo e ipotesi
> - $f$ è la **funzione obiettivo** (*target*): la legge universale che si vorrebbe apprendere, ad esempio la diagnosi perfetta. Non la conosciamo, e non sappiamo nemmeno se ne esiste una.
> - $h$ è l'**ipotesi**: la funzione di decisione che si costruisce come **surrogato** di $f$, ed è quella che verrà data all'agente.

Perché $h$ e non $f$? (Uno studente propone "euristica": il docente dice che ci sta bene, ma $h$ sta per **ipotesi**.) $f$ esiste solo nella mente di chi ha idealizzato i due intervalli. Due medici diversi spesso non danno la stessa diagnosi: hanno a disposizione analisi, imaging e anamnesi, cioè una rappresentazione **parzialmente osservabile** del problema (dentro gli organi e a livello molecolare il medico non va), e ognuno ha la sua $f$. Infatti i medici non si addestrano dicendo loro cosa decidere, ma insegnando anatomia, fisiologia e prassi; poi applicano caso per caso. Anche Google non dà "la" pagina, ma un **ranking** di alternative, le ipotesi utili, perché la stessa query di due parole può voler dire cose diverse per persone diverse.

L'apprendimento lavora quindi con una **famiglia di ipotesi**: si parte da una $h$ iniziale all'inizio dell'addestramento e la si aggiusta fino all'ultima versione, la migliore che non si riesce più a migliorare, cioè la migliore approssimazione $h$ finale di $f$. Il passaggio dalla $h$ iniziale alla $h$ finale è un **algoritmo di apprendimento**; le reti neurali sono una delle tante famiglie di algoritmi di apprendimento.

(Nostra aggiunta: in AIMA l'insieme delle ipotesi considerate è lo **spazio delle ipotesi** $\mathcal{H}$, e l'apprendimento è una ricerca in $\mathcal{H}$ di una $h$ che approssimi $f$.)
#### Rappresentare la funzione
La rappresentazione di $h$ conta: lavorare in $\mathbb{R}$ o in $\mathbb{R}^n$, e scegliere il codominio. $h$ può essere:
- una **formula logica**, cioè un programma simbolico e discreto fatto di if-then;
- una **funzione numerica**, come una rete neurale che produce numeri poi mappati nelle decisioni: se il valore calcolato sta in una fascia vicina a un certo valore (arbitrario) dico $C_1$, in un'altra dico $C_2$, e in mezzo posso decidere di non rispondere perché sono troppo tra le due classi.

Scegliere la rappresentazione significa scegliere **dominio** (la rappresentazione dell'agente e delle sue percezioni), la natura numerica del task e il **codominio** di $h$, cioè come si mappano i valori numerici nelle decisioni discrete $C_1, C_2$.

> [!example] Le classi dipendono dal task
> Le classi sono le decisioni del sistema: "vado al cinema / non ci vado" guardando il tempo fuori; un post **positivo**, **negativo** o **neutro** (chi annuncia "domani c'è la festa della birra" non esprime un parere, anche se vuole vendere la festa; "il festival della birra è l'evento più noioso" è invece un parere negativo). L'antispam sembra booleano (spam sì/no), ma può essere ternario: sì, no, e "consegna ma con un warning" da attenzionare. Il docente cita gli antispam aggressivi che gli fanno perdere mail degli studenti.

> [!info] Ogni programma è una funzione
> A uno studente che chiede se si parla del ragionamento dell'agente o di un filtro: è la stessa cosa, matematicamente ogni decisione è una funzione e ogni programma mappa un dominio $D$ in un codominio $A$. Una query SQL va da una base di dati a una relazione di uscita (un insieme di tuple con il suo schema), calcolata con l'algebra relazionale. Anche qui si può apprendere: per approssimare la risposta, invece di calcolare gli indici (costoso), si può usare una grande **tabella hash** parametrica (quanti bucket, quale funzione): apprendere significa scegliere la funzione hash che realizza meglio il look-up, cioè **migliorare la velocità** a scapito di un po' di precisione, come è successo con NoSQL (si rinuncia a dei vincoli per andare più veloci).

> [!example] La $h$ dei modelli linguistici
> Per ChatGPT lo stato è il testo, e il task è **produrre la parola successiva**, fino a un punto. All'inizio i transformer che facevano *language modeling* si usavano per far rispondere con una classe ("di che categoria è questo?" → "positivo"); erano così bravi che si è cominciato a istruirli su task più complicati. La $h$ resta la stessa (predire la parola successiva), ma con essa si risolvono molti task diversi (classificazioni, espressioni, motivazioni): è il potere dell'**IA generativa**.

> [!info] Addestramento e uso
> Ci sono due fasi: quella in cui si **apprende** (si calcola $h$, si sbaglia e si aggiusta, come quando si studia a casa) e quella in cui il sistema è **in funzione**. Una rete in produzione non dirà mai di aver sbagliato: per lei quella è la decisione su cui è stata addestrata, il meglio che può dare. O la si riporta in laboratorio e la si riaddestra con più dati, o la si usa così com'è mettendoci intorno una "guardia". A uno studente che propone di registrare gli errori in un database: un log degli errori non cambia il comportamento del sistema (a meno di consultarlo dopo ogni calcolo di $h$); noi cambiamo perché **interiorizziamo** gli errori, cioè si passa da $h_i$ a $h_{i+1}$ durante l'addestramento. Memorizzare gli errori non funziona: con 15 classi dovrei ricordare 14 risposte sbagliate per input, gli input futuri sono solo vicini a quelli visti, e l'ambiente cambia (la stessa query su "Roberto Basili" fra due anni, su un web diverso, avrà un'altra risposta, che non poteva essere registrata in passato). Serve una **legge** che generalizzi.
#### Parametri ed esempi di addestramento
La $h$ a intervalli è **parametrica**: dipende dall'input $x$ e da una quaterna di parametri

$$Q=(x_{1,1},x_{1,2},x_{2,1},x_{2,2}).$$

Cambiando $Q$ si spostano gli intervalli e si ottiene una famiglia di funzioni $h_Q, h_{Q'},\dots$

> [!quote] Apprendere
> Apprendere significa **manipolare i valori dei parametri** in modo da rendere la funzione scelta più adeguata rispetto a ciò che sappiamo, cioè all'esperienza.

L'**esperienza** è un insieme di coppie $(x_i, c_i)$: il punto $x_i$ aveva la classe $c_i$. Con abbastanza coppie (ad esempio 10 000) si ha una descrizione matematica non della funzione, ma di come si distinguono i punti: nello spazio delle rappresentazioni i punti di $C_1$ (cerchietti) e quelli di $C_2$ (crocette) dovrebbero raggrupparsi separatamente. L'esperienza $E$ è una distribuzione di **punti marcati** (etichettati). Esempi: per Google, data una query, la pagina 1 è positiva, la 2 negativa e così via; per un'immagine radiologica, $C_1$ se c'è un tumore e $C_2$ se non c'è.

Dai punti si ricavano i quattro parametri: ad esempio $x_{1,1}$ è la $x$ minima dei punti di $C_1$ e $x_{1,2}$ la massima; oppure si prende un intervallo un po' più ampio, riservandosi un **margine** ("vicino a questi punti c'erano queste cose"), e questo è **generalizzare**. La rappresentazione è importante perché **la rappresentazione è la geometria**: lo spazio scelto deve rendere vicine le cose analoghe (classificate allo stesso modo) e lontane quelle diverse, e da questa lontananza viene la separazione.

> [!quote] Apprendimento supervisionato da esempi
> - Un **esempio** è una coppia $(x, f(x))$: $x$ rappresentato come si è deciso e il valore di $f$ su quell'$x$, noto perché qualcuno ha già preso la decisione (esempi "già risolti").
> - Il problema: dato un insieme di esempi (**training set**), trovare una funzione $h$, un'**ipotesi** in un insieme di funzioni possibili, tale che $h$ sia **buona**, cioè che usare $h$ o $f$ non sia distinguibile, come nel test di Turing.
>
> Si chiama apprendimento **supervisionato** perché le decisioni sono fornite. Chi fornisce gli esempi? Gli esperti (un medico), oppure gli utenti stessi, con ogni click.

È un procedimento **euristico**: non c'è un modello, quindi lo si approssima. Sul training set si stima quante volte le varie $h$ costruite **sbagliano**: $h$ sbaglia su $x$ se $h(x)\neq f(x)$, e lo si può verificare perché la risposta è nota.

Come rappresentare dominio e codominio dipende dalla **conoscenza a priori** (*prior knowledge*): per questo si sono fatte logica e rappresentazione della conoscenza, per rappresentare il problema dal punto di vista logico-concettuale (Google usa anche il knowledge graph nel ranking). Gli esempi a volte li prepara un esperto, a volte arrivano dal **contesto operativo**: un motore di ricerca accumula da anni i log degli utenti, e con tanti utenti l'addestramento è "gratis".
### Classificazione e regressione
> [!quote] Classificazione e regressione
> Se il codominio di $h$ è un insieme finito di classi ($C_1, C_2,\dots$) il task è di **classificazione**; se è $\mathbb{R}$, un'uscita nel continuo, è di **regressione**, cioè si approssima il valore della funzione.

> [!example] La mossa migliore nel labirinto
> Per scegliere l'azione nel labirinto serve un'euristica; non ce l'abbiamo, ma partiamo da una $h$ a caso e accumuliamo esempi. La funzione obiettivo è la **mossa migliore**: con quattro mosse (nord, sud, est, ovest) è una **classificazione**; stimare una distanza sarebbe invece una regressione. Una coppia è $(x, f(x))$ con $x$ la descrizione dello **stato** (ciò che l'agente cattura con la percezione) e $f(x)$ la mossa appropriata. In $x$ deve esserci anche il **goal**, perché l'agente non si muove solo in base a dove sta ma anche a dove deve andare: la formalizzazione dello stato del vostro progetto della prova scritta dovrebbe essere proprio una rappresentazione di $x$. $h$ diventa una funzione di classificazione della mossa migliore, da trovare dato il training set.

> [!example] Sentiment analysis come classificazione
> Gli esempi sono tweet o post già analizzati, descritti dalle parole, dalla data e da ciò che si ritiene utile; $f$ è la classe (positiva, negativa, neutra). Si notano regolarità: certe parolacce vanno con il negativo, altre espressioni con il positivo, mentre "oh my god" resta ambigua (ci si stupisce del bene e del male). $h$ è funzione delle parole: come nell'esempio "il cane dorme" della lezione precedente, i testi si mettono in uno **spazio vettoriale**, che è il dominio, e lì si addestra $h$.
>
> Il docente mostra il lavoro di colleghi dell'**Università di Torino** che, nel periodo del Covid e prima che Twitter si chiudesse, hanno raccolto il Twitter italiano e tracciato nel tempo la densità di tweet negativi e positivi su un fenomeno, per seguire l'andamento delle opinioni delle comunità. I dataset usati vengono da più fonti: un corpus sul **linguaggio d'odio** in rete in Italia, classificato per tipi (misoginia, razzismo, ...) e un dataset sull'**ironia** (nella trascrizione "Iron Pisa", forse **IronITA**). Sono dataset grandi, adatti all'addestramento.

> [!warning] Da verificare
> I nomi dei dataset e del progetto torinese sono incomprensibili nella trascrizione: vanno controllati sulle slide.
### La retta di regressione e la complessità
Molti algoritmi procedono così: ogni punto di addestramento $(x, f(x))$ descrive nello spazio l'andamento di $f$, e $h$ cerca di assomigliare a $f$, che c'è ma non si conosce, con un **fitting** di una curva sui punti.

Con $x$ scalare e $f(x)$ scalare si lavora nel piano. Come ipotesi si può prendere una **retta**:

$$h_{m,q}(x) = m\,x + q,$$

con due parametri: il **coefficiente angolare** $m$ (più cresce, più la retta sale ripida) e l'**intercetta** $q$. (La forma $y=mx+q$ non rappresenta le rette verticali; con la forma generale i parametri sono tre.) Siamo nella stessa situazione della quaterna degli intervalli: un problema di regressione con $x\in\mathbb{R}$ e $h$ parametrica significa apprendere $m$ e $q$. Si parte da $h_0$ con valori $m_0, q_0$ e, man mano che arriva l'esperienza, si cambia l'inclinazione in modo da **minimizzare le differenze** tra $h(x)$ e $f(x)$.

Gli errori sono di **sovrastima** ($h(x) > f(x)$) e di **sottostima** ($h(x) < f(x)$); siccome il segno non interessa si usa la **perdita quadratica**, cioè i **minimi quadrati**:

$$\min_{m,q}\ \sum_i \big(f(x_i) - h_{m,q}(x_i)\big)^2.$$

L'algoritmo è deterministico e dà subito la soluzione.

(Nostra aggiunta: è la **regressione lineare univariata** di AIMA, par. 19.6; minimizzando la perdita $L_2$ i pesi ottimi hanno una soluzione in forma chiusa.)

#### Polinomi di grado crescente
La retta è "stupida" se i punti non hanno un andamento rettilineo, ma nessuno obbliga a usare solo rette: una funzione **quadratica** ha qualche parametro in più e si aggiusta con lo stesso meccanismo (è un polinomio di grado più alto). Nella figura la parabola segue molto meglio i punti, con una forte sovrastima su **un solo punto**.

Quel punto potrebbe essere un **errore di osservazione**: chi ha etichettato (non il medico esperto ideale, ma uno specializzando) può sbagliare, e anche gli strumenti di misura hanno a volte dei picchi. Non è vero che durante l'apprendimento si devono spiegare tutti i punti.

Aumentando il grado del polinomio si possono fittare perfettamente i punti, con **errore quadratico medio zero**: "100%, nessun errore". Ma guardando la curva verde (semplice) e quella blu (che passa per tutti i punti), viene naturale pensare che l'andamento di $f$ sia quello verde e che il punto isolato sia un **outlier**: un caso eccezionale che non è una regola, mentre $h$ dovrebbe catturare l'**essenza** del problema. Spesso un outlier indica che lo spazio $X$ è stato scelto male e non descrive del tutto il problema.

Conta anche la **statistica** dei punti: dove stanno gli esempi e dove stanno gli errori. Se in una zona gli errori fossero tanti e gli esempi moltissimi, lì il modello dovrebbe adattarsi. Si assume **induttivamente che il futuro sia simile al passato**: con più tempo e più medici avremmo infiniti punti ovunque. C'è quindi un tema di **quanto sbaglio** e uno di **rappresentatività** di ogni esempio.

> [!example] Roma–Real Madrid e il partner ideale
> Una partita persa con il Real Madrid in cui la Roma ha giocato benissimo è un **controesempio**: classificarla come "partita persa" insegnerebbe all'allenatore a non giocare così, mentre dovrebbe far giocare la squadra proprio in quel modo. Allo stesso modo, chi si forma il prototipo del partner ideale può giudicare "la migliore del mondo" una ragazza che un amico gli fa notare non esserlo affatto. Non tutto ciò che l'esperienza ha etichettato in un certo modo va preso alla lettera.

Lo stesso in un database: ci sono record con molti campi nulli, che forse andrebbero scartati, ma non lo si può decidere prima di apprendere. Durante l'apprendimento bisogna:
- concentrarsi sulle **tendenze principali** dei dati (nella figura, monotona crescente);
- saper scegliere tra **ipotesi in competizione** $h_1$ e $h_2$ con errori diversi, preferendo quella più **semplice** (si vedrà anche una giustificazione matematica). Quella con errore nullo non è appropriata perché è **troppo complessa**: con abbastanza parametri un polinomio di grado alto passa per tutti i punti, ma non esprime il senso dei dati e rischia errori molto grandi sui **dati futuri**, che non si vedono.

#### Approssimazione, interpolazione e generalizzazione
La qualità dell'approssimazione è una proprietà **geometrica**. C'è però anche il **tempo**: al tempo $t_0$ si ha un training set $T_0$ e un'ipotesi $h_0$ che lo interpola; continuando a operare arrivano altri esempi (a $t_0+\Delta$, poi ancora), e anche una rete neurale durante l'addestramento guarda un primo insieme di esempi, poi altri, poi ricomincia dai primi. Col tempo i dati diventano così fitti in certe zone da far considerare un punto isolato statisticamente un errore. Ma gli esempi sono una **risorsa preziosa e finita**: il fitting perfetto si avrebbe solo con infiniti punti, quando la funzione "si disegna da sola".

La curva che interpola perfettamente $T_0$ fa una cattiva generalizzazione: la sua forma è una **proprietà del dataset** $T_0$, non una risposta al problema di stimare al meglio $f(x)$, che esiste ma non è completamente rappresentata da un insieme discreto di casi. Il problema non è preferire l'approssimazione all'interpolazione, ma quanto $T_0$ è rappresentativo della generalizzazione opportuna. Si vuole $h(x)\simeq f(x)$ non solo per $x\in T$, ma soprattutto sui **dati futuri**, $x\notin T$: una curva perfetta su $T_0$ può introdurre molti errori nelle zone dove non ha mai visto punti. **Approssimazione perfetta, generalizzazione sbagliata.**

(Nostra aggiunta: in AIMA questo fenomeno è l'**overfitting**, sovradattamento, e il contrario è l'*underfitting*.)
### Training set e test set
Per simulare il futuro, l'insieme degli esempi etichettati si divide in due:
- il **training set** vero e proprio, usato per l'addestramento, da cui viene $h$;
- un sottoinsieme messo da parte, il **test set**, su cui si confronta $h(x)$ con $f(x)$, che è noto perché anche questi dati sono annotati.

> [!quote] Accuratezza sul test set
>
> $$\mathit{Acc}(h) = \frac{\big|\{x\in T_{test} : h(x)=f(x)\}\big|}{|T_{test}|}$$
>
> È la qualità di $h$ misurata **fuori** dai dati su cui si è addestrata; $h$ va bene se questa percentuale si avvicina a 1, cioè se le decisioni sui dati non usati per l'addestramento riproducono le etichette.

Si possono così confrontare $h_0, h_1, h_2,\dots$ misurandole sul test set: si continua ad addestrare sul training set e si fanno aggiustamenti quando i dati di test dicono che si può fare meglio.

(Nostra aggiunta: in AIMA, par. 19.4, per scegliere tra modelli senza "consumare" il test set si usa anche un terzo insieme, il **validation set**, o la *cross-validation*.)

L'idea di fondo: i polinomi di grado sempre più alto fanno bene l'interpolazione, ma sono spiegazioni **complesse** dei dati, e una generalizzazione troppo complessa va bene sui dati di addestramento e male sugli altri. Non si vuole minimizzare l'errore sui dati di addestramento: è come lo studente che studia la sera prima proprio le domande dell'esame e le ricorda, ma va in crisi con domande mai viste. Un sistema viene addestrato una volta ma, dopo il *delivery*, fa milioni di classificazioni: interessa **minimizzare l'errore sui dati futuri**, non su quelli del passato.
### Il rasoio di Ockham
> [!quote] Rasoio di Ockham
> Principio filosofico medievale: se un modello esplicativo di un fenomeno è troppo complesso, va scartato a favore di uno più semplice. Nell'apprendimento: tra le ipotesi che spiegano bene i dati si preferisce la **più semplice**.

> [!example] Separare punti rossi e blu con polinomi di grado crescente
> Sullo stesso insieme di punti si provano polinomi di primo grado (rette), di secondo (parabole), di terzo, fino all'ottavo. Alcuni punti blu sono "inciucciati" con i rossi, quindi una retta che separa rossi da una parte e blu dall'altra compie sicuramente degli errori (almeno 3-4). Un polinomio di grado più alto ne elimina alcuni ma non tutti; crescendo il grado si inventano separazioni non lineari sempre più precise, perché ci sono più parametri, cioè più **gradi di libertà**. L'ultima curva porta a **zero gli errori**, ma va a cercarsi una separazione che non ha senso rispetto alla distribuzione dei due insiemi. Secondo Ockham conviene fermarsi a un grado (sembra 2) che interpola bene con una complessità abbastanza bassa: aumentando troppo la complessità si introducono nella generalizzazione forme che non andranno bene sui dati futuri.

> [!example] Pollock
> Jackson **Pollock**, pittore dell'avanguardia americana (il docente dice "anni '60"; nostra aggiunta: il periodo del *dripping* è soprattutto la fine degli anni '40), dipingeva lanciando macchie di colore sulla tela. I dati futuri sono come le macchie: durante l'esperienza si "sparano" punti finché il piano si riempie di rossi e blu, e le separazioni devono restare buone. A differenza di Pollock, che cambia gesto, qui il sistema parla sempre dello **stesso concetto**, quindi il lancio è sempre dello stesso tipo: con abbastanza punti si sa esattamente dove mettere la separazione, e le curve troppo complesse non servono se il futuro è simile al passato. Sono un esempio di **ottima interpolazione ma generalizzazione sbagliata**, dovuta a una complessità inutile.

Finora non si è fatta algoritmica: si è costruito il **quadro** dei problemi di addestramento. Ogni algoritmo sarà un modo per definire la famiglia di $h$ e per metterla a punto in modo che generalizzi bene.
### Prossimi passi
Si passa agli algoritmi di apprendimento, a partire dagli **alberi di decisione** come primo esempio di *model selection*, e alla misura delle **prestazioni** (con una giustificazione matematica della preferenza per le ipotesi semplici).

> [!question] Domanda tipica d'esame
> Che cos'è l'apprendimento induttivo da esempi? Definisci funzione obiettivo $f$, ipotesi $h$ ed esempio di addestramento; distingui classificazione e regressione. Perché un polinomio che interpola perfettamente il training set può essere un'ipotesi peggiore di una retta? Come si stima la qualità di $h$?
>
> *Traccia.* Un esempio è $(x, f(x))$ con $f$ sconosciuta; si cerca in una famiglia parametrica (lo spazio delle ipotesi) una $h$ che approssimi $f$, aggiustandone i parametri sull'esperienza (per la retta $h(x)=mx+q$, minimizzando $\sum_i (f(x_i)-h(x_i))^2$). Classificazione: codominio finito di classi (la mossa nel labirinto, il sentiment); regressione: codominio $\mathbb{R}$. Con abbastanza parametri un polinomio di grado alto ha errore nullo sul training set, ma la sua forma riflette il dataset (e i suoi outlier o errori di etichettatura) e non $f$: sbaglia sui dati futuri. Per il rasoio di Ockham si preferisce l'ipotesi più semplice coerente con i dati. La qualità si misura su un test set tenuto da parte, con l'accuratezza $|\{x\in T_{test}: h(x)=f(x)\}|/|T_{test}|$.
