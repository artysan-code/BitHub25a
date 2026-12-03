---
tags:
  - intelligenza-artificiale
  - rappresentazione-della-conoscenza
  - ontologie
  - reti-semantiche
  - grafi-della-conoscenza
slide:
  - "0044_Logic_and_KR_v1.pdf"
  - "0044_Logic_and_KR_v1.2.1.pdf"
---
# Ontologie e reti semantiche
## Categorie, ontologie e reti semantiche
Lezione 13 (16/11/2026): dopo la [[05 - Logica del primo ordine|logica del primo ordine]], si vede come usarla per **rappresentare la conoscenza** di un dominio, non per dimostrare teoremi ma per descrivere il mondo in cui l'agente lavora. Si introducono categorie e **ontologie** (con l'esempio della *Gene Ontology*), le **reti semantiche** con l'ereditarietà e le eccezioni, la loro semantica in logica del primo ordine e i grafi della conoscenza usati dai motori di ricerca (AIMA cap. 10, *Knowledge Representation*).

> [!info] Due versioni delle slide
> La sezione della lezione 13 è stata confrontata con la versione **2025/26** di `0044_Logic_and_KR_v1.pdf` e ne cita i numeri di pagina. Dalla lezione 15 si usa la versione di quest'anno, `0044_Logic_and_KR_v1.2.1.pdf` (73 pagine), che ha una numerazione diversa: ad esempio la traduzione in logica del primo ordine è a p. 21 invece che a p. 17. La Gene Ontology e gli esercizi sul primo ordine della lezione 13 non compaiono in nessuna delle due. Manca la lezione 12 (11/11/2026), di cui non c'è registrazione.
### Esercizi sulla logica del primo ordine
All'inizio il docente presenta gli esercizi del capitolo sulla logica del primo ordine (AIMA, 4ª ed., cap. 8; le domande sono personali, ma alcune finiranno sul sito tra quelle da consegnare):
- dire se una formula è **valida**, cioè vera in tutte le interpretazioni, ad esempio una formula su $x$ e $y$ con $x=y$; oppure, date tre o quattro formule, indicare quali sono valide (è una tipica domanda dello scritto, con risposte come "nessuna" o "tutte");
- per frasi sulla geografia (capitali e stati, es. 8.9), dire se una formula FOL proposta è (1) corretta e rappresenta il significato inteso, (2) sintatticamente non valida (ad esempio se si applica un connettivo dentro gli argomenti di un predicato), (3) corretta ma solo un'approssimazione del significato;
- **albero genealogico** (es. 8.14): definire in modo non ridondante, come in una base di dati, predicati come sorella, fratello, moglie, marito, coniuge, figlio, figlia, poi chiedere al sistema i nipoti di Elisabetta o il cognato di Diana, e infine definire il cugino di grado $m$ a distanza di $n$ generazioni (*$m$-th cousin $n$ times removed*);
- rappresentare in Prolog la **mappa** usata per A\*, sfruttando la ricorsione per domande che in SQL richiederebbero un join per ogni livello (ad esempio quali città sono collegate da cammini più lunghi di una certa distanza);
- dal par. 8.3.4: tradurre il **Wumpus** dalla versione proposizionale al primo ordine in Prolog, e pianificare con A\* quando buche e oro sono noti, oppure con una ricerca online che passa solo per celle sicure. Una cella dimostrata sicura si può asserire e riusare (come in [[03 - Risoluzione di problemi mediante ricerca#Ricerca AND-OR, stati credenza e ricerca online|LRTA\*]]).

Mercoledì si fa una **prova generale** in aula: dato un gioco, progettare l'agente fino ad A\* ed eventualmente a una ricerca online, in pseudocodice o Python, partendo dalla propria modellazione. Il docente consiglia di provare su carta, perché all'esame il PC non c'è. Completata a casa e caricata, vale come esercizio consegnato.
### Ingegneria della conoscenza
Quando gli agenti lavorano in mondi complessi la conoscenza cresce di volume e va **organizzata**, come il software a oggetti: molte persone la scrivono a più mani, serve modularità, incapsulamento e il modo di scoprire gli errori di chi la scrive. Serve una metodologia, cioè un'**ingegneria della conoscenza**, e un modello che ha funzionato in un dominio si può portare in altri.

Elementi da rappresentare:
- **categorie** di oggetti: il dominio non è monolitico ma diviso in categorie disgiunte (nel labirinto: celle come posizioni, ostacoli, nemici, agenti). Dire che un oggetto è di una categoria esclude i modelli in cui non lo è: restringe i mondi possibili e le interpretazioni, come in un diagramma ER o con i tipi in un linguaggio a oggetti (meno operazioni possibili su un oggetto, programmazione più semplice e più modulare);
- la distinzione tra oggetti **fisici** (il braccio di una persona, la sua altezza) e **astratti** (il benessere): confonderli complica i vincoli, come un diagramma ER con una sola tabella chiave-valore;
- **azioni** ed **eventi**, perché spesso bisogna ragionare su ciò che accade: in un video di cucina le fasi della ricetta ("tutti i video in cui si usano le cipolle ma non soffritte");
- **atteggiamenti mentali**: ciò che è vero nel mondo, ciò che l'agente **crede** (dalle sue percezioni) e ciò che **preferisce** sono conoscenze diverse, da codificare separatamente;
- la **non monotonia**: esplorando un labirinto si aggiungono fatti, e teoremi che erano veri possono smettere di esserlo; l'insieme dei modelli a volte si restringe e a volte si allarga. La risoluzione lavora su insiemi di modelli monotoni e fatica a catturarlo; per questo si introducono incertezza e probabilità (non nel corso). Vedi anche il [[04 - Agenti basati sulla conoscenza#Ragionamento non monotono|ragionamento non monotono]].
### Ontologie
Un'**ontologia** separa gli oggetti del dominio in **classi** organizzate gerarchicamente. Un esempio di **ontologia superiore** (*upper ontology*, AIMA fig. 10.1): tutto ciò che esiste si divide in categorie **astratte** (insiemi, numeri, oggetti rappresentazionali come frasi e misure, che non hanno un luogo fisico) e **generalizzate** degli eventi (intervalli di tempo, luoghi, processi, oggetti fisici); gli oggetti fisici comprendono le **cose** (animali, agenti, esseri umani) e le **sostanze** (solide, liquide, gassose: "mucchi" di materia senza un'unità).

> [!info] La figura della slide (p. 4, «Ontologia generale o superiore»)
> Con i nomi inglesi della figura: *Anything* si divide in *AbstractObjects* (*Sets*, con sotto *Categories*; *Numbers*; *RepresentationalObjects*, con sotto *Sentences* e *Measurements*, a sua volta con *Times* e *Weights*) e *GeneralizedEvents* (*Intervals*, con sotto *Moments*; *Places*; *PhysicalObjects*, con sotto *Things* e *Stuff*; *Processes*). Sotto *Things* ci sono *Animals* e *Agents*, e sotto entrambi *Humans*; sotto *Stuff* ci sono *Solid*, *Liquid* e *Gas*.

La slide di sintesi (p. 54) aggiunge che le ontologie si basano sul **consenso** trasversale a più domini e stabiliscono il perimetro semantico delle applicazioni di IA, cioè ciò che esiste e le sue proprietà, indipendentemente dalle applicazioni sottostanti. La slide a p. 3 elenca i problemi di rappresentazione (ontologie generali e categorie, oggetti fisici e sostanze, azioni e cambiamento, eventi e tempo, conoscenze, credenze e attitudini mentali, ragionamento non monotono, incerto, probabilistico) e osserva che "ci vorrebbe un corso intero".

> [!example] Dove mettere i medicinali
> Un medicinale è un oggetto fisico, aggregato a livello molecolare, quindi starebbe tra le sostanze. Ma un medicinale si vende e ha un prezzo, cioè ha un'**unità**, e allora forse sta tra le cose; però le cose dell'ontologia sono animali e agenti, e mancano gli **artefatti**. L'ontologia va rivista. Fare un *commitment* verso un'ontologia significa negare i mondi in cui un oggetto non trova posto nelle sue categorie. Un concetto può anche appartenere a più categorie (Pinocchio è un essere umano in una storia, ma anche un oggetto astratto inventato da uno scrittore).
#### La Gene Ontology
La **Gene Ontology** (GO) rappresenta gli oggetti di interesse per biologia, medicina e chimica. Al primo livello non distingue astratto e fisico, ma tre tassonomie indipendenti: **processi biologici**, **funzioni molecolari** e **componenti cellulari**. Scendendo:
- un processo di biosintesi può essere figlio di due concetti visti da prospettive diverse, quindi la struttura non è un albero ma un grafo aciclico; i sottoinsiemi al livello superiore devono allora sovrapporsi;
- la terminologia non è casuale: deve valere che un processo è del tipo di tutti i suoi antenati (biosintesi dei carboidrati, quindi processo metabolico, quindi processo cellulare);
- le relazioni principali sono **is-a** (il mitocondrio è un organello) e **part-of**, la composizione (il citoplasma ha tra le sue parti il mitocondrio).

Ogni nodo ha attributi obbligatori: un **identificatore** univoco (`GO:` seguito da un numero), un **nome** (mitocondrio), la **tassonomia** di appartenenza, una **definizione testuale** scritta dai biologi e le **relazioni** con altri nodi, cioè archi con un tipo. È una struttura più ricca dei grafi visti finora, con nodi atomici: ogni nodo ha una struttura interna data dal modello logico del dominio, e un sistema agentico può leggere la definizione invece di fermarsi a un nome o a un numero. A lezione è stato citato un dato di circa 38 000 termini validi, distribuiti tra le tre tassonomie, da una slide che non è tra quelle di `0044` (la Gene Ontology non compare in quel file).

La GO è anche una **norma**: è costruita da tutta la comunità internazionale, e chi vuole cambiare una definizione deve confrontarsi con le annotazioni che rappresentano ciò che si sa. Le ontologie hanno un ruolo socio-tecnico: più sono usate, più diventano la prassi standard. Per costruirle non basta il rigore logico: bisogna acquisire la conoscenza in modo giustificato (intervistando gli esperti del dominio, non imponendo la propria tassonomia da informatici), e conta il modo in cui le **persone** categorizzano, che lascia traccia soprattutto nella lingua.
### Reti semantiche
Le rappresentazioni della conoscenza diventano **grafi** ricchi di relazioni. Le prime forme diagrammatiche vengono da Charles S. **Peirce**, filosofo e semiologo; la slide (p. 6) indica i suoi **grafi esistenziali** del 1909 (scrivendo "Pierce") e osserva che in logica i simboli sono manipolati sintatticamente a prescindere dal loro significato: in $\forall x\ \mathit{Fragola}(x)\Rightarrow\mathit{Rossa}(x)$ la verità della formula dipende solo da quella delle sottoformule, non dal significato dei simboli né dalle relazioni semantiche tra di essi. A p. 5 la slide contrappone un approccio **logico** (formalizzare il ragionamento valido, nato per la matematica e poi esteso al senso comune) a uno **cognitivo-linguistico** (acquisizione, strutturazione e uso della conoscenza, in sinergia con psicologia cognitiva e studi sul linguaggio naturale). Oltre alle relazioni rigide servono anche **associazioni**: neve è associata a freddo, ghiaccio, bianco, acqua, che sono dimensioni del significato ma non sono neve, e la forza dell'associazione dipende dal contesto (in Africa la neve è rarissima). Sono le persone a creare queste associazioni, e chi scrive prompt deve usare il vocabolario a cui l'agente è stato esposto: la logica non è morta, perché le risposte seguono il rigore del modello logico dato con il prompt.

> [!example] Gli esperimenti sui tempi di risposta
> (La slide, p. 7, li attribuisce a Collins e Quillian, 1969; a lezione il nome non è stato detto.) Tra fine anni '60 e anni '70 si misuravano i **tempi di risposta** di molte persone a domande come "un canarino è un canarino?", "è un uccello?", "può cantare?", "può volare?", "ha la pelle?". Le risposte più rapide sono quelle quasi sintattiche (un canarino è un canarino); le altre richiedono più tempo quanto più la proprietà è "lontana": "può volare" è più veloce di "ha la pelle". L'ipotesi è che la mente organizzi i concetti in un grafo e che ogni proprietà sia memorizzata al livello **più alto** possibile: "respira" sta con gli animali, "vola" con gli uccelli, "canta" ed "è giallo" con i canarini. Rispondere significa risalire il grafo, e il tempo cresce con il numero di passi. Nella slide le domande sono tre, «un canarino è un uccello?», «un canarino vola?», «un canarino respira?», con tempi $T_1 < T_2 < T_3$; il grafico dei tempi di risposta, tra circa 1,0 e 1,5 secondi, ordina «a canary is a canary», «is a bird», «is an animal» e, più in alto, «can sing», «can fly», «has skin». A p. 8 la slide interpreta così: le proprietà sono legate al concetto più generale a cui si applicano, le eccezioni sono memorizzate direttamente con l'oggetto, e il successo della struttura gerarchica è confermato dalla progettazione a oggetti dell'ingegneria del software.
>
> Le **eccezioni** si memorizzano localmente: "lo struzzo vola?" ha una risposta rapida, perché "non vola" è associato direttamente allo struzzo e **maschera** la proprietà degli uccelli.

È la stessa idea della **programmazione a oggetti**, nata secondo il docente dall'incontro tra IA e ingegneria del software: i metodi si associano alle classi e si **ereditano** risalendo la gerarchia a run time, e una sottoclasse può ridefinirli (*override*), mascherando quelli della superclasse. Le proprietà si scrivono una volta sola, nella classe più generale a cui si applicano, e le istanze le ereditano. Come nella generalizzazione dei diagrammi ER: se $\alpha$ sono gli attributi del padre e $\beta_1,\beta_2$ quelli dei figli, i figli hanno $\alpha\cup\beta_1$ e $\alpha\cup\beta_2$.

Dalla slide (p. 9): le reti semantiche sono una grande famiglia di schemi di rappresentazione a grafo; una rete è un grafo i cui nodi, etichettati, corrispondono a concetti (individui o classi) e i cui archi, etichettati e orientati, corrispondono a relazioni binarie tra concetti, dette anche **ruoli**. Due relazioni «primitive» sono sempre presenti: **IS**, di sottoclasse ($\subseteq$), e **IS-A**, di appartenenza ($\in$).

> [!warning] I nomi delle relazioni primitive
> Le slide chiamano **IS** la relazione tra classi e **IS-A** quella tra un individuo e la sua classe, mentre qui sopra e nel resto della nota *is-a* è stato usato per le classi, come nella Gene Ontology. I nomi della rete di AIMA mostrata a p. 10 sono invece **SubsetOf** (classe in classe) e **MemberOf** (individuo in classe). Sono la stessa distinzione con nomi diversi: sottoclasse contro appartenenza.

In una rete semantica:
- i nodi etichettati sono **categorie** (classi, come le entità dei diagrammi ER) o **individui** (istanze);
- gli archi sono relazioni binarie: **SubsetOf** (sottoclasse, **IS** nelle slide: Canary → Bird), **MemberOf** (tra un'istanza e la sua classe, **IS-A** nelle slide: Mary → FemalePersons) e relazioni tra istanze o con valori ($\mathit{Legs}$, $\mathit{Color}$, $\mathit{CanFly}$);
- l'**ereditarietà** viene dalla **transitività** della relazione di sottoclasse (IS, o *is-a* tra classi): un cammino di lunghezza arbitraria porta all'istanza le proprietà di tutte le classi sopra, tranne quelle ridefinite più in basso. La slide (p. 12) la presenta come un'inferenza particolare, facile da realizzare come *link traversal* (visita degli archi), e prevede anche l'**ereditarietà multipla**.

> [!example] La rete di AIMA (slide, p. 10)
> *Persons* è sottoclasse di *Mammals*, con la proprietà $\mathit{Legs} = 2$ e una relazione $\mathit{HasMother}$ verso *FemalePersons*; *FemalePersons* e *MalePersons* sono sottoclassi di *Persons*; *Mary* è membro di *FemalePersons*, *John* di *MalePersons*, e *Mary* $\xrightarrow{\mathit{SisterOf}}$ *John*. Su *John* c'è $\mathit{Legs} = 1$: un'eccezione memorizzata sull'individuo, che nella rete maschera il valore 2 di *Persons*.

**Reificazione.** Una relazione $n$-aria come "John dà il libro a Mary" si rappresenta con un nodo **evento** $E_1$, istanza della classe degli eventi $\mathit{Dare}$, collegato da relazioni binarie con i **ruoli**: agente (chi dà), oggetto (ciò che cambia proprietario) e destinatario. Si modellano così non solo gli oggetti ma anche gli eventi. La slide (p. 13) usa proprio l'esempio $\mathit{dare}(\mathit{John}, \mathit{Mary}, \mathit{book})$: il nodo $E_1$ è istanza della classe *Eventi-dare* e ha i ruoli $\mathit{hasAgent}$ (*John*), $\mathit{hasObject}$ (*book-4*) e $\mathit{hasRecipient}$ (*Mary*). La tecnica si chiama **rappresentazione tramite struttura di casi** (*case structure representation*): i ruoli dei partecipanti sono tipizzati implicitamente dalle posizioni nella struttura. A p. 14 la stessa idea è applicata alla **prenotazione dei voli**: un nodo $\mathit{Fly}_{17}$, membro di *FlyEvents*, con agente *Shankar*, origine *NewYork*, destinazione *NewDelhi* e durante *Yesterday*. Negli assistenti vocali per prenotare voli, ogni operazione è un evento di questo tipo, e la struttura **ispira le domande**: se l'utente dice "vorrei partire da New York domani", l'agente sa che manca la destinazione e la chiede.
### Semantica delle reti semantiche
Una rete semantica, come un diagramma ER o un insieme di classi Java, ha un'interpretazione in **logica del primo ordine**: il docente insiste che il modello nasce prima, e solo dopo si scelgono le librerie conformi al modello.

| Rete semantica | Logica del primo ordine |
| --- | --- |
| $A$ *IS* $B$ (sottoclasse; *SubsetOf* in AIMA) | $\forall x\ A(x)\Rightarrow B(x)$ |
| $a$ *IS-A* $B$ (appartenenza; *MemberOf* in AIMA) | $B(a)$ |
| $A\xrightarrow{R}b$ (relazione tra istanze di $A$ e un valore) | $\forall x\ A(x)\Rightarrow R(x,b)$ |
| $A\xrightarrow{R}B$ (relazione tra categorie) | $\forall x\ A(x)\Rightarrow\exists y\ B(y)\land R(x,y)$ |

La slide (p. 17) usa la convenzione «maiuscolo per le classi, minuscolo per gli individui» e scrive $x \in A$ al posto di $A(x)$ nelle ultime due righe: $\forall x\ x\in A\Rightarrow R(x,b)$ e $\forall x\ x\in A\Rightarrow\exists y\ y\in B\land R(x,y)$.

L'implicazione va solo **verso l'alto**: gli uccelli sono animali, ma non vale $\forall x\ \mathit{Animale}(x)\Rightarrow\mathit{Uccello}(x)$. Un'istanza di $B$ ha le proprietà di $B$ unite a quelle di $A$, meno quelle ridefinite in $B$. Esempi: $\forall x\ \mathit{Canary}(x)\Rightarrow\mathit{Color}(x,\mathit{Yellow})$ (tutti i canarini sono gialli); l'ultima forma dice ad esempio che ogni evento di tipo volo ha una persona che è il suo ordinante.

> [!example] L'elefante Clyde
> - $\mathit{Elefante}(\mathit{Clyde})$;
> - $\forall x\ \mathit{Elefante}(x)\Rightarrow\mathit{Colore}(x,\mathit{Grigio})$;
> - $\forall x\ \mathit{Elefante}(x)\Rightarrow\mathit{Mammifero}(x)$;
> - $\forall x\ \mathit{Mammifero}(x)\Rightarrow\mathit{NZampe}(x,4)$;
> - $\forall x\ \mathit{Mammifero}(x)\Rightarrow\mathit{Animale}(x)$.
>
> (Nella slide, p. 18, i predicati sono $\mathit{HaNZampe}$ e $\mathit{HaColore}$.) Con un passo di modus ponens (o di risoluzione) si deduce $\mathit{Mammifero}(\mathit{Clyde})$, poi $\mathit{Animale}(\mathit{Clyde})$, $\mathit{NZampe}(\mathit{Clyde},4)$ e $\mathit{Colore}(\mathit{Clyde},\mathit{Grigio})$, senza scriverli. È il numero **minimo** di assiomi da cui seguono tutte le altre conclusioni. La slide aggiunge che l'ereditarietà scaturisce dalla semantica del quantificatore universale, dal modus ponens e dalla transitività dell'implicazione.

> [!warning] Le eccezioni in logica del primo ordine (slide, p. 19)
> Con $\forall x\ \mathit{Mammifero}(x)\Rightarrow\mathit{NZampe}(x,4)$, $\forall x\ \mathit{Pipistrello}(x)\Rightarrow\mathit{Mammifero}(x)$, $\forall x\ \mathit{Pipistrello}(x)\Rightarrow\mathit{NZampe}(x,2)$ e $\mathit{Pipistrello}(\mathit{Pat})$ si deduce $\mathit{NZampe}(\mathit{Pat},2)$, ma anche $\mathit{NZampe}(\mathit{Pat},4)$. Nella rete l'eccezione scritta sulla classe più bassa maschera il valore ereditato; nella traduzione logica classica **non** lo maschera, e per modellare il ragionamento per default servono **logiche non monotone** (vedi il [[04 - Agenti basati sulla conoscenza#Ragionamento non monotono|ragionamento non monotono]]).

> [!warning] Limiti delle reti semantiche (slide, pp. 15-16)
> Woods (1975) e altri hanno messo in luce ambiguità e incongruenze nell'uso di nodi e archi: manca una semantica stabile e rigorosa, che a volte si ricava solo dalle assunzioni dei programmi che usano la rete. Confusioni tipiche: la stessa relazione usata per appartenenza ($\in$) e per sottoinsieme ($\subseteq$); non sapere se un nodo è un'istanza canonica o una classe di oggetti; significato diverso degli archi tra classi, tra classi e oggetti, tra oggetti. Le reti sono una notazione comoda per una parte del primo ordine, ma restano riconducibili a un formalismo logico; alcuni aspetti sono difficili da tradurre perché extra-logici o procedurali (ad esempio l'accesso ai valori di funzioni calcolate sugli archi).

Anche un record (un oggetto Java, un nodo della GO) è una piccola **teoria**: le variabili che formano la sua memoria e i metodi che le leggono e le scrivono. Per la GO la teoria interna di un nodo comprende un testo, la definizione: confrontando nomi e definizioni di due nodi in sotto-gerarchie diverse si ottengono **punteggi** di associazione, combinabili in modo lineare o non lineare. Secondo il docente le reti neurali imparano punteggi di questo tipo, e danno risposte corrette non perché i numeri siano giusti in sé, ma perché la struttura logica da cui sono stati appresi è coerente.
### Grafi della conoscenza
Cercando "Taj Mahal" su Google si trovano ristoranti e musicisti con quel nome, ma nel riquadro a destra (il *knowledge panel*) compaiono la descrizione del monumento, un'immagine, l'altezza, l'anno, la posizione. Per "Marie Curie" compaiono nascita, morte, coniuge, figli, scoperte (radio, polonio) e istruzione. Sono informazioni estratte da un **grafo della conoscenza**, costruito, secondo la registrazione, leggendo i testi di Wikipedia ed estraendone le relazioni (le slide, p. 41, indicano più fonti: Freebase, CIA World Factbook, Wikipedia, per circa 570 milioni di oggetti e 18 miliardi di fatti e relazioni), organizzato per classi (per ogni persona: nascita e, se c'è, morte; per uno scienziato anche le scoperte) e collegato alla query con un **matching approssimato** (funziona anche con "Mari Curie"). Non è il grafo delle pagine di PageRank, ma un grafo di proprietà formalizzate con un nome e una semantica: permette di capire che chi ha scoperto qualcosa è più simile a chi ha inventato qualcosa che a Francesco Totti.

Dalla slide (pp. 40-46): il *Google Knowledge Graph* è definito da Amit Singhal (Google) come «un enorme grafo della conoscenza di entità collegate e dei loro attributi». I suoi scopi sono tre: *find the right thing* (gestire l'ambiguità delle lingue: il nome Taj Mahal indica un monumento o un musicista?, p. 42), *summaries* (sintetizzare in forma strutturata i contenuti delle pagine web: il riquadro di Marie Curie, p. 43) e fornire informazione più concettuale e più ampia (suggerire fatti nuovi derivati per inferenza e anticipare le domande successive dell'utente, p. 44). A pp. 45-46 la slide osserva che molte query si capiscono usando le sole prime frasi delle pagine di Wikipedia.

Il quadro dell'IA di oggi: leggere i testi, costruire strutture, assegnare loro una semantica e sfruttarle algoritmicamente, con le reti neurali o altri algoritmi di apprendimento addestrati su quei dati.
### Prossimi passi
Si vedranno altri esempi e il ponte tra questi grafi discreti e le loro controparti **vettoriali** (gli *embedding*), usate oggi al posto delle basi di dati per il matching approssimato. Mercoledì c'è l'esercitazione in aula (il docente sarà alla Camera per la presentazione di un progetto di ricerca in campo medico e sarà online all'inizio).

> [!question] Domanda tipica d'esame
> Cos'è un'ontologia e a cosa serve un'ontologia superiore? Descrivi una rete semantica: quali sono i nodi, quali le relazioni, come funzionano ereditarietà ed eccezioni? Traduci in logica del primo ordine una rete con relazioni *is-a*, *member-of* e relazioni tra categorie, e mostra quali fatti si deducono (l'esempio di Clyde). Cos'è la reificazione di un evento?
## WordNet, frame e FrameNet
Lezione 15 (23/11/2026): dopo un richiamo sulla semantica delle reti semantiche, si vedono due grandi reti costruite dai linguisti, **WordNet** (parole, sensi e *synset*, con la gerarchia degli iperonimi) e i **frame** di Minsky con la loro versione linguistica **FrameNet**, e un'applicazione reale: l'annotazione di verbali medici con l'ontologia **SNOMED** (metadatazione semantica, o *information extraction*). Slide 0044_Logic_and_KR, pp. 21-45 (più un richiamo alle pp. 51-52).

> [!info] Slide di riferimento
> Le slide sono `0044_Logic_and_KR_v1.2.1.pdf` (a.a. 2026-27), più recente della versione 2025/26 usata per la [[06 - Ontologie e reti semantiche#Categorie, ontologie e reti semantiche|lezione 13]]: i numeri di pagina citati qui sono di questo file e **non** coincidono con quelli della sezione precedente (ad esempio la traduzione di una rete semantica in logica qui è a p. 21, là a p. 17). Le pp. 46-48 (sezione «metodi contemporanei», ConceptNet5, esempi di sistemi a frame) e 53-73 (Wikidata, RDF, triple, Linked Open Data, rappresentazioni distribuite, *SummarAIzing*) non sono state viste a lezione.

### Richiamo: la semantica delle reti
La lezione riparte dalle reti semantiche viste la volta scorsa e dalla loro [[06 - Ontologie e reti semantiche#Semantica delle reti semantiche|traduzione in logica del primo ordine]] (slide, pp. 21-23):
- un arco *IS* da $A$ a $B$ è la formula $\forall x\ A(x)\Rightarrow B(x)$, vera quando il dominio che rende vero $B$ è un **sovrainsieme** di quello che rende vero $A$ (ogni gatto è un mammifero: l'insieme dei mammiferi contiene quello dei gatti). Così le tassonomie si vedono "a colpo d'occhio" e hanno un'interpretazione rigida sul dominio, e il ragionamento automatico diventa un **attraversamento del grafo**;
- i nodi in minuscolo sono **costanti**, cioè istanze: "Felix è un gatto" non dice più che un insieme è contenuto in un altro, ma che un oggetto **appartiene** all'insieme dei gatti (*IS-A*, cioè $\in$);
- ci sono poi costanti speciali che sono **valori** di proprietà: "il numero di gambe dei gatti è 4" lega una classe a un valore, cioè ogni $x$ che è un gatto, qualunque esso sia, ha 4 gambe ($\forall x\ x\in A\Rightarrow R(x,b)$);
- un arco $R$ tra due classi dice che per ogni $x$ di $A$ **esiste** un $y$ di $B$ in relazione con lui ($\forall x\ x\in A\Rightarrow\exists y\ y\in B\land R(x,y)$): le automobili hanno un produttore, cioè per ogni automobile esiste un'istanza di produttore che l'ha costruita. Il docente la descrive come una specie di **funzione di scelta** che a ogni elemento della classe di partenza associa un'istanza della classe di arrivo.

Le conseguenze logiche di una teoria si possono quindi vedere come **cammini** tra le classi. È anche il modo di leggere gli [[06 - Ontologie e reti semantiche#Reti semantiche|esperimenti sui tempi di risposta]]: si usa il grafo come metafora, e la lunghezza del cammino (il numero di archi) misura la complessità del ragionamento umano. Viceversa, se in un modello serve una teoria complicata, ci si aspetta che rifletta il modo in cui ragionano le persone. Ereditarietà ed eccezioni sono quelle già viste con l'elefante Clyde e il pipistrello Pat (pp. 22-23).

> [!note] Digressione: spiegabilità
> Si parla molto di *explainable AI*: se un'IA generativa risponde, le si può chiedere **perché**. I modi di spiegare sono due: ricostruire **all'indietro** il cammino che ha portato alla soluzione (come nei grafi della ricerca, qui le formule usate), oppure **inventare** una spiegazione a posteriori, come facciamo noi quando mentiamo. In entrambi i casi la spiegazione è fatta dei passi intermedi, e i grafi aiutano: se una rete neurale interiorizza una struttura simile a quella degli umani, gli umani possono capire le ragioni delle sue decisioni. Che quelle siano davvero le ragioni seguite dalla rete è un problema di ricerca aperto, perché le rappresentazioni numeriche possono produrre per calcolo soluzioni dietro cui non c'è un vero cammino.

### WordNet
**WordNet** è una risorsa sviluppata (secondo il docente) negli anni '90 dal gruppo di **George Miller** a **Princeton**. Il problema di partenza è l'**ambiguità** delle parole: *goal* è lo stato finale di un agente intelligente, ma anche quello che fanno Roma, Lazio e Juventus; *compagnia* è lo stare insieme ma anche un'azienda; *boa* è un segnale marino ma anche una famiglia di serpenti. Data una frase $w_1,\dots,w_n$, cercando ogni $w_i$ nel dizionario si trovano più **entrate** (più descrizioni del significato): il rapporto tra parole e voci è uno a molti.

Il punto di Miller è che **parole** e **sensi** sono due mondi diversi, in relazione **molti a molti**: *company*, *enterprise*, *impresa*, *azienda*, *firma* (perché ogni azienda ha un nome riconoscibile, come una firma) in certe frasi sono intercambiabili ("l'azienda ha assunto 100 persone", "la firma ha guadagnato in borsa") e puntano tutte a uno **stesso senso**. Non sono però sinonimi in assoluto: "la compagnia dell'anello" non è "l'azienda dell'anello", e "sono stato in compagnia della donna più bella del mondo" non si può dire con "azienda".

> [!quote] Synset
> Un **synset** (*synonym set*) è l'insieme delle parole che, in certi contesti, esprimono lo stesso concetto (ad esempio {firma, azienda, impresa, compagnia}). Il senso non è nessuna delle parole ma il loro **insieme**; i synset sono i **nodi** della rete, e ogni parola punta ai synset di cui fa parte, cioè ai suoi **sensi**.

Le voci del dizionario sono **termini**: a volte un singolo lemma (*impresa*), a volte una composizione di lemmi che forma un'unità di significato, come *computer science* (che non è *science computers*: l'ordine conta). Dalle slide (p. 24): WordNet ha circa **122 000 termini** e **117 000 synset**, che organizzano nomi, verbi, aggettivi e avverbi; a una parola è associato tipicamente un insieme di synset, i suoi sensi.

> [!example] I quattro synset di *cardinal* (slide, p. 25)
> - *Cardinal* come prelato: è un *bishop*, quindi un *cleric*, quindi una *person* (nella slide c'è anche un arco *member-of* verso il *Sacred College*);
> - *cardinal*, *cardinal number*: il numero cardinale (il 3 è un cardinale), sotto *number* e poi *measure*, cioè tra le astrazioni dell'[[06 - Ontologie e reti semantiche#Ontologie|ontologia superiore]];
> - *cardinal*, *carmine*: il colore. È un aggettivo diventato nome (prima si diceva *cardinal color*); è un tipo di *red*, sotto *colour*. Rosso e cardinale non sono sinonimi, perché ci sono più rossi che cardinali: è un'implicazione $\forall x\ \mathit{Cardinal}(x)\Rightarrow\mathit{Red}(x)$. Per questo, se qualcuno dice "prendi la roba rossa", sappiamo che vale anche per quella color cardinale;
> - *cardinal*, *cardinal grosbeak*: l'uccello (sotto *finch*, *oscine*, *bird*, *organism*; nella slide *bird* ha relazioni *has-part* verso *beak*, *wing*, *feather*).
>
> Quando si trova *cardinal* in un testo, una tabella hash dovrebbe "accendere" almeno questi quattro synset. Il senso si rappresenta come facevano "gli antichi", con un insieme: se in una frase *cardinal* è scambiabile con *carmine* si parla del colore; se è vicino a *number* si parla del numero. I due usi **ereditano** proprietà diverse dalla tassonomia soprastante.

La parola in sé è "neutra" e acquista informazione dal **contesto**: secondo il docente è ciò che fanno le reti neurali con l'**attenzione**, dove la parola nel suo contesto produce un'attivazione numerica diversa a seconda del senso (non costruita su WordNet, ma con la stessa separazione).

> [!note] Digressione: i prompt
> Una parola come *cardinal* data a ChatGPT ha tutti questi problemi, perché il modello conosce tutte le sfumature di significato (ha letto moltissimi testi). Se nel resto della frase non diciamo abbastanza per collocarla semanticamente, il modello risponde a un'altra cosa, e la gente dice che "ha le allucinazioni": l'input era chiaro a noi, non alla macchina. Secondo il docente, se oggi c'è ChatGPT è perché questo cammino la ricerca l'ha fatto negli anni '90.

**Esplosione combinatoria.** Con circa 4 sensi per parola (la media per i nomi, secondo il docente), scegliere il senso giusto per $n$ parole significa scegliere tra $4^n$ configurazioni: per una frase qualsiasi di 40 parole, un insieme enorme. Come per i problemi degli agenti, un algoritmo esaustivo non è applicabile. Le strutture di WordNet almeno dicono quali sono i synset e quali proprietà hanno in comune *cardinal* e *cardinal number*, *cardinal* e *carmine*: il synset è una sorta di **classe di equivalenza** delle parole intercambiabili, e c'è perché in qualche condizione *carmine* e *cardinal* sono davvero intercambiabili.

#### La gerarchia degli iperonimi
Tra i synset vale la relazione **is-a**, che WordNet chiama **iperonimia** (*hyperonymy*): tutto ciò che è un numero cardinale è un numero, e *number* rappresenta una classe più generica. Ereditando la struttura superiore si ha un dizionario sia di parole generiche (*person*, *human*, *cleric*, *number*) sia di parole specifiche. La rete descrive quindi non solo le parole ma anche il **mondo**: si può aggiungere *Pope* sotto *cleric* senza passare per *bishop*, e sotto i synset si possono mettere istanze, per rispondere a domande come "quanti ecclesiastici conosci?".

> [!example] Distanza tra sensi
> A lezione il docente ha fatto l'esempio di un termine gergale romano per i tifosi di calcio degli anni '80, in un synset sotto *football supporter* e poi sotto *person*: risalendo la rete si trova *person*, che domina sia il cardinale (prelato) sia il tifoso, quindi i due sono più vicini di due sensi che non hanno antenati comuni. Le **metriche sul grafo** danno così metriche di somiglianza tra significati.
>
> > [!warning] Da verificare
> > Il termine gergale e il secondo termine del confronto sono incomprensibili nella trascrizione; il senso dell'esempio (distanza misurata risalendo fino a un antenato comune) è invece chiaro.

Uno studente chiede se la gerarchia sia un **albero**. No: un synset può avere più padri (**ereditarietà multipla**), perché lo stesso oggetto si vede da punti di vista diversi. L'acqua ossigenata è una forma d'acqua, quindi figlia di *acqua*, ma è anche un *medicinale*, mentre l'acqua non lo è. Come nella [[06 - Ontologie e reti semantiche#La Gene Ontology|Gene Ontology]], la struttura è un grafo e non un albero.

#### L'interfaccia web e la struttura di un synset
Il docente mostra l'interfaccia web di WordNet (slide, p. 26, `wordnetweb.princeton.edu`). Secondo il docente Princeton l'ha tenuta in piedi fino al 2015-2016 circa e poi ha smesso di offrirla a tutti: oggi WordNet si scarica e si fa girare in locale.

> [!example] La parola *meaning* (slide, pp. 26 e 28)
> Cercando *meaning* si ottengono i synset in cui la parola compare. Come **nome** (*n*, *noun*) ha due sensi:
> - {*meaning*, *significance*, *signification*, *import*}, con la **glossa** (la definizione tra parentesi, come in un dizionario) *the message that is intended or expressed or signified* e frasi d'esempio come «what is the meaning of this sentence?» e «the significance of a red traffic light» (il manuale di scuola guida deve spiegare cosa significa la luce rossa del semaforo);
> - {*meaning*, *substance*}, *the idea that is intended*, come in «what is the meaning of this proverb?»: la saggezza che un proverbio vuole trasmettere è diversa dal significato di un segno.
>
> *Meaning* è anche la forma in *-ing* del verbo *to mean*, quindi ha anche sensi **verbali**. Alcune parole arrivano a 17 sensi: più una parola è comune in una lingua, più è sovraccarica di sensi. Le parole sottolineate nell'interfaccia sono link ai loro synset.

Le **frasi d'esempio** dicono in quale senso la parola è usata in quel contesto. Il docente nota che i parlanti si fraintendono continuamente ("io dico A, tu intendi B e rispondi C"): il passaggio dalle frasi ai significati è complicato, e il *mismatch* è la fonte principale di incomprensione.

> [!example] Risalire la gerarchia: *production line* (slide, p. 27)
> *Production line*, *assembly line*, *line* (linea di produzione) → *mechanical system* → *system* → *instrumentality*, *instrumentation* (l'infrastruttura con cui si fa qualcosa) → *artifact* (oggetto costruito artificialmente per risolvere un problema) → *whole*, *unit* (un oggetto unico, come un'automobile, anche se fatta di parti) → *object*, *physical object* → *physical entity* → *entity*. Scendendo si specializza, salendo si generalizza; in logica, la linea di produzione **eredita** le proprietà dell'entità fisica, come in un sistema di classi.

La slide a p. 28 (*WordNet as a graph*) mostra la stessa catena come grafo: ogni nodo ha una **glossa** e delle frasi d'esempio, oltre agli archi di iperonimia. Come nella Gene Ontology, ogni nodo ha nome, definizione e genitori: è una piccola **teoria assiomatica** che descrive localmente un synset, e la rete è una rete di strutture complesse. Ogni definizione è costata la discussione e il **consenso** di molti linguisti, non su come la vede un linguista ma su come la intendono i parlanti: è un'immagine di come gli anglofoni interiorizzano la loro lingua (a lezione si sente "una rete che ha 170 000" elementi, mentre la slide dà 122 000 termini e 117 000 synset: probabilmente un errore di trascrizione o un altro conteggio). Esistono versioni di WordNet in altre lingue, che in parte traducono i synset inglesi e in parte ne creano di nuovi, validi solo per quella lingua.

#### Applicazioni di WordNet
La slide a p. 29 elenca: espansione delle query con sinonimi e iperonimi (dopo aver identificato il senso giusto), una **distanza semantica** tra parole basata sui cammini del grafo, e l'uso dei sensi generali (persona, organizzazione, luogo, misura) come **metadati** semantici per i testi. A lezione:
- **Espansione della query** (*Information Retrieval*, *Question Answering*): una domanda con *cardinal* si può espandere con *number*, oppure, se si intende l'uccello, con *grosbeak*. Uno studente propone che si diventi più **precisi**; il docente corregge: un motore come Google indicizza le parole, quindi aggiungendo i sinonimi si recuperano più pagine (si "va a pesca con più ami"). Si migliora la **completezza** (il richiamo), mentre se si sbaglia il senso si introducono parole sbagliate (*carmine* invece dell'uccello) e si può diventare **meno** precisi.
- **Comprensione e riferimenti**: in "il carmine è il colore della sedia a sinistra, la tenda è blu e il letto è arancione; sposta l'oggetto rosso fuori dalla stanza" bisogna sapere che carmine e rosso stanno insieme. Un'IA generativa risolve questi riferimenti all'indietro nel discorso perché ha una "teoria dei colori" interiorizzata; senza, si parla come con le segreterie telefoniche a menu, dove bisogna ripetere esattamente la stringa attesa.
- **Errori e contesto**: una parola scritta male in una frase per il resto corretta pesa pochissimo, perché i modelli neurali sono addestrati proprio a ricostruirla dal contesto. Allo stesso modo, se l'assistente vocale trascrive male "piazza San Pietro", il primo risultato è comunque piazza San Pietro: mettendo insieme le probabilità, è più probabile un errore di trascrizione che una strada diversa.
- **Traduzione automatica** e comprensione dei documenti: per tradurre *cardinal* bisogna sapere quale senso è in gioco (magari in italiano è meglio "rosso").
- **Disambiguazione**: ogni parola della frase accende alcuni synset nella gerarchia; un senso di $w_1$ si può **pesare** in base a quanto è vicino ai sensi accesi dalle altre parole. Le distanze tra sensi sono misure di **consistenza semantica**: se una lettura accende concetti che non c'entrano nulla tra loro, probabilmente non è quella corretta.
- **Metadati per documenti** scansionati: WordNet può dire di quali concetti si occupa un documento, per aggiungervi tag e categorie (anticipazione dell'applicazione medica, sotto).

> [!note] Domanda: e il RAG?
> Uno studente chiede se dietro il **RAG** (*Retrieval-Augmented Generation*) ci sia una cosa simile. Il docente risponde che il RAG è la tecnologia: le parole sono **vettori**, e il RAG usa la **distanza vettoriale** per candidare dei **testi**, mentre qui si parla di parole e sensi. Il RAG simula questo processo senza usare WordNet; l'argomento verrà ripreso più avanti.

### I frame
Un'altra struttura imparentata con la logica del primo ordine, e usata per rappresentare fenomeni interessanti dal punto di vista psicolinguistico, è il **frame**. La domanda è come far capire a un agente come ci si comporta in certe situazioni: tra gli esempi della volta scorsa c'era la [[06 - Ontologie e reti semantiche#Reti semantiche|prenotazione di un volo]], con città di partenza, destinazione, orario. Quando una situazione si ripete simile a se stessa, davanti a un caso nuovo e imprevisto si recupera dalla memoria cosa si fa in quelle situazioni.

> [!quote] Frame (dalle slide, p. 30)
> La conoscenza è organizzata in strutture mentali complesse, i *frame* (Minsky, 1974): quando si incontra una situazione nuova o imprevista, viene evocata dalla memoria una struttura mentale complessa che, mediante un processo di **istanziazione**, viene adattata alla situazione specifica e fornisce una chiave di interpretazione per essa. Il frame è una struttura dati per rappresentare **stereotipi**, in cui hanno un ruolo fondamentale i **default**.

> [!example] Il ristorante
> Chi è abituato ai ristoranti di Torpignattara, Centocelle, del Pigneto o di San Giovanni e viene portato in un ristorante di Roma Nord (Prati, Ponte Milvio) in cui non è mai stato usa l'esperienza dei ristoranti che conosce per adattare il proprio comportamento. La struttura memorizzata contiene sia **cos'è** un ristorante (un posto con sedie e tavoli, dove si parla) sia dei **protocolli d'azione**: in pizzeria si entra e ci si siede, in un ristorante più elegante ci si ferma e si aspetta che qualcuno chieda se si ha una prenotazione. Non lo deduciamo ogni volta dalla nostra teoria: lo **recuperiamo** dalla memoria. Dopo il ristorante di Roma Nord il frame avrà un elemento in più, come un archivio delle buone pratiche che funzionano, da riusare anche all'estero.
>
> Il frame contiene anche **variabili** con valori: quante persone ci sono nel ristorante (zero persone: forse non si mangia bene; pieno: forse sì). Come una classe Java, contiene anche le **azioni** (chiedi un posto, attendi che arrivi qualcuno): sono **piani**. Invece di costruire ogni volta il piano con [[03 - Risoluzione di problemi mediante ricerca#Algoritmo A* e funzioni euristiche|A\*]] (che magari ti fa sedere al primo tavolo libero, scavalcando chi era in fila: a Roma Nord non funziona), il piano si ricorda, perché è memorizzato in una teoria che è un oggetto logico.

#### Il frame come struttura dati
Secondo la slide (p. 31) e la spiegazione a lezione:
- un frame ha delle **precondizioni** di attivazione (si usa il frame del ristorante se si è al ristorante);
- è una collezione di coppie **slot-filler** (attributo-valore): lo slot è una proprietà che serve, il filler il valore fornito;
- i filler possono avere diversi aspetti (*facet*):
	- un **valore specifico** (quante zampe ha un canide? 4);
	- una **restrizione sul valore**, o un riferimento a un altro frame, ad esempio il padre nella gerarchia: i frame si organizzano in una gerarchia di ereditarietà;
	- un valore di **default** (i cani hanno 4 zampe), che un frame più specifico può sostituire;
	- una **procedura** da attivare per riempire un valore che non si conosce (ad esempio chiedere se c'è un tavolo libero). La slide distingue le procedure attivate quando lo slot riceve un valore (*if-added*) e quando il valore è richiesto (*if-needed*), dette **demoni** o **allegati procedurali**.
- Slot particolari sono **IS** e **IS-A**, che organizzano gerarchicamente i frame in sistemi di frame (dalle slide, p. 31).

In un frame ci sono quindi valori e procedure insieme.

> [!example] Il frame di una stanza d'albergo (slide, p. 32)
> *Hotel room* (specializzazione di *room*, *location: hotel*) contiene *hotel chair*, *hotel phone* e *hotel bed*. *Hotel chair*: specializzazione di *chair*, altezza 20-40 cm, 4 gambe, uso: sedersi. *Hotel phone*: specializzazione di *phone*, uso: chiamare il servizio in camera, addebito sulla stanza. *Hotel bed*: superclasse *bed*, uso: dormire, misura *king*, ha come parte un *mattress* (superclasse *cushion*, rigidità: *firm*).
>
> Entrando in una stanza d'albergo ci si aspetta un letto, non un campo da tennis, e il letto è un letto d'albergo, con i suoi usi (non ci si salta sopra per una serata danzante) e le sue misure *queen* e *king*. Il docente scherza sulla terminologia inglese, che misura i letti con il re e la regina: è una vecchia convenzione, ma conoscendola si usa correttamente il concetto di letto.

Quando si scrive in termini logici la **configurazione iniziale** di un programma si descrivono proprio queste strutture dati: i fatti di base sui concetti, e relazioni che diventano puntatori e riferimenti navigati dall'algoritmo che costruisce le risposte.

#### Frame e logica
I concetti **matematici** ammettono definizioni necessarie e sufficienti: $\mathit{Quadrilatero}(x)\Leftrightarrow\mathit{Poligono}(x)\land\mathit{NLati}(x,4)$ (slide, p. 33). Si può inferire in una direzione (un quadrilatero è una poligonale con quattro lati) e nell'altra (un poligono con quattro lati si può chiamare quadrilatero). I concetti **naturali** raramente le ammettono: la slide propone $\mathit{Uccello}(x)\Leftrightarrow\mathit{Bipede}(x)\land\mathit{Pennuto}(x)\land\mathit{Vola}(x)\ldots$ con un punto di domanda. Per i concetti naturali si distinguono proprietà **necessarie**, che devono essere vere, e proprietà **tipiche**, che non sappiamo se siano vere ma sono altamente probabili.

> [!example] Il ristorante pieno
> Un ristorante pieno fa pensare che si mangi bene, ma non è una garanzia: vicino al Colosseo i clienti possono essere soprattutto turisti che non sanno cosa significhi mangiare all'italiana. Se invece i clienti sono per lo più gente del posto che conosce il ristorante, allora è probabilmente vero. È una proprietà **tipica** di un ristorante pieno, che permette di dire com'è fatto un ristorante tipico e di ragionarci navigando nel grafo.

> [!info] Dalle slide (p. 34): definizioni di prototipi
> Ciò che caratterizza tipicamente un concetto si divide in:
> - condizioni **necessarie** (per $X$ è necessario $Y$): $\mathit{Uccello}(x)\Rightarrow\mathit{Vertebrato}(x)$, $\mathit{Uccello}(x)\Rightarrow\mathit{Bipede}(x)$;
> - condizioni **tipicamente necessarie** (*default*): $\mathit{Uccello}(x)\Rightarrow_{\mathit{Tip}}\mathit{Vola}(x)$, $\mathit{Uccello}(x)\Rightarrow_{\mathit{Tip}}\mathit{Pennuto}(x)$;
> - condizioni **sufficienti** (*criteriali*, $Y$ basta a stabilire $X$): $\mathit{Canarino}(x)\Rightarrow\mathit{Uccello}(x)$, $\mathit{Struzzo}(x)\Rightarrow\mathit{Uccello}(x)$;
> - condizioni **tipicamente sufficienti**: $\mathit{Vola}(x)\land\mathit{Cinguetta}(x)\Rightarrow_{\mathit{Tip}}\mathit{Uccello}(x)$, $\mathit{Pennuto}(x)\Rightarrow_{\mathit{Tip}}\mathit{Uccello}(x)$.
>
> Anche il ragionamento con prototipi è fonte di **non monotonia** (vedi il [[04 - Agenti basati sulla conoscenza#Ragionamento non monotono|ragionamento non monotono]]). A lezione la slide non è stata letta punto per punto: il docente ne ha dato il senso con la distinzione tra proprietà necessarie e tipiche.

### FrameNet
Il linguista **Charles Fillmore** si è chiesto dagli anni '70 cosa siano e come si usino i frame per le **lingue**. Ne è nato un progetto (secondo il docente all'inizio degli anni '90; la slide, p. 35, cita Lowe, Baker e Fillmore, 1998) che ha prodotto una grande risorsa, **FrameNet**: come WordNet è una rete di parole e sensi, FrameNet è una rete di **frame**.

> [!warning] Da verificare
> Nella trascrizione il docente sembra collocare Fillmore e il progetto a **Stanford**; la slide (p. 35) indica come sito `icsi.berkeley.edu/~framenet/`, cioè l'ICSI di Berkeley, dove FrameNet è stato sviluppato (nostra aggiunta).

Numeri detti a lezione: circa 1100-1200 frame, almeno 6000 parole (verbi e nomi dell'inglese) codificate nei frame, e circa 130 000 frasi tratte da giornali inglesi annotate con i frame. Dalla slide (p. 35): FrameNet è una collezione di frasi annotate sintatticamente e semanticamente, organizzata a frame; la semantica è basata sui frame, cioè il significato delle parole scaturisce dal **ruolo** che hanno nella struttura concettuale delle frasi; la conoscenza è strutturata in 16 domini generali (tempo, spazio, comunicazione, cognizione, salute...).

> [!example] Il frame *Killing* (slide, pp. 36-37)
> Descrizione: *A KILLER or CAUSE causes the death of the VICTIM*. I **frame element** (i ruoli) sono:
> - **Killer**: *John* in «John drowned Martha»;
> - **Victim**: *Martha* nella stessa frase;
> - **Means**: «The flood exterminated the rats *by cutting off access to food*»;
> - **Cause**: «*The rockslide* killed nearly half of the climbers» (una frana: c'è una causa invece di un assassino);
> - **Instrument**: «It's difficult to suicide *with only a pocketknife*».
>
> Le **lexical units** (o predicati lessicali) sono le parole che evocano il frame: *annihilate*, *asphyxiate*, *assassinate*, *behead*, *blood-bath*, *carnage*, *crucify*, *decapitate*, *drown*, *eliminate*, *euthanasia*...
>
> Il docente lo collega a un fatto di cronaca recente letto su una testata romana, una donna morta dopo una rissa: chi legge la notizia colloca subito i pezzi nel frame. La vittima è nota, l'assassino non ancora (nella rissa non è stato stabilito), lo strumento probabilmente un coltello. Anche se non sappiamo chi sia il killer, qualcuno o qualcosa ci deve essere stato. Lo schema vale per le notizie come per un film: è universale.

In termini logici si crea un nuovo **evento** (un'istanza di *Killing*), con un killer, una vittima, uno strumento, come nella [[06 - Ontologie e reti semantiche#Reti semantiche|reificazione]] vista la volta scorsa. Il frame è un **template di grafo**: secondo Fillmore la nostra testa è piena di template istruiti dall'esperienza fin da bambini (lo spostamento con un inizio, una fine e una velocità; la compravendita con i soldi, chi cede e chi acquista). Sono come una libreria Java da cui deriviamo gli strumenti per interpretare le notizie.

**Le parole come puntatori.** Come in WordNet le parole puntavano ai synset, qui le parole (le *lexical unit*) puntano ai **frame**: sentire "bagno di sangue", "crocifiggere", "decapitare", "carneficina" fa saltare su il frame *Killing*. *Annihilate* e *behead* non significano la stessa cosa, ma sono chiavi che finiscono nello stesso **bucket**, come una funzione hash: appena se ne trova una, si recupera il frame con tutti i suoi elementi. Il vocabolario non è una lista neutra di termini. Per noi informatici una parola è una stringa e gli algoritmi lavorano sulle stringhe; qui invece la parola va trattata come una **procedura**, un trigger. Secondo il docente è uno dei motivi per cui funziona l'IA generativa: le parole del prompt fanno recuperare pezzi di comportamento evocando ciò che la parola rappresenta nella testa dei parlanti, non come stringa.

> [!example] Il frame *Communication* (slide, pp. 38-39)
> Descrizione: una persona (**Communicator**) produce un oggetto linguistico (**Message**) rivolgendosi a un'altra persona (**Addressee**) su un argomento (**Topic**); ad esempio una mail a qualcuno sull'uscita di domani sera. Lexical units: *communicate*, *say*, *indicate*, *share*, *communication*... Annotazioni:
> - «[Pat]$_{\text{Communicator}}$ communicated [the message]$_{\text{Message}}$ [to me]$_{\text{Addressee}}$»;
> - «[Management]$_{\text{Communicator}}$ should develop and communicate [to all employees]$_{\text{Addressee}}$ [a vision of where the organization is going]$_{\text{Message}}$»;
> - «Videotapes of school activities are useful means of communicating [about work undertaken at school]$_{\text{Topic}}$».

Un sistema che capisce l'inglese dovrebbe riconoscere che una frase sottostà alla teoria della comunicazione e annotare ogni pezzo con il frame element corretto (nella slide, un colore per ruolo): è l'**etichettatura automatica** con FrameNet (*automatic FrameNet labeling*). Il docente propone di provare: scrivere un prompt che chieda a ChatGPT di usare il frame *Communication* di FrameNet e di indicare i ruoli nella frase su Pat; ci si aspetta che risponda che *Pat* è il *communicator* e *the message* il *message*, e secondo il docente lo fa abbastanza bene.

Segue una pausa di cinque minuti.

### Un'applicazione: la dematerializzazione dei verbali medici
Il docente presenta un progetto di due o tre anni fa, chiesto da un'azienda dell'area romana iscritta a Confindustria (slide, pp. 40-44). Si parte da pratiche cliniche scritte nei modelli documentali degli ospedali, in particolare **militari**: verbali delle **commissioni mediche**, con intestazioni diverse, dati del paziente, esiti degli esami, certificati e permessi (l'esempio del docente: se chiedesse al rettore di fare lezione un'ora sola, la commissione medica, visti i documenti, certificherebbe che può farlo), terapie e farmaci. C'è quindi sia l'ambito clinico sia quello amministrativo.

I problemi:
- i **tipi documentali** sono decine: i moduli della sanità militare vanno dagli anni '50 a oggi, per milioni di pagine, e lo stesso ospedale ha usato un modulo fino agli anni '70, poi un altro. Non si può dire alla macchina in quale pixel guardare: deve imparare a separare i template in gruppi (**riconoscimento della copertina**, *cover detector* o *template recognition*, p. 41) e, per ogni gruppo, a localizzare le zone di testo (**text zoning**, p. 42);
- bisogna **trascrivere** il testo: un tempo si chiamava **OCR** (*Optical Character Recognition*), dall'immagine raster fatta di pixel al testo, mantenendo l'ordine dei frammenti e trascurando le parti della pagina senza testo;
- bisogna **analizzare** il testo, estraendo i **metadati** (chi è il paziente, dove si trova, in che anno è stato scritto il documento: i campi che finiranno in un record di un archivio) e le informazioni **cliniche** (di cosa soffre il paziente, cosa chiede, quale terapia gli è stata data).

Sono almeno quattro problemi diversi: classificare i documenti secondo la copertina, localizzare il testo, trascriverlo, analizzarlo. Le zone di una pagina non sono casuali: c'è un'intestazione, una parte anamnestica, una scheda, una valutazione finale, ognuna con un ruolo. Un documento mappato su un template è quindi un **frame**, su cui si ha una teoria di come i medici ci scrivono. Il docente avverte di non guardare il contenuto delle slide, perché sono dati clinici reali.

> [!info] Dalle slide (p. 42): un esempio di zone
> Le zone riconosciute nella pagina sono l'accertamento sanitario (data, medico di fiducia), i **dati anamnestici**, l'**esame obiettivo** e accertamenti interni (lo stato attuale riferito dal paziente) e gli **accertamenti clinici e strumentali esterni** (ad esempio il referto di una risonanza magnetica della colonna cervicale).

#### SNOMED
La conoscenza sta in un'ontologia medica abbastanza famosa, **SNOMED** (slide, p. 43, *SNOMED CT*): un grafo, in particolare una tassonomia, delle concettualizzazioni che stanno sotto la terminologia medica. Le gerarchie di primo livello citate a lezione:
- **Body structure**: l'anatomia (busto, testa, polmoni, arti...), tutti i termini anatomici;
- **Clinical finding**: i **rilievi clinici**, cioè sia le evidenze **anamnestiche** raccolte dal medico nell'intervista (i **sintomi**: "da quanto tempo hai mal di testa?") sia le **diagnosi** (la classificazione delle patologie): sintomi e patologie insieme;
- **Environment or geographical location**: ambienti e luoghi (ad esempio per le malattie endemiche di una zona);
- **Event**: eventi come un incidente o uno stress;
- **Pharmaceutical / biologic product**: i farmaci.

La slide elenca anche altre gerarchie non commentate a lezione (*linkage concept*, *observable entity*, *organism*, *physical force*, *physical object*, *procedure*, *qualifier value*, *record artifact*, *situation with explicit context*, *social context*, *special concept*, *specimen*, *staging and scales*, *substance*). Lo scopo è una **terminologia condivisa**: se un laboratorio italiano scopre qualcosa, i medici tedeschi devono poterlo usare il giorno dopo, e concetti diversi (il docente cita raffreddore e allergia) vanno tenuti separati in tutti i paesi.

#### Annotazione e information extraction
La **metadatazione semantica** annota il testo in accordo con la teoria rappresentata da SNOMED, cioè una teoria di classi e sottoclassi con nomi e definizioni.

> [!example] Un estratto di accertamenti clinici (slide, p. 44)
> - «accentuazione della cifosi fisiologica dorsale» è annotato (in giallo) come **Clinical finding and disorder**: è ciò che il medico rileva analizzando, probabilmente, la lastra;
> - «RX colonna D/L» (in blu) è una **Procedure**, cioè un esame eseguito;
> - «rachide cervicale», «corpi vertebrali», «L4-L5», «L5» (in rosso) sono **Body structure**;
> - «Ceprano», dove si trova lo studio radiologico, è un **luogo**.
>
> Il risultato si può scrivere come un JSON con il testo completo e l'elenco delle coppie stringa-categoria (ad esempio "accentuazione della cifosi fisiologica dorsale" con categoria *clinical finding*).

Solo dopo l'annotazione un sistema software può rispondere a domande come "trovami gli estratti che parlano di una RX alla colonna D/L" o "tutte le visite fatte in un laboratorio di quella cittadina": nel testo grezzo "Ceprano" potrebbe comparire in un articolo su una sagra. Il testo va mantenuto nell'ordine (mescolando le parole di "accentuazione della cifosi fisiologica dorsale" il senso si perde), e le parole sono ambigue anche qui: *cifosi* è un termine medico, *dorsale* no (c'è la dorsale appenninica). Bisogna decidere dove un termine comincia e finisce e a quale concetto si riferisce, come per *Pat* che è il *communicator* in FrameNet, su decine di migliaia di parole diverse. Così si potrà chiedere "dammi le accentuazioni della cifosi" e trovare anche estratti che usano parole diverse: prima di fare un RAG, il docente vorrebbe un "RAG concettuale".

> [!quote] Metadatazione, o information extraction
> Il processo che va dal testo libero, "piatto" e senza semantica, a un testo **annotato** con le categorie di una gerarchia (qui SNOMED) si chiama **metadatazione**, perché aggiunge metadati al testo, oppure, dal punto di vista opposto, **information extraction**: si estraggono pezzi di testo e si associa loro una **tipizzazione semantica**. È un modo di interpretare il testo.

#### Altre applicazioni
La slide a p. 45 elenca altri fenomeni semantici di interesse: **riconoscimento dei topic** (classificazione automatica di documenti, classificazione e instradamento di notizie, gestione delle mail, riconoscimento delle fake news) e **riconoscimento dei tratti emotivi e psicologici** (sentiment analysis e profilazione, raccomandazione di prodotti e CRM, marketing in tempo reale, *brand reputation management*, scienze sociali). A lezione:
- su X non c'è modo di vedere tutto ciò che si è detto sulle recenti manifestazioni giovanili in Francia: bisogna costruirsi un **topic** e classificare i post, il che richiede di capire il testo e di avere conoscenza dell'evento;
- **gestione delle mail**: riconoscere lo spam, o viceversa partire da un concetto e cercare i testi;
- distinguere le notizie **generate dall'IA** da quelle che non lo sono, cosa molto difficile per un lettore: serve l'IA stessa per stimare una probabilità. Il docente racconta di un *reel* in cui un commentatore che conosce dalla radio discuteva, da matematico, una presunta dimostrazione dell'ipotesi di Riemann da parte di OpenAI: sembrava credibile, ma era completamente falso, e l'avviso compariva solo alla fine. Per riconoscerlo serve un modello, un frame, con cui giudicare se una cosa è accettabile.

Infine il docente richiama il [[06 - Ontologie e reti semantiche#Grafi della conoscenza|Knowledge Graph di Google]] (slide, pp. 51-52): il riquadro sul Taj Mahal è il frame con cui il concetto è rappresentato, e ha una semantica, perché il Taj Mahal come monumento è un'espressione artistica e sta in una gerarchia di categorie.

> [!question] Domanda tipica d'esame
> Cos'è un *synset* in WordNet e come si rappresentano i sensi di una parola ambigua? Come si usa la gerarchia degli iperonimi per disambiguare? Cos'è un frame, quali *facet* può avere un filler, e che differenza c'è tra proprietà necessarie e tipiche? Cos'è un frame di FrameNet (frame element, lexical unit)? Cos'è la metadatazione semantica di un testo?
>
> **Traccia** (nostra aggiunta, sugli esempi visti a lezione). *Disambiguare "cardinal" in "the cardinal is a shade of red".*
> 1. Si accendono i quattro synset di *cardinal*: prelato, numero, colore (con *carmine*), uccello.
> 2. Si accendono i synset delle altre parole: *red* e *shade* portano verso *red* e *colour*.
> 3. Per ogni senso si misura la distanza dai sensi delle altre parole: il synset {*cardinal*, *carmine*} ha *red* come iperonimo diretto, mentre prelato, numero e uccello arrivano a *red* solo risalendo fino a nodi molto generali.
> 4. Si sceglie il senso più vicino, cioè più consistente con il resto della frase: il colore. Il senso eredita le proprietà di *red* e *colour*, e una query si potrebbe espandere con *carmine*.
>
> *Tradurre in logica il frame* hotel bed (nostra aggiunta, con la [[06 - Ontologie e reti semantiche#Semantica delle reti semantiche|tabella della lezione 13]]): *superclass* è un arco IS, $\forall x\ \mathit{HotelBed}(x)\Rightarrow\mathit{Bed}(x)$; *use: sleeping* e *size: king* sono archi verso valori, $\forall x\ \mathit{HotelBed}(x)\Rightarrow\mathit{Use}(x,\mathit{Sleeping})$; *part: mattress* è un arco tra classi, $\forall x\ \mathit{HotelBed}(x)\Rightarrow\exists y\ \mathit{Mattress}(y)\land\mathit{Part}(x,y)$. Se *size* è un **default** e non un valore certo, la traduzione classica non basta: servono logiche non monotone, come per il pipistrello Pat.

### Prossimi passi
Nella prossima lezione (il docente chiede di essere svegli, perché oggi la classe gli è sembrata distratta) si vedrà come si rappresentano i **grafi della conoscenza** e soprattutto come nodi e relazioni vengono mappati in **vettori** (gli *embedding*): la semantica logica del grafo viene trasferita nella **geometria**, che permette da un lato calcoli numerici sui testi e dall'altro di restare fedeli alle gerarchie. È il filo che va dalla logica ai grafi, ai vettori e, con il machine learning, alle risposte su problemi semantici. Il docente insiste che serve proprio a chi usa il RAG: chi parte dal fondo senza sapere in che relazione sta con i vettori rischia di usare una libreria senza sapere perché il sistema risponde, cosa che nel software non ci si può permettere.
## Grafi della conoscenza, web of data e rappresentazioni vettoriali
Lezione 16 (25/11/2026): le **tecnologie dei sistemi basati sulla conoscenza**, cioè il passaggio da una teoria logica a strutture a grafo leggibili dalla macchina. Si riprende il *Knowledge Graph* di Google (fonti, scopi, ambiguità), si vedono Wikidata, le triple RDF (l'esempio di Spock), il *web of data* e i *Linked Open Data*, i modi di costruire basi di conoscenza di larga scala e infine il ponte verso il machine learning: rappresentazioni one-hot e distribuite, prodotto scalare e coseno, relazioni come traslazioni ($h+r=t$) ed esempi di vettori appresi da testi. Slide 0044_Logic_and_KR, pp. 46-73.

> [!info] Quale slide
> I numeri di pagina sono quelli del PDF `0044_Logic_and_KR_v1.2.1.pdf` (73 pagine); nella sezione [[06 - Ontologie e reti semantiche#Grafi della conoscenza|Grafi della conoscenza]] della lezione 13 le stesse slide sul Knowledge Graph erano citate dalla versione 2025/26 (pp. 40-46), che qui corrispondono alle pp. 49-55. Il docente dice che per l'ultima parte (i vettori) **non c'è un capitolo del libro**: darà delle letture.

### Dalla teoria logica ai grafi
Il docente apre riassumendo l'idea: da un linguaggio logico si passa a **strutture a grafo**, che sono oggetti *machine readable*, memorizzabili con una tecnologia apposita; ciò che prima si faceva con la risoluzione e la deduzione automatica ora si fa navigando grafi. Costruire un grafo significa descrivere la conoscenza di un dominio: nell'esempio medico visto la volta precedente (i verbali medici e SNOMED, slide pp. 40-44) un sistema che elabora documenti prende i concetti e i loro nomi da un dizionario, cioè da una rappresentazione della conoscenza, e scrive sui testi le **annotazioni** che dicono quali concetti vi compaiono.

Questa tradizione ha generato risorse gigantesche, come il **Knowledge Graph di Google**, che oggi sta implicitamente dietro al motore di ricerca e a **Gemini**, il large language model che ha affiancato (o sostituito) il motore di ricerca: invece di "quattro parole" si fa una domanda in italiano o in inglese e Gemini risponde con sintesi e sommari dei documenti trovati. Questo è possibile perché esistono basi di conoscenza, costruite con le idee della logica per rappresentare la conoscenza, navigabili in modo efficiente *on the fly*. Tra queste:
- le **reti semantiche**, che includono **WordNet** (conoscenza sull'uso delle parole dell'inglese);
- **FrameNet**, un passo avanti: grafi speciali in cui ai nodi si associano proprietà e azioni, cioè i **frame** (slide p. 48, «Esempi di Frame Systems», con FrameNet e Wikidata; p. 47, «Esempi di Semantic Networks», mostra WordNet, Google Knowledge Graph, Freebase e ConceptNet5).

> [!warning] Da verificare
> Nella trascrizione il docente dice che "un linguaggio a frame è quello di LinkedIn, quello che sta dietro ai grafi di Google": è probabile che intendesse **Wikidata**, che la slide p. 48 elenca proprio tra i *frame systems*.

### Il Knowledge Graph di Google
Il Knowledge Graph è l'insieme dei fatti che Google ha messo insieme da **fonti pubbliche**: una rete di concetti che aiuta il motore di ricerca a lavorare e oggi Gemini a rispondere, perché parla di tutto ciò che Google ha visto, indicizzato e formalizzato in un grafo (slide p. 49: per Amit Singhal di Google, «a huge knowledge graph of interconnected entities and their attributes»).

**Fonti e dimensioni** (slide p. 50): Wikipedia; il **CIA World Factbook**, informazioni testuali e pubbliche raccolte per anni dai servizi segreti americani, in cui i fatti erano esplicitati; **Freebase**, un database compilato a mano da organizzazioni non profit sul web, con fatti ad esempio scientifici o geografici. Il grafo ha circa **570 milioni di oggetti** e circa **18 miliardi di fatti** e relazioni: i fatti sono più dei nodi perché descrivono sottografi rilevanti, e il numero di sottografi cresce esponenzialmente.

Perché spendere tanto per mettere i fatti su una macchina? Perché la nostra è una **società fondata sulla conoscenza**: se Google vuole vendere la pubblicità di una pizzeria, deve conoscere *tutte* le pizzerie di tutti i luoghi (non si può sapere tutto di Roma Nord e nulla di Roma Sud, altrimenti a Roma Sud non ti usano). Per diventare uno standard conta la **completezza**.

> [!note] Digressione: Google e Bing
> Secondo il docente la ricchezza delle informazioni estratte da Google in forma di grafo è sempre stata il fattore che ha portato gli utenti a preferire Google ad altri motori: Microsoft non è mai riuscita a sovvertire questo monopolio con Bing, non per antipatia verso Microsoft (il docente usa Windows e Office) ma perché più conoscenza significa più qualità del servizio.

#### Gli scopi del Knowledge Graph
Le slide (pp. 51-53) elencano tre miglioramenti ai processi web, ad esempio Google Search:
- **migliorare la precisione** delle risposte (*find the right thing*, p. 51): "Taj Mahal" sono due stringhe, ma il sistema punta al **monumento** e ne riporta i fatti (quando è stato costruito, l'architetto, dove si trova, con la mappa di Google Maps). C'è una query, c'è un nodo, il nodo ha proprietà che il grafo memorizza; quando la query ha un match preciso con un nodo, invece di restituire solo i documenti che ne parlano Google **scrive ciò che sa**;
- **sintetizzare** (*summaries*, p. 52): dalla pagina di Wikipedia si estrae ciò che finisce nel grafo, ad esempio per **Marie Curie**. Oggi il sommario lo fa Gemini leggendo queste informazioni: confrontando la risposta di Gemini con la pagina Wikipedia corrispondente si vede che ne **sintetizza testualmente il contenuto**. Secondo il docente non sbaglia "non perché è intelligente, ma perché è legato ai dati giusti", e lo fa in tempo reale: da una query banale accede al grafo, estrae i nodi rilevanti e li sintetizza linguisticamente, con titoli, link e i dettagli che caratterizzano quel nodo rispetto agli altri;
- dare **informazione più concettuale e più ampia** (p. 53): per **Matt Groening** (il fumettista che disegna i Simpson) il riquadro dice dove è nato, dove si è formato, quali premi ha avuto, anche se non c'è un match nel testo: è una sintesi di chi è e di cosa lo caratterizza. La slide aggiunge: suggerire nuovi fatti derivati per inferenza e anticipare le domande successive dell'utente, sulla base della sua storia e di quella degli altri utenti.

> [!example] Il Taj Mahal come percezione
> Che cosa c'entra con l'IA? Il Taj Mahal **non è un dato**: è un oggetto del mondo, cioè dell'**ambiente** degli agenti. La stringa "Taj Mahal" è un *percept*, un oggetto percepito che arriva "debolmente" sotto forma di stringa. Tra la stringa e l'oggetto c'è la conoscenza di chi sa che quello è il nome di quel monumento: non la dà il dato né la stringa, ma una **teoria** che tiene tutto insieme (questo è il nome di un concetto monumentale, questa è la sua immagine, questi sono gli altri dati), cioè una teoria logica su come si rappresentano i monumenti. Va saputa prima, altrimenti non si possono scrivere algoritmi che fanno il matching di una stringa su 18 miliardi di relazioni.

**Ambiguità.** Tutti i nomi sono ambigui. "Taj Mahal" è anche un **musicista blues** americano (nella slide p. 51 è nel riquadro *See results about*; il docente ha linkato un reel Instagram di un suo concerto): sono due oggetti del mondo alternativi che rispondono alla stessa query, e Google deve decidere. Se mostra solo il monumento è perché quello è il Taj Mahal più famoso per gli utenti di Google.

**Le prime frasi di Wikipedia** (slide pp. 54-55): molte query si capiscono usando le sole prime frasi delle pagine di Wikipedia, come per **Dieter Fensel** (p. 54). Il docente fa l'esempio di **Oasis**: è una parola inglese, e da sola non dice niente (potrebbe essere un'oasi qualsiasi, "l'oasi dei delfini"); è la prima frase della pagina, «*Oasis is an English rock band*», a dirlo. Sono il grafo e il suo legame con i testi a dare queste informazioni.

> [!info] Dalle slide (p. 55)
> La slide «GKG e Wikipedia — Ma di quali pagine?» mostra il riquadro della **Nazionale di calcio dell'Argentina** dopo la finale del Mondiale 2022 (allenatore, località, soprannome, capocannoniere, stadi, giocatori); l'esempio di Oasis non è nella slide.

### Wikidata
Dietro al Knowledge Graph ci sono le pagine di Wikipedia, e sono stati definiti **linguaggi per rappresentare il grafo**: uno di questi è **Wikidata** (slide p. 56). Per un'entità, ad esempio uno scrittore, si hanno descrizioni testuali, etichette del concetto, e le **proprietà** con le loro **affermazioni** (*statements*).

> [!example] Douglas Adams (Q42), slide p. 56
> La pagina ha un'etichetta (*label*: Douglas Adams), un identificatore (*item identifier*: Q42), una descrizione («English writer and humorist») e gli **alias**. Tra le affermazioni c'è la proprietà *educated at* con valore *St John's College*, a sua volta qualificato da *start time* 1971, *end time* 1974, *academic major* English literature, *academic degree* Bachelor of Arts, più i riferimenti (*references*) che giustificano l'affermazione. Il docente legge *end time* come "quando è schiattato", poi si corregge: è la fine degli studi, perché è il blocco della proprietà *educated at*.

È una struttura **ricorsiva**: le proprietà si danno ai nodi, ma anche ad altre proprietà (la relazione *educated at* ha un suo *start time* e *end time*), scritte con lo stesso linguaggio. In un linguaggio noto la si potrebbe scrivere in **JSON**; la differenza è che i nomi usati (*educated at*) non valgono solo in una struttura, ma sono un **accordo su tutti i nomi**: si definisce un sistema di proprietà di natura **semantica**, come avendo scritto predicati in Prolog che dicono che ogni nodo può avere un predicato *educato presso* il cui argomento è uno o più istituti, ciascuno con le proprietà della relazione. Memorizzata in un grande file, una struttura del genere lascia solo il problema di trovare, data una query, il nodo corrispondente: è il problema dell'**information retrieval**.

```json
{
  "id": "Q42",
  "label": "Douglas Adams",
  "description": "English writer and humorist",
  "educated_at": [
    {
      "value": "St John's College",
      "qualifiers": {
        "start_time": 1971,
        "end_time": 1974,
        "academic_major": "English literature",
        "academic_degree": "Bachelor of Arts"
      }
    },
    { "value": "Brentwood School",
      "qualifiers": { "start_time": 1959, "end_time": 1970 } }
  ]
}
```
(nostra aggiunta: uno schizzo semplificato in JSON dei dati della slide, non il formato reale delle API di Wikidata.)

Nella slide p. 57 («Dal testo di Wikipedia ai grafi») la frase «János Barasits is a human — his gender was male — he was born in 1859 […] — he died in 1935» diventa una serie di affermazioni: *sex or gender* male, *given name* János, *date of birth* 1859, *date of death* 1935. Come in una rete semantica, si potrebbe scrivere che esiste un nodo $n$ e una predicazione che associa $n$ al valore del suo *given name*.

### RDF e triple
Per distinguere la **sintassi** con cui si descrive il grafo dai **nomi** che si possono usare, che devono essere dichiarati in uno schema, è stato introdotto **RDF**: da un lato **RDF Schema**, che dice come sono fatti i nomi delle proprietà, dall'altro una sintassi per scrivere i fatti. In RDF tutto è espresso in forma di **tripla** (slide p. 58):

> [!quote] Tripla RDF
> - **Soggetto**: la risorsa descritta (una persona, un libro);
> - **Predicato** (proprietà): la relazione o l'attributo (es. *hasAuthor*, *worksAt*);
> - **Oggetto**: il valore, un letterale (come `"42"`) o un'altra risorsa collegata al soggetto.

Ad esempio, se il soggetto è un libro, la proprietà può essere l'autore e l'oggetto il riferimento all'autore che soddisfa quella proprietà con il libro.

> [!example] Spock (slide p. 58)
> Spock non è un dato: chiunque abbia visto Star Trek sa che "esiste", è nelle nostre teste come una sorta di mito, un personaggio di fantasia, ma esiste nel mondo e va rappresentato. Si dà un **identificatore univoco** alla risorsa che descrive Spock, una **URI**, che può essere un indirizzo di rete (nella slide `https://it.wikipedia.org/wiki/Spock`). Usare gli indirizzi di rete come identificatori degli oggetti della realtà è come portare l'ambiente web dentro gli agenti: se esiste una URI, l'oggetto esiste ("se stai su Wikipedia esisti"; se non c'è, non se ne può parlare). Tutti quelli che in rete parleranno di Spock si accordano per usare quell'indirizzo, come un indirizzo IP. Il predicato è `ex:homePlanet`, il pianeta di nascita, a sua volta una URI che punta alla descrizione della proprietà; l'oggetto è `ex:Vulcan` (una URI del luogo del web dove si parla di Vulcano) oppure il letterale `"Vulcan"`. La tripla è:
>
> ```turtle
> ex:Spock ex:homePlanet ex:Vulcan .
> ```
>
> Anche le triple hanno un indirizzo e si possono navigare (la slide rimanda a `https://www.wikidata.org/wiki/Q1031803`).

Con il prefisso dichiarato, lo stesso fatto in Turtle (nostra aggiunta: la slide non mostra la dichiarazione del prefisso né lo schema; il namespace è inventato):

```turtle
@prefix ex:   <http://example.org/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

ex:homePlanet rdf:type rdf:Property ;
              rdfs:label "home planet" .
ex:Spock ex:homePlanet ex:Vulcan .
ex:Spock rdfs:label "Spock" .
```

Sotto la slide il docente indica altri due esempi navigabili nel Knowledge Graph: **Tor Vergata** e un secondo che nella trascrizione è "ASTAR" (oggetti difficili da rappresentare: l'università ha una sua fisicità ma è anche un oggetto astratto). Hanno identificatori, quindi esistono nel web e fanno parte della base di conoscenza; il docente invita a fare clic sui link quando pubblicherà le slide.

> [!warning] Da verificare
> Nella slide `v1.2.1` a p. 58 c'è un solo link (Wikidata Q1031803) e non compaiono gli esempi di Tor Vergata e "ASTAR"; il docente potrebbe aver mostrato una versione diversa. Non è chiaro a cosa si riferisca "ASTAR".

#### Triple (head, relation, tail)
In questo formato i nodi sono o **generatori** di relazioni (i soggetti), o informazioni sulle proprietà, o **oggetti** (i *filler*). Tutta la struttura del grafo è espressa in triple (slide pp. 59 e 65):

> [!quote] Conoscenza in grafi
> - Nodi ↔ entità (*Miami*, *Jane*, …); archi ↔ relazioni (*\_born\_in*, *\_child\_of*).
> - Fatti: $(\mathit{head}, \mathit{relation}, \mathit{tail})$, con *head* l'entità soggetto, *relation* il tipo di relazione, *tail* l'entità oggetto.
> - KG esistenti: **WordNet** (KG linguistico, lessico computazionale) e **Wikidata** (*world DBs*).

> [!example] La famiglia di Patti (slide p. 59)
> Si può dire che Patti è figlia di Mom (*\_child\_of*), come John, che Patti è nata a Miami e che Mom è nata ad Austin: la relazione *\_born\_in* è la stessa. Con fatti come questi si costruiscono i blocchi che Google mostra. Come decidere quali mostrare? Con la **semantica**: se qualcuno ha descritto che cosa significa *born in*, ci si può ragionare sopra. Ogni teoria logica dà un predicato su cui ragionare, se si ha una teoria di quel predicato (che cosa significa *figlio di* o *nato a*).

Le stesse triple come fatti Prolog, con una regola che usa la teoria del predicato (nostra aggiunta; il grafo della slide ha anche archi tra Jane, Miami e Mom che qui non sono riportati):

```prolog
child_of(patti, mom).
child_of(john, mom).
born_in(patti, miami).
born_in(mom, austin).

% due persone sono fratelli se hanno lo stesso genitore
sibling(X, Y) :- child_of(X, P), child_of(Y, P), X \= Y.
```

### Web of data e Linked Open Data
Questo non vale solo per Wikipedia: chi produce dati può usare Wikipedia (e il suo grafo) come **deposito di URI** già note. Chi scrive un saggio su Spock può puntare a quelle URI. Sono state così costruite tante risorse che si **puntano reciprocamente** con un linguaggio universale: è come se il web, con il contributo di tutti, costruisse in forma relazionale un enorme deposito di ciò che si sa. Questo si chiama **web of data**, e **LOD** (*Linked Open Data*, slide p. 61, `https://lod-cloud.net`) è l'iniziativa che mette insieme questi dataset. Al centro c'è **DBpedia**, il grafo estratto da Wikipedia, che collega tutto; tra i nodi c'è anche **WordNet**, con le sue rappresentazioni per circa 122 000 termini (slide p. 24), legati a DBpedia. Chi pubblica dati aderendo a questo formalismo li rende subito collegabili: **essere open significa aderire al formalismo**.

Il vero problema sono i **duplicati**: organizzazioni che lavorano indipendentemente possono avere la stessa sintassi senza che si sappia se parlano delle stesse cose, cioè se le differenze riguardano due concetti diversi o due **prospettive** sullo stesso concetto. Il docente insegna all'università, ma immaginando che sia stato anche calciatore, qualcuno potrebbe descriverlo come ex calciatore: risorse diverse danno descrizioni diverse della stessa persona. Conviene usare gli **stessi identificatori**, anche se i sistemi di proprietà sono eterogenei.

#### Dall'ipertesto al web semantico
La storia (slide p. 60, «Web of Data», con l'articolo di Vannevar Bush «*As We May Think*», 1945):
- **ipertesto**: un documento navigabile al suo interno (in Word, facendo clic su una voce del sommario si scende al paragrafo): il testo non va più da sinistra a destra ma è un **grafo** di sezioni e sottosezioni;
- **ipermedia**: si aggiungono oggetti multimediali (un video incorporato in un documento Word o in una pagina web), cioè un grafo di porzioni multimediali che si puntano a vicenda;
- **Web**: questi oggetti si impacchettano in HTML e diventano raggiungibili in una rete di calcolatori;
- **Semantic Web**: se per ogni pagina si definisce una teoria che ne fa un nodo con le sue proprietà (come per Wikipedia), si ottiene una versione del web **dotata di semantica**: la logica associa una semantica alle singole risorse, ad esempio dicendo di cosa parla un video o distinguendo la pagina di un articolo scientifico dal portale di un influencer (la slide indica anche le *Semantic Annotations*);
- **LOD / Web of Data**: il Semantic Web ha incluso i social media, e oggi si arriva a un web di dati in cui circolano anche i segnali dei dispositivi interconnessi (nella trascrizione "internet of space", probabilmente *Internet of Things*). Avere una teoria semantica di ciò che è interconnesso permette di sviluppare agenti intelligenti che usano il web e le informazioni linguistiche.

> [!note] Digressione: la responsabilità del tecnico
> Il docente nota che quasi nessuno in aula conosceva questa storia, pur vivendo in una società completamente informatizzata. Le azioni degli informatici entrano in questo ecosistema: chi costruisce una *killer application* (l'esempio dei droni) ne è responsabile, non si può dire "faccio solo l'informatico". Un algoritmo che legge Wikipedia può creare nodi **falsi** (Spock nato sulla Terra invece che su Vulcano: falso non solo per noi ma nella storia di Star Trek); qualità ed efficienza dell'informazione che circola sono problemi di un quadro **socio-tecnico**. Chi sa far funzionare la tecnologia cambierà politicamente il mondo più di chi studia scienze politiche; il docente stesso dice di aver contribuito, facendo ricerca in IA, a strumenti che oggi diventano problematici.

Il docente invita a dare un'occhiata al sito del LOD: sono organizzazioni federate, spesso con fondi pubblici. Molti dati vengono dalle **regioni**, ad esempio le misure ambientali di inquinamento delle regioni europee e italiane; se sono open, quindi interoperabili, ci si possono costruire applicazioni, ad esempio per informare i cittadini sulla qualità dell'aria.

### Costruire basi di conoscenza di larga scala
Dopo l'avvento del web servono basi di conoscenza con **milioni di nomi**: più contenuti ci sono nel web, più nomi servono. Una parte dell'IA si è chiesta come costruirle velocemente, cioè come **automatizzare** il passaggio dai dati grezzi, rumorosi e per lo più inutili di migliaia di pagine a distillati di oggetti in relazione, con una semantica logica su cui ragionare. Il docente lo chiama **sviluppo** o **acquisizione** della conoscenza. I modi principali (slide p. 62):
- **crowdsourcing dagli esperti di dominio** (openCyc, SNOMED): intervengono gli umanisti, ad esempio i lessicografi (WordNet è stato scritto da esperti umani), o i medici, che hanno scritto SNOMED, la base di conoscenza medica;
- **crowdsourcing da web surfer non specializzati** (Freebase, Wikidata): utenti che leggono le pagine e distillano pezzi del grafo come fatti che si trovano ricorrentemente. Passare dall'HTML, fatto di tag e scritte, a nodi e relazioni non è banale, e il risultato è **rumoroso**: bisogna accorgersi che una tripla $x\ r\ y$ e una $\tilde x\ \tilde r\ \tilde y$ scritta in un'altra lista dicono la stessa cosa ("Roberto Basili è nato a Roma" e "Mr. Basili born in Rome"). Gli identificatori non sono affatto identificatori, perché l'oggetto del mondo è sempre lo stesso, la persona in carne e ossa e Roma; se un agente pensa che siano due persone diverse sbaglia, perché nella realtà non è vero;
- **giochi interattivi** (ConceptNet): giocando le persone danno risposte che generano i fatti;
- **sviluppo automatico da basi di dati relazionali** (data mining): ad esempio i dati ISTAT sui comuni. Le basi di dati relazionali hanno già una forma relazionale e la semantica del modello entità-relazione è **esplicita**, quindi gran parte del grafo si ottiene direttamente;
- **compilazione automatica da dati semi-strutturati** (Google Knowledge Graph, DBpedia): i database non bastano, perché nel mondo c'è più di quanto ci sia nei database. Si leggono le pagine web e si impara a scrivere fatti e informazioni relazionali nel grafo: è l'idea di Google, in cui un agente intelligente produce **candidati** e poi li **unifica**, decidendo che due $x$ sono la stessa entità, due $r$ la stessa relazione, due $y$ la stessa entità. Nel Knowledge Graph di Google c'è molto rumore, ma così si è scalato su tutte le pagine trovate e gran parte del grafo è stata validata; su Wikipedia gli utenti possono anche modificare e segnalare le informazioni inaccurate;
- **costruzione completamente automatica da dati non strutturati**: una banca con i suoi documenti, un'università con le slide dei corsi. Lavorare automaticamente sulle slide per generare pezzi del grafo è ciò che si fa oggi, con il **machine learning**. La slide cita machine learning su testi, immagini e video (Deepdive, openIE), *information extraction* (riconoscimento, classificazione e *linking* delle entità) e strumenti di IA generativa che leggono ed estraggono conoscenza strutturata in JSON, **RDF** o **OWL**.

Esempi del docente: creare dei record sullo stato di salute di un'azienda leggendo i suoi documenti fondamentali e popolando la base di conoscenza in modo automatico; archiviare i paper scientifici di una disciplina aggiungendo le loro informazioni concettuali. La slide p. 63 aggiunge che le basi di conoscenza non sono certo complete, e l'automazione della loro estensione e del loro popolamento (*KB completion*) è diventata uno dei compiti dell'IA.

> [!info] OWL
> OWL compare solo in questo elenco della slide p. 62, come formato di uscita degli strumenti generativi; a lezione non è stato spiegato.

### Dalla deduzione all'apprendimento
L'ultima parte del corso è sul machine learning, che non nega il valore della logica: la riproduce non per fare deduzione, ma per **prendere decisioni sui dati** secondo la logica, con un'altra matematica:
- da una parte la matematica della **deduzione**: linguaggi logici, la risoluzione (Robinson), la prova della correttezza dei teoremi; le basi di conoscenza logiche viste finora sono il calcolo proposizionale, il calcolo dei predicati (con quantificatori e variabili) e Prolog, sottoinsieme del primo ordine;
- dall'altra **macchine numeriche**: le reti neurali usano **rappresentazioni vettoriali** della conoscenza.

Entrambi i formalismi vogliono rappresentare **la stessa cosa**: il mondo là fuori è lo stesso, non c'è contrapposizione. Si sarà bravi con i vettori quanto si riuscirà a essere, come nella logica, **corretti** e **completi**: come insegnato al primo anno per l'inferenza con i tableaux, non si devono introdurre falsi teoremi e ogni teorema deve avere un modo di essere derivato. Queste proprietà non si perdono, ma si vogliono in un formalismo numerico: non più simboli come $\forall x$, ma numeri. Il problema è come mettere nei numeri reali i grafi, che sono oggetti **discreti**.

### Rappresentazioni vettoriali
#### Rappresentazione one-hot
Si prende un dizionario (ad esempio il proprio WordNet) che presenta un insieme di parole; ogni parola ha il suo nome scritto e degli **alias**, cioè, nei termini di WordNet, i **synset**: parole diverse che significano la stessa cosa (l'esempio della volta precedente: *compagnia*, *azienda*, *impresa*, *firma*, intercambiabili per il concetto di organizzazione che sta sul mercato). Il simbolo IBM **denota** un oggetto del mondo, l'impresa International Business Machines; nel calcolatore va associata una rappresentazione interna. La più semplice è la **stringa** ("IBM"), ma già "International Business Machines" non si riconosce come la stessa cosa: tutti gli alias sono stringhe da considerare equivalenti.

Una seconda rappresentazione, **vettoriale**: un vettore lungo quanto il dizionario, con 1 nella posizione della parola e 0 altrove.

> [!quote] Rappresentazione one-hot (tradizionale, relazionale e discreta)
> Dato un dizionario di $n$ parole, la parola $w_i$ è rappresentata dal vettore di $\mathbb{R}^n$ con 1 nella posizione $i$ e 0 in tutte le altre. Ogni dimensione corrisponde a una parola: la "caratteristica" è la parola stessa.

> [!example] Un dizionario di due parole
> Con $n=2$ ci sono solo due dimensioni, $w_1$ e $w_2$, e i punti del piano cartesiano con coordinate 0/1 sono quattro: $(1,0)$ rappresenta $w_1$, $(0,1)$ rappresenta $w_2$, $(1,1)$ un documento o una query in cui compaiono entrambe le parole (ad esempio "Cina" e "Pechino"), $(0,0)$ nessuna delle due.

**Similarità.** Per rappresentare la conoscenza si vorrebbe poter dire quanto Pechino e Cina si somigliano (**similarità semantica**): usando "boa" si pensa al serpente, non ai teoremi, e si vuole una distanza più grande. La metrica di base, da cui si costruiscono anche norma e distanza tra punti, è il **prodotto interno** (prodotto scalare):

$$\mathit{sim}(x,y)=x\cdot y=\sum_{i=1}^{n}x_i\,y_i$$

Il prodotto si comporta come un **AND**: se uno dei due fattori è zero, il termine è zero (a differenza della somma, che è un OR). La semantica è "dimmi se almeno una delle dimensioni della descrizione va d'accordo". Con i vettori one-hot $(0,1)\cdot(1,0)=0\cdot1+1\cdot0=0$: i vettori della base sono i **versori**, tra loro **ortogonali** (proiettati in sottospazi indipendenti), e ogni vettore è combinazione lineare dei versori. Quindi due parole diverse hanno sempre similarità zero (slide p. 64: $\mathit{Sim}(\mathit{Beijing},\mathit{China})=0$).

Uno studente chiede conferma che ogni dimensione rappresenti una parola: sì, e dato un vettore si sa di quale parola si tratta, perché basta cercare la posizione nel dizionario. I problemi sono due:
- i **sinonimi**: partendo dalle stringhe, stringhe diverse danno vettori diversi; si vorrebbe invece far collassare i sinonimi nello stesso vettore, il che richiede un'interpretazione a priori;
- l'**ortogonalità**: non va bene che *compagnia*, *impresa* e *azienda* siano ortogonali.

#### Rappresentazioni distribuite (dense)
> [!quote] Rappresentazione distribuita
> A una parola non corrisponde un solo 1, ma un insieme di **caratteristiche** (*feature*) $x_1,\dots,x_n$ con valori reali $w_i$ che **pesano** l'importanza di quella caratteristica per quella parola. La parola è descritta dall'insieme delle caratteristiche che possiede e dall'intensità con cui le possiede.

> [!example] Pechino e Cina (slide p. 64)
> Se una dimensione indica le **nazioni**, per Pechino il peso $b_1$ è basso (Pechino non è una nazione) ma non nullo (come capitale ha a che fare con una nazione); per Cina il peso $c_1$ è alto. Nella slide:
> $\mathit{Beijing}=[b_1,0,0,b_4,0,b_6,0,0,b_9,0,0,\dots]$, $\mathit{China}=[0,c_2,c_3,c_4,c_5,0,0,0,c_9,0,0,\dots]$, quindi $\mathit{Sim}(\mathit{Beijing},\mathit{China})=b_4c_4+b_9c_9\neq0$: contano solo le dimensioni condivise.

È una teoria che dice quali proprietà hanno le parole del mondo e con quale intensità, come la bisettrice del primo quadrante è il luogo dei punti con la proprietà $x=y$. I vettori si leggono come **direzioni**: due vettori si somigliano quando le loro direzioni quasi coincidono, e hanno similarità zero quando sono ortogonali. Il prodotto scalare dipende però dalla norma; per una misura veramente **angolare** si normalizza:

$$\cos(x,y)=\frac{x\cdot y}{\lVert x\rVert\,\lVert y\rVert}$$

Angoli simili danno un coseno vicino a 1, vettori ortogonali un coseno 0. Per questo si vogliono rappresentazioni **dense**.

#### Relazioni come traslazioni: $h+r=t$
Tornando ai grafi: Patti, Jane, Austin, John, Mom sono parole, e ogni rappresentazione della conoscenza si può portare in una rappresentazione densa. Per rappresentare la tripla $(h, r, t)$ geometricamente, $h$ e $t$ sono due nodi, cioè due vettori, e la **relazione è una trasformazione**: se $r$ è *born in*, applicandola a un'altra entità $h'$ ci si sposta lungo la stessa direzione e si arriva al luogo dove $h'$ è nata. Le relazioni sono trasformazioni sui vettori, i vettori sono rappresentazioni dei concetti.

> [!quote] Dalla logica alle rappresentazioni quantitative (slide p. 66)
> Per ogni tripla $(\mathit{head}, \mathit{relation}, \mathit{tail})$ la relazione corrisponde a una **mappatura** dalla head alla tail. L'obiettivo del **learning** nello sviluppo delle basi di conoscenza di larga scala è l'apprendimento della logica (vettoriale) delle relazioni $r$ in modo che, al variare di $h$ e $t$, si abbia sempre
> $$\mathbf h+\mathbf r=\mathbf t$$

(nostra aggiunta: è l'idea del modello **TransE**, Bordes et al., 2013; a lezione il nome non è stato detto. Il docente parla di "trasformazione lineare", la slide di una somma, cioè una traslazione.)

Il docente nota che questa è una cosa che "Russell e Norvig mica hanno scritto": è il passaggio dalla matematica della logica deduttiva a quella dell'**apprendimento** e dell'**ottimizzazione**. Bisogna infatti **apprendere** i vettori: qual è la dimensione giusta dello spazio, e quali valori $x_1,\dots,x_n$ dare a ogni entità (Miami, John, IBM, Roberto Basili, Oasis) perché i punti, con le relazioni, permettano di dedurre qualcosa di utile. Non interessa il vettore di Oasis in sé, ma una matematica con cui descrivere vettorialmente **tutte** le rock band: serve un meccanismo di **apprendimento della rappresentazione** che funzioni su ogni nodo. È ciò che succede con il web: i dati proliferano, la conoscenza scritta a mano non riesce a starci dietro (ci sono più fatti nella realtà di quanti se ne possano codificare), e il tema diventa usare i dati per costruire la conoscenza. Una tripla nodo–relazione–nodo ha allora un supporto digitale, il vettore, su cui gli algoritmi possono agire: leggendo "gli Oasis a Manchester a dicembre 2026" si capisce che non si parla di un'oasi qualsiasi ma della band di Manchester, e lo si sa solo grazie alla conoscenza.

Nell'idea di **Geoffrey Hinton** e di chi lavorava sulle reti neurali, questi vettori sono come le **attivazioni neurali** del cervello: leggendo si fissano i concetti, e quando arrivano le parole li richiamano e li attivano.

#### Parole ambigue e sottospazi
Uno studente chiede se una parola con più significati abbia più vettori o uno solo. Il docente risponde con la dimensione dello spazio: con centinaia di migliaia di parole e vettori di 10 000 numeri a 64 bit la memoria esplode, quindi $n$ è vincolato (in genere si usano spazi di circa 1000 dimensioni). Il vettore di una parola è **unico** in $\mathbb R^n$, ma ci sono moltissimi **sottospazi**, e proiettando il vettore in un sottospazio se ne ottiene una versione leggermente diversa. L'ipotesi è che esista un sottospazio in cui la proiezione rappresenta il senso 1 della parola e un altro in cui rappresenta il senso 2.

> [!example] Boa
> "Boa" ha un sottospazio con le caratteristiche degli animali (il serpente) e uno con quelle degli oggetti fisici marini (la boa di segnalazione). Nel prodotto scalare $\mathbf{boa}\cdot\mathbf{jungle}$, il vettore di *jungle* ha per sua natura componenti nulle su tutto ciò che riguarda il mare: le componenti marine si annullano e resta il senso del serpente. Una parola da sola dice poco, ma **nel suo contesto** esprime la semantica di quel contesto ed è facile da trattare vettorialmente.

Non è un caso che le reti neurali siano **matrici**: proiettare un vettore in un sottospazio significa applicare una matrice, e le moltiplicazioni tra gli strati di una rete neurale funzionano da proiezioni, dentro lo stesso spazio o tra spazi di dimensione diversa (se il primo strato ha 100 neuroni e il secondo 80, le attivazioni passano da $\mathbb R^{100}$ a $\mathbb R^{80}$). Ogni trasformazione deve preservare il significato.

#### Geometria e semantica: esempi di vettori appresi
> [!example] Analogie (slide p. 67, «Geometria e Semantica»)
> - **Maschile–femminile**: lo spostamento da *man* a *woman* è circa lo stesso che da *king* a *queen*: la differenza è la "inversione di genere";
> - **tempo verbale**: da *walking* (forma progressiva) a *walked* (passato) c'è un vettore; seguendo uno spostamento simile da *swimming* si arriva, non in modo perfettamente parallelo, nella regione di *swam*;
> - **nazione–capitale** (solo nella slide): Spain–Madrid, Italy–Rome, Germany–Berlin, Turkey–Ankara, Russia–Moscow, Canada–Ottawa, Japan–Tokyo, Vietnam–Hanoi, China–Beijing, con segmenti quasi paralleli.

Questi vettori **non sono stati scritti a mano**: sono stati appresi da una rete neurale leggendo come gli inglesi usano le parole, con un algoritmo **non supervisionato** (a lezione si vedrà più avanti, dopo aver introdotto le reti neurali, come si generano). Non si dice nulla al sistema; poi si osserva che, partendo da *walking* e cercando lungo la direzione del passato, si trova la forma *past tense*: il significato è stato preservato. È come in fisica: si ipotizza che il fenomeno segua certe leggi e poi si fanno le misure, perché non lo si può dimostrare a priori. L'apprendimento è non supervisionato ma **linguisticamente informato**, perché parte da testi scritti dalle persone.

Per questo i chatbot rispondono bene: se si chiede di "boa" rispondono che può essere l'una o l'altra cosa, e se si precisa il contesto rispondono di conseguenza. Il **prompt** serve ad aggiungere **contesto**, che logicamente è un **vincolo** sulla dinamica vettoriale delle scelte del modello: quando si dice che il modello "ha allucinato", a volte è perché non gli si è data l'informazione, pensando che una parola significhi solo ciò che abbiamo in mente noi.

Uno studente osserva che con l'aritmetica dei vettori non si ottiene esattamente il punto cercato, ma un concetto vicino: il docente conferma, si ragiona sulla **regione di spazio**, non sul punto esatto.

> [!example] *king is to queen as father is to what?* (slide p. 68)
> Con la query "king queen father" le parole con coseno più alto sono *mother* (0.698), *husband* (0.553), *sister* (0.552), *her* (0.548), *grandmother* (0.529), *wife* (0.526), *parents* (0.512), *daughter* (0.509): tutte legate alle persone, e la più vicina è quella giusta.

> [!example] I vicini di SQL (slide pp. 68-69)
> La rappresentazione di *sql* (come nome, `sql::n`, perché in inglese si usa anche come aggettivo) in uno spazio di mille dimensioni, con le 20 parole più vicine per similarità del coseno: linguaggi di programmazione (*python*, *c++*, *java*, *perl*, *php*, *tcl*, *vb*, …), *mysql* e *postgresql* (varianti "dialettali" di SQL), *xml*, *xslt*, *jdbc*, *apache*, *debugger*, *runtime*… I linguaggi procedurali sono più vicini tra loro che a SQL e formano un gruppo (le linee verdi). Il grafico proietta nel piano vettori a mille dimensioni, quindi le distanze disegnate non sono fedeli: conta l'**orientamento**. A lezione il dizionario è di circa 135 000 parole d'uso frequente; mostrando 200 vicini invece di 20 il grafo si riempie.

Il docente sottolinea che non ha scritto una riga di codice per ottenere questo: è una **proprietà emergente**. C'è una conoscenza **tipologica**: sta emergendo una relazione **IS-A**, cioè una regione dello spazio che contiene vettori dello stesso tipo (i linguaggi di programmazione), con qualche intruso da togliere (*debugger*, IDL, Tcl/Tk, quest'ultimo usato per le interfacce verso il 2007-2008). Poiché il risultato si ottiene con il prodotto scalare, c'è un **sottospazio** delle mille dimensioni che tiene insieme questi oggetti; non si sa che cosa c'è in ogni singola dimensione, ma guardando gli oggetti insieme si trova il sottoinsieme di dimensioni in cui interagiscono ("le qualità dei linguaggi di programmazione"). È conoscenza *data driven*, con due vantaggi rispetto a quella scritta a mano: tempi di sviluppo enormemente ridotti e un oggetto matematicamente usabile per prendere decisioni.

Alla domanda se ci sia un sottospazio per ogni relazione, il docente risponde di no: le relazioni emergono, a volte non sono valide e sono rumore; non si cerca di riprodurre una base di dati. Cercare i 20 vicini di una parola è come espandere la **frontiera** al primo livello in una ricerca greedy: i punteggi (0.83, 0.76, …) servono a ordinarla, come un'**euristica**.

> [!example] *London is to England as Berlin is to what?* (slide pp. 70-71)
> Con la query "london england berlin" si fa una combinazione lineare dei tre vettori, ci si sposta nello spazio e la parola più vicina è *germany* (0.522), seguita da *prussia*, *austria*, *saxony*, *bohemia*, *westphalia*, *italy*: anche le altre riguardano la Germania. I vicini del solo *london* (p. 71) si raggruppano da soli: le città industriali (*manchester*, *birmingham*, *bristol*, collegate tra loro), i quartieri di Londra (*kensington*, *hammersmith*), e poi *city*, *york*, *greenwich*, *oxford*, *brighton*. "Ha preso proprio tutto bene senza un intervento": nei vettori c'è conoscenza.

> [!warning] Da verificare
> A lezione il docente dice di aver elaborato "tutta Wikipedia in inglese"; il nome del file nel visualizzatore delle slide pp. 68-71 (`uk_wak_output_data_…`) fa pensare invece al corpus ukWaC (web britannico). Non è chiaro quale corpus sia stato usato.

#### La conoscenza serve sempre
La storia è stata: si pensa a che cosa significa conoscenza, si inventano rappresentazioni numeriche, si inventano modi per costruirle, e poi si usano; ma il fondamento resta il **ragionamento** e la **semantica**. Quando si legge l'operato di un agente bisogna chiedersi quale conoscenza sta usando per rispondere; se non ci si riesce, o non si sa nulla del dominio (come chiedere al medico perché ha prescritto proprio quel farmaco e doversi fidare) oppure non si controlla l'agente. Chi si fa fare qualcosa da un agente deve sapere quale conoscenza serve per risolvere il problema e capire se l'agente la possiede: **sotto un modello di machine learning c'è sempre un modello logico**.

> [!info] Dalle slide (pp. 72-73, «SummarAIzing»), solo citate a lezione
> - La logica consente un approccio **modulare**: le basi di conoscenza dei singoli ambienti si compongono in una KB complessiva che preserva le conoscenze locali; questo spinge verso modelli generali e portabili, le **ontologie**, basate sul consenso trasversale a più domini.
> - Le **reti semantiche** sono formalismi agili per basi di conoscenza grandi, facilitano sussunzione e classificazione e hanno un'interpretazione logica diretta, ma i programmi le usano spesso in modo improprio (confondendo IS, $\subseteq$, e IS-A, $\in$) e le eccezioni introducono **non monotonia** (default).
> - I **frame** sono una famiglia speciale di reti che coglie i vantaggi del ragionamento tassonomico e dei default.
> - Due modelli semantici molto usati in NLP (ad esempio nel dialogo uomo-macchina come Alexa): **WordNet**, modello di lessico mentale per i sensi delle parole, e **FrameNet**, sistema lessicalizzato di situazioni (frame).

> [!question] Domanda tipica d'esame
> Cos'è un grafo della conoscenza e a cosa serve a un motore di ricerca? Com'è fatta una tripla RDF? Scrivi in triple la frase «Patti è figlia di Mom ed è nata a Miami». Perché una rappresentazione one-hot non basta a misurare la similarità tra parole, e come la risolvono le rappresentazioni distribuite? Cosa significa $h+r=t$?
>
> **Traccia.** Un KG è un insieme di entità e relazioni (570 milioni di oggetti e 18 miliardi di fatti per Google) che serve a disambiguare le query, sintetizzare e suggerire informazioni. Una tripla RDF è (soggetto, predicato, oggetto), con URI per soggetto e predicato e una URI o un letterale come oggetto:
> ```turtle
> ex:Patti ex:childOf ex:Mom .
> ex:Patti ex:bornIn  ex:Miami .
> ```
> In one-hot, con un dizionario $(\mathit{Beijing},\mathit{China})$: $\mathit{Beijing}=(1,0)$, $\mathit{China}=(0,1)$, $\mathit{Beijing}\cdot\mathit{China}=1\cdot0+0\cdot1=0$: parole diverse sono sempre ortogonali, anche se sinonime. In una rappresentazione densa, ad esempio (nostra aggiunta, valori inventati) $\mathit{Beijing}=(0.2, 0.9)$ e $\mathit{China}=(0.9, 0.4)$ su dimensioni "nazione" e "Asia", il prodotto è $0.18+0.36=0.54$ e il coseno $0.54/(\sqrt{0.85}\cdot\sqrt{0.97})\approx0.60$: le parole risultano simili. $h+r=t$ significa che ogni relazione è una traslazione appresa nello spazio vettoriale che porta la head nella tail, per tutte le coppie (es. $\mathbf{king}-\mathbf{man}+\mathbf{woman}\approx\mathbf{queen}$).

### Prossimi passi
Il tema dei vettori tornerà quando si farà il **machine learning**; il docente aggiungerà alle slide la sintesi e una citazione dei lavori sui vettori.

> [!warning] Da verificare
> Nella trascrizione: "dalla prossima settimana facciamo la scena" (incomprensibile): forse dalla settimana successiva inizia il machine learning. **Venerdì** viene il docente per un'esercitazione su **Prolog e WordNet**: WordNet è un grafo, e si scriveranno algoritmi di navigazione sul grafo. Faranno parte di uno degli esercizi da consegnare: scegliere una parola *seed* e trovarne proprietà semantiche navigando WordNet, eventualmente anche manipolando vettorialmente il concetto con le librerie che forniscono i vettori.
## Esercizi in Prolog: WordNet, Wumpus e sensi delle parole
Lezione 17 (30/11/2026): la prima parte è una discussione degli esercizi in Prolog. Si vede come interrogare **WordNet** per parola o per synset e risalire le catene di iperonimi (l'esercizio 3.3 e il predicato che raggruppa gli antenati), come separare in Prolog la memoria dell'**agente** da quella dell'**ambiente** nel Wumpus, e infine l'ultimo esercizio sui sensi attivati dalle parole di una frase. Da qui si passa alle grammatiche libere dal contesto e all'**ambiguità** dei sensi, che porta verso l'apprendimento automatico.

> [!warning] Slide da integrare
> Per questa lezione non ci sono slide: la nota è ricavata dalla registrazione. Il testo dell'esercizio su WordNet è il laboratorio `Laboratorio_WordNet_template_compilato.pdf` (C. D. Hromei, 2026-27, 18 pagine, pubblicato sul sito del corso tra le «Novità»), riassunto qui sotto. L'esercizio sul Wumpus in Prolog è a p. 14 di `Esercizi di FOL.pdf`. Le slide su WordNet sono in `0044_Logic_and_KR_v1.2.1.pdf`, pp. 24-29 (non mostrate in questa lezione).

> [!info] Il laboratorio su WordNet (dal PDF del laboratorio)
> **Obiettivi** (p. 2): esplorare i significati delle parole e le relazioni lessicali, interrogare WordNet con SWI-Prolog, ricavare sinonimi e definizioni dai SynsetID, costruire gerarchie con definizioni ricorsive, misurare la similarità tra sensi, fare inferenze tra azioni e ragionare sull'ambiguità. **Setup** (p. 3): SWI-Prolog (o SWISH online), il file `mini_wordnet.pl` fornito oppure il database completo di WordNet in Prolog (repository `ekaf/wordnet-prolog`, ramo `WNprolog-3.1`), un file di lavoro `lab_wordnet_<COGNOME>.pl` che carica il database con `:- consult('wordnet.pl').`. **Predicati disponibili** (p. 6): `s(ID, W_Num, Parola, Tipo, Senso, Freq)` (parole e synset), `g(ID, Definizione)` (glossa), `hyp(ChildID, ParentID)` (iperonimia, *is-a*), `ent(ID_Verbo1, ID_Verbo2)` (*entailment* tra verbi).
>
> | Esercizio | Predicato da implementare | Cosa fa |
> | --- | --- | --- |
> | 1.1 | `sinonimi(Parola, SyntCat, ListaSinonimi)` | le altre parole degli stessi synset, gestendo la polisemia |
> | 1.2 | `spiega(Parola)` o `spiega(Parola, SyntCat)` | le glosse di tutti i sensi della parola |
> | 2.1 | `genitore(Parola, SyntCat, Genitore)` | l'iperonimo diretto (più sensi, più genitori) |
> | 2.2 | `iperonimo(Parola, SyntCat, Antenato)` | iperonimi a qualunque profondità, con una regola ricorsiva; cosa succede alla radice *entity*? |
> | 2.3 | `catena_iperonimi(Parola, Synset, ListaIper)` | la catena dal concetto alla radice, es. dog → canine → carnivore → placental → mammal → vertebrate → chordate → animal → organism → entity; come gestire sensi e percorsi alternativi |
> | 3.1 | `fratello(A, B, SyntCat)` | co-iperonimi: stessa categoria, parole diverse, stesso genitore diretto |
> | 3.2 | `lcs(Parola1, Parola2, SyntCat, AntenatoComune)` | *Least Common Subsumer*, il primo antenato comune nelle due catene (gatto e cane: carnivoro; gatto e cucchiaio: entità fisica) |
> | 4.1 | `implica(AzioneA, AzioneB)` | implicazione tra verbi con `ent/2` (russare implica dormire) |
> | 5.1 | `conta_interpretazioni(Frase, Totale)` | il numero di combinazioni di sensi delle parole di una frase, prodotto dei numeri di synset (2 × 5 × 3 = 30) |
>
> Frasi di prova (p. 17): "The dog is a domestic animal.", "I parked my car near the vehicle.", "The robot has found a cup and a bottle in the kitchen.", "The human is snorling, so it's sleeping.", "The android perceives the sadness but has no emotions." **Consegna** (p. 18): sul portale degli esercizi si caricano il file Prolog e un documento (Word, PDF o notebook in markdown) che spieghi le soluzioni, con le prestazioni medie delle query e le scelte di implementazione.
>
> La catena di iperonimi di cui si parla a lezione come "esercizio 3.3" corrisponde all'esercizio **2.3** del PDF (`catena_iperonimi`); l'"ultimo esercizio" sui sensi attivati dalle parole di una frase è il **5.1**. La numerazione detta a voce non coincide con quella del PDF (nostra lettura).

All'inizio il docente dice di non aver finito la propria soluzione (stava facendo debugging e ha trovato un piccolo problema): aspetta le soluzioni degli studenti e poi ne parleranno. Insiste che l'esercizio è **importante**: al di là della difficoltà di programmare in Prolog, è un modo per mettere le mani su una base di conoscenza non banale. L'obiettivo della lezione è partire dagli esercizi e arrivare a spiegare **perché facciamo apprendimento automatico**.

> [!warning] Da verificare
> All'inizio il docente annuncia anche una lezione futura sulla soluzione di un problema che nella trascrizione è illeggibile ("il problema del sussure del pronome", forse la risoluzione dei pronomi) e su un'applicazione a un testo. Non è chiaro di cosa si tratti.
### WordNet in Prolog: interrogare per parola e per synset
In WordNet ogni parola ha uno o più **sensi**, ciascuno un **synset** (insieme di sinonimi) con un identificatore univoco; i synset sono collegati verso l'alto dalla relazione di **iperonimia**. Le domande degli studenti riguardano un predicato che associa a una parola la lista degli antenati trovati (la seconda variabile è il synset). Ci sono due problemi:
- interrogare **per parola**: data la parola, si vuole tutta la catena verso i nodi più generali (le radici, "i padri dei padri dei padri"), ricordando che un concetto può essere generalizzato da **più cammini di lunghezza diversa**;
- la parola può avere **più sensi**, ognuno con le sue catene: il senso 1 e il senso 2 della stessa parola puntano a nodi diversi.

L'interfaccia Prolog può quindi fare due cose:
1. data una **parola**, essere risoddisfacibile per ciascuno dei suoi synset: chiedendo altre soluzioni con `;` si manda il sistema in *backtracking* e si ottengono le risalite alternative a partire dagli altri sensi;
2. dato l'**identificatore del synset** (la chiave univoca), restituire solo le catene di quel senso. In questo caso la parola può restare libera e il sistema risponde istanziando le parole del synset.

> [!example] La dimostrazione in aula
> Il docente mostra la sua interfaccia: per *sketch* come verbo stampa il senso 1 e il senso 2, con due definizioni (glosse) diverse perché i nodi sono diversi, e l'elenco delle parole che insieme a *sketch* formano la **classe di equivalenza** del synset (parole alternative con lo stesso senso). È una specie di *pretty print* del nodo. Il predicato dell'esercizio 3.3 parte da questo nodo e aggiunge l'elenco dei cammini di iperonimi, cioè la generalizzazione verso l'alto. Altri esempi: *rough* è nome, verbo e aggettivo in inglese (come aggettivo ha una decina di sensi), *bill* come nome ha circa 10 sensi.

Osservazione del docente: nella sua visualizzazione la parola non è qualificata, ma bisognerebbe sempre indicare **parola e categoria sintattica**, perché lo stesso lemma come nome e come verbo sono due parole diverse. Aggiungere la categoria chiarisce l'interrogazione.

#### Raggruppare gli antenati: il predicato di partizione
Il docente mostra un predicato (lo chiama `partiziona`, invocato alla riga 126 del suo codice) che prende l'elenco di tutti i synset incontrati lungo le catene che risalgono da un synset di partenza. Siccome lo stesso antenato può essere raggiunto da parole diverse, gli identificatori vanno **raggruppati per antenato**:
- si parte dalla lista vuota e si accumulano gli inserimenti nel secondo argomento; quando la lista in ingresso è vuota, l'accumulatore è la risposta finale;
- ogni elemento è inserito come **tripla**: l'identificatore dell'antenato, l'**altezza** $H$ (la distanza dal nodo di partenza: 1, 2, 3, 4, ...) e la lista delle parole che portano a quell'antenato;
- se l'antenato non è ancora nella lista intermedia, si appende una tripla nuova con l'altezza, l'identificatore e una lista con la sola parola incontrata, e si continua la ricorsione sul resto;
- se l'antenato è già presente, si aggiorna solo la sua tripla aggiungendo la nuova parola.

Secondo il docente questa struttura si deve saper leggere e scrivere, e la vorrebbe vedere nelle soluzioni: "non è difficile, anzi è banale", è un **attraversamento di grafi**.

> [!example] Uno schizzo del predicato (nostra aggiunta)
> Il codice del docente non è disponibile: questa è una ricostruzione indicativa di quanto descritto, con triple `t(Antenato, Altezza, Parole)`.
> ```prolog
> % partiziona(+Coppie, +Acc, -Risultato): Coppie è una lista di a(Antenato, H, Parola)
> partiziona([], Acc, Acc).
> partiziona([a(Id, H, W)|Resto], Acc, Ris) :-
>     (   select(t(Id, H0, Ws), Acc, Acc1)
>     ->  Acc2 = [t(Id, H0, [W|Ws])|Acc1]      % antenato già presente: aggiungo la parola
>     ;   Acc2 = [t(Id, H, [W])|Acc]           % prima volta: nuova tripla
>     ),
>     partiziona(Resto, Acc2, Ris).
> ```

### Il Wumpus in Prolog: agente e ambiente
Una domanda riguarda l'esercizio del Wumpus in Prolog (`Esercizi di FOL.pdf`, p. 14: implementare il mondo, i meccanismi di ASK e TELL e la pianificazione "in regime di osservabilità completa"): se l'ambiente è completamente osservabile, l'agente sa fin dall'inizio dove sono le buche? Nella prima versione sì, si può fare completamente osservabile; ma l'idea vera è un agente che conosce il mondo **attraverso i sensori**.

In Prolog la memoria (la base di fatti) diventa la memoria di ciò che l'agente sa, accanto ai predicati che descrivono le regole del gioco. I predicati del progetto si dividono in tre gruppi, più un quarto:
- le **procedure** dell'ambiente;
- lo **stato** dell'ambiente;
- le **conseguenze delle azioni** (procedure che, da azione più stato, rendono disponibili le osservazioni);
- le **conoscenze dell'agente**: fatti asseriti con `assert` che dicono cosa l'agente ha scoperto fino a quel punto.

Quindi bisogna programmare anche l'ambiente. L'agente chiede una dimostrazione, ad esempio "qual è la $X$ che istanzia la migliore azione da fare"; l'ambiente esegue l'azione, aggiorna il suo stato e rende disponibili le nuove percezioni. Il **ciclo dell'agente** è: asserire le nuove conoscenze, ritrattare ciò che era vero prima e non lo è più, chiedere cosa fare. A ogni domanda la dimostrazione del teorema consiste nella **scelta dell'azione**. Un passo successivo sarebbe chiedere al sistema non un'azione ma un **piano** completo, immaginando tutte le configurazioni del mondo; non serve, perché interessa una risposta *online*, una ricerca che procede passo dopo passo attraverso le esperienze.

Su `asserta` e `assertz`: non conta l'ordine in cui si inseriscono i fatti, ma bisogna gestire la conoscenza: se l'agente era nella posizione $G$ e si sposta in $G_1$, va **rimossa** l'informazione precedente (con `retract`) e asserita la nuova.

> [!example] Serve il tempo $T$?
> Si può aggiungere un argomento di tempo $T$, e allora si chiede in sostanza un piano dallo stato iniziale a quello finale. Ma l'agente pensato per l'esercizio non ragiona sul tempo: in ogni istante, date le regole del Wumpus, le regole dell'ambiente e lo stato delle sue credenze, decide la migliore azione **senza morire**, perché nella definizione della migliore azione ci sono i vincoli sulla **sicurezza** delle celle viste.

Questo è possibile per via logica se si tengono **separate** la logica dell'ambiente (che serve a Prolog per calcolare gli stati successivi) e le conoscenze dell'agente:
- alcuni predicati sono dell'**agente** (accessibili solo a lui), altri dell'**ambiente** (accessibili all'agente solo attraverso la percezione);
- è come simulare un processo *ambiente* e un processo *agente* con due memorie separate, che comunicano per scambio di messaggi (percezione e azione decisa) senza condividere la memoria: l'agente conosce solo ciò che gli dà la percezione e ciò che ha registrato nei passi precedenti;
- per la parte dell'agente vale che una cosa è vera se l'agente la conosce, altrimenti è falsa; l'ambiente invece, quando genera casualmente il mondo, riempie la sua memoria con ciò che esiste (ad esempio dove sono le buche), anche se l'agente non ci è ancora arrivato.

Con questa separazione basta un solo interprete Prolog, senza due processi veri. Un predicato `go` inizializza l'ambiente e lo fa partire; l'ambiente sa quanti agenti ci sono (uno), genera le percezioni secondo la posizione dell'agente e aspetta l'azione; l'agente legge la percezione, accede a tutta la sua conoscenza, risolve il problema di trovare la migliore azione e la restituisce.

> [!example] Lo schema del ciclo (nostra aggiunta)
> Una possibile struttura, con nomi inventati: i predicati `env_*` sono dell'ambiente, `kb_*` dell'agente.
> ```prolog
> go :- init_env, loop.
> loop :- env_percept(P), agent_tell(P), agent_ask(best_action(A)),
>         env_execute(A), ( env_game_over -> true ; loop ).
> agent_tell(P) :- retractall(kb_percept(_)), assertz(kb_percept(P)), ... .
> ```

### L'ultimo esercizio: i sensi attivati da una frase
L'ultimo esercizio (sulla pagina web del corso, secondo la registrazione) parte da alcune frasi: per ciascuna si vogliono tutti i sensi **attivati** dalle sue parole, prendendo ogni parola come punto di accesso a WordNet (se c'è *human*, si attivano tutti i sensi di *human* e tutto ciò che si sa di essi).
#### Grammatiche libere dal contesto
Un testo è una sequenza di parole, ma le parole hanno tra loro legami **sintattici**. Il docente riprende le grammatiche libere dal contesto (che "uno al terzo anno dovrebbe aver visto in qualche corso"): una frase come *il cane dorme* è grammaticale perché ha un **albero di derivazione**. *il* è un articolo, *cane* un nome, *dorme* un verbo; articolo e nome stanno insieme, quindi la parentesizzazione è *(il cane) dorme*.

```
S   -> NP VP
NP  -> Art N
VP  -> V
Art -> il
N   -> cane | gatto
V   -> dorme | mangia
```

- **NP** (*frase nominale*) è la struttura che fa da soggetto: può essere un nome proprio (*Basili dorme*, *Trump dorme*), un articolo con un nome (*la gatta dorme*), o qualcosa di ricorsivo e più complesso (*il cane della zia di mio cugino*, *il cane che cinque giorni fa è andato sotto la macchina oggi dorme in ospedale*), che è un intero sottoalbero;
- **VP** (*frase verbale*): qui un verbo semplice (*dorme*, *mangia*). Per tutta la lingua italiana servirebbero centinaia di altre regole, con modi alternativi di formare frasi, frasi nominali e frasi verbali;
- il verbo *dorme* ha un'**aspettativa**: prepara uno *slot* per chi dorme. In inglese lo slot va riempito a sinistra, altrimenti il verbo non si può usare; l'italiano permette anche *dorme il cane*, ed è un "movimento sintattico" a cui stare attenti;
- *il tavolo dorme* è grammaticalmente corretta: che i tavoli non dormano lo sappiamo dall'esperienza del mondo, non dalla sintassi.

La frase è ben formata perché tutto il materiale sotto il nodo NP svolge il **ruolo grammaticale** di frase nominale: lo si toglie, si mette una frase nominale diversa, e la sintassi è ancora accettata. Lo stesso principio, nato dalla lingua, è stato portato in matematica: in $\int f(x)\,dx$ al posto di $f(x)$ si può mettere un sottoalbero più complicato come $\log\frac{x^2}{x+1}$, ma non si può scrivere "$dx \log$": bisogna sapere chi opera e su chi. Questi **vincoli di sintassi** decidono cosa accettare: *dorme il cane* forse sì, *cane il dorme* no, perché spezza l'unità *il cane*.

Le frasi del linguaggio naturale generano **alberi**, e un problema è che per una frase non esiste un solo albero: la grammatica accomoda frasi diverse e la scelta dell'albero giusto la facciamo grazie alla nostra interpretazione.

> [!info] Digressione
> A metà spiegazione il docente si interrompe per rimproverare chi in aula è concentrato sul computer o sul telefono ("se no la domanda è: che venite a fare?"), con l'aneddoto di un collaboratore che dice di fare dieci cose insieme. Precisa che si sta cominciando la parte di linguaggio naturale "perché arriviamo al machine learning e a leggere la lingua".
#### L'ambiguità dei sensi
Nell'esercizio le parole in sequenza puntano a elementi grammaticali della frase e hanno, secondo la conoscenza codificata in WordNet, uno o più **sensi**. La parola $w_i$ ha $K_i$ sensi validi $s_{i,1},\dots,s_{i,K_i}$:
- alcune parole non hanno un riflesso tematico: l'articolo *il* ha un solo senso, anzi nessun contenuto concettuale (*il cane* significa "esiste un $x$ tale che $\mathit{cane}(x)$");
- altre sono "sfortunate" e arrivano a decine di sensi.

Leggere la frase con il suo significato vuol dire **scegliere un senso** per ogni parola, dalla prima all'$n$-esima. Le parole sono **totalmente ordinate** da sinistra a destra (non si può barare scrivendo *dorme il cane il*): quando Alexa ci ascolta, le parole arrivano una dopo l'altra, strettamente ordinate nel tempo. I sensi invece dipendono dalla nostra testa: quando abbiamo usato la parola *cane* avevamo in mente cose diverse, come ci spiega WordNet, ad esempio il **cane della pistola**, diverso dall'animale, o "sei proprio un cane a programmare", dove *cane* indica una persona non esperta di qualcosa.

Con $n$ parole e un numero medio $\bar K$ di sensi, le interpretazioni possibili sono circa $\bar K^{\,n}$. A lezione il docente stima, per una frase di 40 parole con circa 10 sensi in media, "oltre 4000" (poi "400") sequenze possibili, e sono comunque troppe da enumerare.

> [!warning] Da verificare
> Il numero detto a lezione (4000 o 400) non torna con il conto: con 40 parole e 10 sensi ciascuna le combinazioni sono $10^{40}$ (nostra aggiunta). Il concetto resta lo stesso: le combinazioni crescono in modo esponenziale con la lunghezza della frase.

Come nei problemi di ricerca, conviene partire dalle parole **meno ambigue**, fissarne il senso e poi cercare i sensi compatibili con quelli. La decisione è **congiunta** sull'assegnamento di un senso a ciascuna parola, e l'obiettivo è un assegnamento in cui tutte le parole hanno un senso. Tra tutte le interpretazioni, chi parla ne intende **una sola**: se una frase ha più interpretazioni volute è una barzelletta, che gioca sul doppio senso per far ridere; ma quando si spiega qualcosa non si gioca con l'ambiguità, e chi ascolta elimina al volo tutte le altre. È uno dei problemi che risolvono oggi i modelli linguistici.

Fare l'esercizio significa anche estrarre da WordNet le **statistiche** su come cresce il numero dei sensi per le frasi date; lo si può applicare ai titoli degli articoli in inglese, per studiare la complessità del processo di comprensione.

> [!question] Domanda tipica d'esame
> Come si interroga WordNet in Prolog per ottenere tutte le catene di iperonimi di una parola? Che differenza c'è tra interrogare per parola e per synset?
>
> *Traccia:* una parola ha più synset, ognuno con un identificatore; per parola il predicato è risoddisfacibile su ogni senso (backtracking con `;`), per synset si ottengono solo le catene di quel senso e le parole sinonime. Un antenato si può raggiungere con cammini di lunghezza diversa: si raccolgono gli antenati come triple (identificatore, altezza, parole) con un predicato ricorsivo che parte dalla lista vuota e aggiorna la tripla se l'antenato c'è già. Conviene qualificare la parola con la categoria sintattica. Per l'ambiguità: $n$ parole con in media $\bar K$ sensi danno circa $\bar K^{\,n}$ interpretazioni, e la scelta è una decisione congiunta.
