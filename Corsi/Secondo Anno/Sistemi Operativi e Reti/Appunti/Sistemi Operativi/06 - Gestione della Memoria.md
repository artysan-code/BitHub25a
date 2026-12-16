# Gestione della Memoria
Il **gestore della memoria** (*memory manager*) è la parte del sistema operativo che astrae la [gerarchia fisica della memoria](#Gerarchia%20della%20memoria%20e%20ruolo%20del%20gestore) in un modello utilizzabile, tiene traccia di quali zone sono occupate o libere, alloca memoria ai processi che la richiedono e la libera quando non serve più. Tutta questa lezione riguarda la **memoria principale (RAM)**; lo storage di massa (dischi/SSD) e il [file system](07%20-%20File%20System.md) sono trattati a parte.

> [!quote] Legge di Parkinson (parafrasi)
> *I programmi si espandono fino a riempire tutta la memoria disponibile.* Per quanta RAM si aggiunga, il software cresce più in fretta: un laptop con 32 GB ha 20 000 volte la memoria dell'IBM 7094 (32 768 parole da 36 bit; il più grande computer del mondo nei primi anni '60)… ed è sempre pieno.

Il percorso storico-concettuale di questa lezione va dal modello più semplice a quello moderno: **nessuna astrazione → astrazione con spazi degli indirizzi → memoria virtuale paginata**.
## Gerarchia della memoria e ruolo del gestore
Il **desiderio** dell'utente sarebbe una memoria privata, grande, veloce, persistente e a basso costo. La realtà tecnologica è diversa, e si risolve con una **gerarchia**: dalla memoria veloce e costosa (pochi registri/cache) a quella lenta, economica e capiente (RAM → SSD → disco → USB). La CPU e i livelli di cache sono descritti nel dettaglio in Architettura (vedi callout finale [Collegamenti con Architettura](#^collegamenti-architettura)).
Compito del SO è **astrarre** questa gerarchia e gestirla: il gestore della memoria traccia l'uso, alloca e libera spazio per i processi.
## Memoria senza astrazione
Il modello più semplice è l'**uso diretto della memoria fisica**: il programma vede solo indirizzi fisici. Con un'istruzione come `MOV REGISTER1,1000` il contenuto della cella fisica `1000` finisce in `REGISTER1`.

> [!warning] Il problema della memoria fisica nuda
> Senza astrazione **un programma può interferire con un altro** scrivendo nei suoi indirizzi, e un applicativo utente può addirittura **cancellare il sistema operativo**. È impossibile far convivere in sicurezza più programmi.
### Monoprogrammazione
Con un solo programma per volta in memoria, esistono tre organizzazioni storiche:
- **OS in RAM** (a) in basso, *user program* sopra — mainframe e minicomputer (ormai desueto).
- **OS in ROM** (b) in alto — tipico dei [sistemi embedded](01%20-%20Introduzione%20ai%20Sistemi%20Operativi.md#^embedded).
- **OS + driver in ROM, resto in RAM** (c) — primi PC: la ROM con i driver di base si chiamava **BIOS** (*Basic Input Output System*), es. MS-DOS.
### Multiprogrammazione senza astrazione
Si possono eseguire più programmi anche senza astrazione, usando lo **swapping**.

> [!quote] Definizione — Swapping
> Salvataggio dell'intero contenuto della memoria di un processo in un file su memoria **non volatile**, e successivo caricamento del programma seguente. Sposta interi processi tra RAM e disco/SSD.

L'approccio *naive* di caricare più programmi consecutivamente in memoria fisica **non funziona**: due programmi che iniziano con `JMP 24` e `JMP 28` usano **indirizzi assoluti**; il secondo, caricato dopo il primo, salta erroneamente dentro le istruzioni del primo, causando errori e crash. Nella figura della slide i due programmi sono da 16 KB: caricato il secondo subito dopo il primo, `JMP 28` salta all'indirizzo 28, che cade nel primo programma. È il sintomo che serve una **astrazione dell'indirizzo**.
## Astrazione della memoria: spazi degli indirizzi
La soluzione è separare e proteggere i programmi tramite l'astrazione dello **spazio degli indirizzi**.

> [!quote] Definizione — Spazio degli indirizzi (*address space*)
> Insieme **unico** di indirizzi che un programma può usare per indirizzare la memoria. È indipendente da quello degli altri processi e rappresenta una forma astratta di memoria: ogni processo "crede" di avere la propria memoria privata.
### Registri base e limite
> [!info] Precursore storico — IBM 360
> Una soluzione primitiva alla protezione della memoria fu adottata sull'**IBM 360**: associare una **chiave di protezione** a ogni blocco di memoria fisica e confrontarla con la chiave del processo in esecuzione a ogni accesso. Non era una vera astrazione degli indirizzi, ma già separava i domini di protezione; i registri base e limite ne sono l'evoluzione logica.

Un'implementazione hardware semplice usa due registri speciali presenti in molte CPU:
- **Registro base**: indirizzo fisico di **inizio** del programma in memoria → realizza la **rilocazione dinamica** (ogni indirizzo generato viene sommato alla base).
- **Registro limite**: **lunghezza** del programma → applica la **protezione**.

Nella figura della slide il registro base e il registro limite valgono entrambi $16384$: il programma da 16 KB è caricato a partire dall'indirizzo fisico $16384$.

Ad ogni riferimento alla memoria `MOV Reg1, Addr` l'hardware esegue due controlli:
- `IF (Addr > LIMIT)` → **NOT OKAY** (fuori dai limiti del programma).
- `IF (BASE + Addr < BASE)` → **NOT OKAY** (overflow dell'indirizzo).

| | Pro | Contro |
|---|---|---|
| **Registri base/limite** | Spazio degli indirizzi separato e protetto per ogni processo | Una somma e un confronto **a ogni accesso** → può essere lento |
## Swapping e gestione della memoria libera
Un computer medio all'avvio ha **50–100 processi** o più (Photoshop può chiedere ~1 GB solo per avviarsi): la memoria fisica necessaria spesso eccede quella disponibile. Due strategie per il sovraccarico:
- **Swapping dei processi**: sposta interi processi tra RAM e memoria non volatile; i processi inattivi sono archiviati su disco/SSD.
- **Memoria virtuale**: esegue i programmi anche se solo **parzialmente** presenti in RAM (vedi [Memoria virtuale](#Memoria%20virtuale)).
### Frammentazione e compattazione
Con partizioni dinamiche, lo swapping continuo di processi di taglie diverse lascia **buchi** sparsi: è la **frammentazione** della memoria. Serve la **compattazione** (spostare i processi per unire lo spazio libero), operazione **estremamente lenta**. Nella figura della slide, in sette istanti (a)-(g): compaiono i processi A, B e C; A viene spostato su memoria non volatile per poter allocare D; D entra, poi B esce e A rientra in un altro punto; i riquadri tratteggiati sono i buchi.
### Crescita dei processi
I segmenti di **dati** e di **stack** possono crescere durante l'esecuzione. Si lascia perciò *room for growth* attorno a ciascun processo (stack che cresce verso il basso, dati verso l'alto). In caso di *out of memory* le opzioni sono: «**uccidere**» il processo, **trasferirlo** altrove, oppure fare **swapping**. Nella figura della slide: in (a) il processo ha spazio per la crescita del solo segmento dati; in (b) c'è spazio per la crescita sia dello stack sia del segmento dati (ogni processo ha programma, dati e stack, con spazio libero in mezzo).
### Bitmap vs liste collegate
Per tenere traccia della memoria (es. in blocchi da 4 byte) ci sono due metodi; il problema riguarda non solo la memoria, ma anche risorse come il [file system](07%20-%20File%20System.md).
- **Bitmap**: un bit per blocco indica se è allocato. Trovare un buco di *k* blocchi richiede una **scansione** (lenta).
- **Lista collegata** di segmenti processo/buco (P/H, con indirizzo di partenza e lunghezza): trade-off tra allocazione lenta e deallocazione lenta. Tenere i buchi **ordinati per indirizzo** permette una rapida **coalescenza** (fusione di buchi adiacenti). In pratica si usa spesso una **doppia** linked list, che facilita il controllo del segmento precedente e l'aggiornamento dei puntatori alla terminazione di un processo.

Nella figura della slide la memoria è di 32 unità, con 5 processi (A-E) e 3 buchi. Bitmap: `11111000`, `11111111`, `11001111`, `11111000`. Lista (P = processo, H = buco; ogni voce riporta inizio e lunghezza): P 0 5 → H 5 3 → P 8 6 → P 14 4 → H 18 2 → P 20 6 → P 26 3 → H 29 3.

> [!example] I quattro casi di coalescenza (doppia lista)
> Quando un processo X termina e libera la propria zona di memoria, si possono presentare quattro configurazioni con i segmenti adiacenti nella lista (A = processo a sinistra, B = processo a destra, H = buco):
> - **(a)** A — X — B: nessun buco adiacente → si sostituisce X con un **singolo buco**.
> - **(b)** A — X — H: buco a destra di X → X e H vengono **uniti in un buco più grande**.
> - **(c)** H — X — B: buco a sinistra di X → H e X vengono **uniti in un buco più grande**.
> - **(d)** H — X — H: buchi su entrambi i lati → tutti e tre i segmenti **confluiscono in un unico buco**.
### Algoritmi di allocazione
Scelto un buco abbastanza grande per una richiesta:
- **First Fit**: il **primo** buco disponibile. Il più semplice (usato in MINIX3).
- **Next Fit**: il **successivo** buco a partire dall'ultima posizione. In pratica più lento del First Fit.
- **Best Fit**: il buco **più adeguato** (più piccolo che basta). Tende a generare frammentazione (lascia buchi minuscoli).
- **Worst Fit**: il buco **meno adeguato** (il più grande). Prestazioni scadenti in pratica.
- **Quick Fit**: mantiene liste separate per le dimensioni più richieste. Veloce, ma **scarsa coalescenza**.
- **Buddy Allocation** (Linux): migliora la coalescenza (vedi sotto).
### Buddy allocation (Linux)
Linux alloca le pagine principalmente con l'algoritmo di **Buddy Memory Allocation** (descritto al Cap. 10.4 del libro).

> [!example] Funzionamento del buddy
> La memoria parte come un singolo blocco contiguo (es. 64 pagine). A ogni richiesta la dimensione è **arrotondata a una potenza di 2** e il blocco viene **diviso a metà** ripetutamente finché si ottiene un pezzo della taglia giusta, che viene allocato. Quando due blocchi **adiacenti** provenienti dalla stessa divisione vengono liberati, vengono **uniti** (coalescenza) per riformare il blocco più grande.
>
> Nella figura della slide: 64 pagine (a); una richiesta di 8 pagine divide 64 in 32+32 (b), poi uno dei 32 in 16+16 (c), poi un 16 in 8+8 (d), e uno degli 8 è allocato. Una seconda richiesta di 8 è soddisfatta subito (e); una terza di 4 divide un blocco da 8 in 4+4 (f, g). Poi il secondo pezzo da 8 è rilasciato (h) e infine anche l'altro: i due pezzi da 8 provengono dallo stesso pezzo da 16 e vengono uniti per riottenerlo (i).
### SLAB allocator
Il buddy può causare **frammentazione interna** (una richiesta di 65 pagine ne fa allocare 128). Lo **SLAB allocator** di Linux risolve prendendo blocchi grandi tramite il buddy e ritagliandoli in unità più piccole.

> [!quote] Definizione — Slab
> Il kernel crea e distrugge di continuo piccoli oggetti di tipo e dimensione specifici. Nello slab allocation la memoria è divisa in blocchi detti **slab**, ulteriormente suddivisi in **chunk** di dimensione uniforme adatti a ospitare un oggetto di un certo tipo. Uno slab può essere **pieno**, **parzialmente pieno** o **vuoto**.

Quando un oggetto viene deallocato non torna subito al sistema: resta nella **cache**, così una nuova istanza dello stesso tipo è riallocata rapidamente **senza overhead di inizializzazione**. Lo slab tiene un puntatore all'inizio della memoria, l'indice del prossimo slot libero e un array `bufctl` di indici dei prossimi oggetti liberi.

> [!example] Struttura interna di uno slab
> Un singolo slab in memoria è disposto così:
> ```
> [ Slab descriptor | bufctl array | Object_0 | Free slot | Object_2 | Object_3 | Object_4 | Free slot ]
> ```
> Il **slab descriptor** contiene il puntatore all'inizio e l'indice del prossimo slot libero. Il **bufctl array** è un array di indici che, per ogni slot, indica il successivo slot libero (forma una lista linkata implicita nei liberi). Gli slot "Free slot" corrispondono a oggetti deallocati ma non ancora restituiti al sistema.

> [!info] Livelli di allocazione della memoria in Linux
> Come nella figura della slide, Linux organizza l'allocazione della memoria del kernel in tre livelli sovrapposti *(extra, non da slide: la descrizione di `vmalloc` e il ruolo di `kmalloc()` come interfaccia generale; la figura mostra i blocchi, l'uso del buddy da parte di vmalloc e slab, e `kmalloc()` come esempio di memoria fornita dallo slab)*:
> 1. **Buddy allocator** (base): gestisce blocchi di pagine fisiche contigue. Causa **frammentazione interna**: una richiesta di 65 pagine porta ad allocarne 128 (potenza di 2 successiva).
> 2. **vmalloc** e **Slab allocator** (sopra il Buddy): entrambi usano il Buddy per ottenere blocchi grandi e li ritagliano in unità più piccole. `vmalloc` gestisce regioni virtualmente contigue ma non necessariamente fisicamente contigue; lo **Slab** gestisce oggetti di tipo uniforme con riuso della cache.
> 3. **`kmalloc()`** (sopra lo Slab): interfaccia generale del kernel per allocazioni di piccole dimensioni; internamente usa lo Slab allocator.

> [!info] Mettiti alla prova
> - **Teorico:** [Es. 8 — Buddy allocation](../../Esercizi/Sistemi%20Operativi/06%20-%20Gestione%20della%20Memoria%20%28Esercizi%29.md#Es.%208%20%E2%80%94%20Buddy%20allocation) — simulazione di allocazione/deallocazione con coalescenza dei *buddy*.
## Memoria virtuale
> [!info] Equivalenze di memoria (base 2)
> | Nome | Simbolo | Decimale | Binario |
> |---|---|---|---|
> | kilobyte | KB | $10^3$ | $2^{10} = 1024$ |
> | megabyte | MB | $10^6$ | $2^{20} = 1\,048\,576$ |
> | gigabyte | GB | $10^9$ | $2^{30} \approx 1$ miliardo |
> | terabyte | TB | $10^{12}$ | $2^{40} \approx 1$ trilione |
> | petabyte | PB | $10^{15}$ | $2^{50}$ |
> | exabyte | EB | $10^{18}$ | $2^{60}$ |
> | zettabyte | ZB | $10^{21}$ | $2^{70}$ |
>
> Padroneggiare queste equivalenze evita errori nei calcoli su indirizzi, offset, page table e TLB.

Il problema dei programmi **più grandi della memoria** disponibile esiste fin dalle origini dell'informatica (anni '60), specie in ambito scientifico e ingegneristico. La prima soluzione furono gli **overlay**: piccoli segmenti del programma di cui viene caricato in memoria solo quello **necessario**, mentre gli overlay successivi lo **sovrascrivono** (o coesistono), scambiandosi tra memoria e disco. Il limite era che il **programmatore** doveva suddividere *manualmente* il programma in overlay — un lavoro tedioso e soggetto a errori: da qui la motivazione storica della **memoria virtuale**, che automatizza questo meccanismo.

La **memoria virtuale** estende l'idea dei registri base e limite. Ogni programma ha il proprio spazio degli indirizzi suddiviso in **pagine** (intervalli contigui di indirizzi); **non tutte** devono stare contemporaneamente in memoria fisica. L'hardware mappa le pagine effettivamente presenti; se una pagina manca, interviene il sistema operativo.

> [!quote] Definizione — Memoria virtuale
> Crea per il processo l'**illusione** di uno spazio di indirizzi ampio (es. indicizzabile con 48 bit) detto **spazio di indirizzi virtuale**, mentre la RAM, molto più limitata, è la **memoria fisica**. La **MMU** (*Memory Management Unit*) traduce gli indirizzi virtuali (usati dal processo) in indirizzi fisici (inviati alla memoria).

La maggior parte dei sistemi moderni usa il **paging** (paginazione); un'alternativa storica con unità di dimensione variabile è la [segmentazione](#La%20segmentazione), oggi meno comune.
### Paginazione (paging)
> [!quote] Definizione — Paginazione
> Si dividono memoria fisica e virtuale in **pagine** di dimensione fissa (es. 4096 byte = 4 KB) e si traducono le **pagine virtuali** in **pagine fisiche** (dette **frame**).

Se 16 pagine virtuali sono mappate su 8 frame, alcune pagine restano **non mappate** (contrassegnate con `X`). Se un programma riferisce una pagina non mappata si verifica un **page fault**: il SO assegna un frame (eventualmente spostando su disco un frame poco usato — *quale?* vedi [Algoritmi di sostituzione](#Algoritmi%20di%20sostituzione%20delle%20pagine)), carica la pagina richiesta e aggiorna la mappa della MMU.

> [!example] Esempi — traduzione riuscita (page present)
> I due esempi seguenti usano 64 KB di spazio virtuale diviso in 16 pagine da 4 KB, mappate su 8 frame fisici. Si assume la mappatura dell'esempio del testo, in cui la **pagina virtuale 2** è ospitata nel **frame 6** e la **pagina virtuale 5** nel **frame 3**:
> 1. **`MOV REG,8192`** → l'indirizzo virtuale $8192 = 2 \times 4096$ cade nella **pagina virtuale 2** (offset 0). Questa pagina è mappata sul **frame 6**, che inizia a $6 \times 4096 = 24576$. La MMU traduce quindi in `MOV REG,24576`.
> 2. Indirizzo virtuale **20500** $= 5 \times 4096 + 20$: cade nella **pagina virtuale 5**, offset $20$. La pagina virtuale 5 è mappata sul **frame 3**, che inizia a $3 \times 4096 = 12288$; l'indirizzo fisico risultante è $12288 + 20 = \mathbf{12308}$.

> [!example] Esempio — `MOV REG,32780`
> L'indirizzo `32780` riferisce la **pagina virtuale 8** all'offset 12: infatti $32780 - 2^{15}\,(32768) = 12$. Se la pagina non è mappata, il SO può decidere di **sostituire il frame 1**, spostando il precedente su disco e facendo puntare al nuovo, accedendo all'indirizzo $4108 = 4096 + 12$. Il page fault avviene nello spazio kernel durante il **trap** eseguito dal SO.
### La MMU e la page table
> [!quote] Definizione — Page Table (tabella delle pagine)
> Struttura che dà la **relazione** tra indirizzi virtuali e fisici: il numero di pagina virtuale è usato come **indice** nella tabella per ottenere il numero di **frame**.

Internamente la MMU spezza l'**indirizzo virtuale** in due campi. Esempio con indirizzo virtuale `8196` = `0010 000000000100` su un sistema a 16 pagine da 4 KB (figura della slide: la pagina virtuale 2 ha nella tabella il frame `110` = 6 con bit presente/assente a 1, quindi l'indirizzo fisico in uscita è `110 000000000100` = $6 \times 4096 + 4 = 24580$):
- **Numero di pagina**: bit alti (qui 4 bit → 16 pagine). Indice nella page table.
- **Offset**: bit bassi (qui 12 bit → indirizza i 4096 byte interni a ogni frame). Copiato **direttamente** dall'input all'output.

Negli esempi si usano indirizzi a 16 bit per chiarezza. I PC reali usano 32 o 64 bit:
- **32 bit, pagine 4 KB**: 12 bit di offset → tabella di $2^{(32-12)} = 2^{20} = 1\,048\,576$ voci. Fattibile anche con pochi GB di RAM.
- **64 bit, pagine 4 KB**: richiederebbe $2^{52}$ voci (impraticabile). In realtà i sistemi a 64 bit usano **48 bit** → 256 TB bastano e avanzano; gli altri bit sono riservati per il futuro.
### Voce della page table
Ogni voce contiene il numero del frame (es. 12 bit per pagine da 4 KB) più diversi **bit di controllo**:
- **Presente/Assente**: indica se la pagina virtuale è **in memoria**.
- **Protezione**: tipi di accesso consentiti (lettura, scrittura, esecuzione).
- **Supervisor**: se la pagina è accessibile solo al SO o anche ai programmi utente.
- **Modificato (M)**, detto *dirty bit*: si attiva quando la pagina viene **scritta** (serve a sapere se va riscritta su disco).
- **Riferimento (R)**, detto *accessed bit*: si attiva ogni volta che si **accede** alla pagina.
- **Caching disabled**: disabilita la cache per quella pagina (utile per gli indirizzi mappati su registri di I/O, dove la cache restituirebbe valori obsoleti).

L'indirizzo in memoria della tabella delle pagine «del processo» è scritto nel registro **PTBR** (*Page Table Base Register*). I bit **M** e **R** sono fondamentali per gli [algoritmi di sostituzione](#Algoritmi%20di%20sostituzione%20delle%20pagine).

> [!info] Dove memorizzare la tabella delle pagine?
> Due opzioni principali, con un netto trade-off:
> - **Registri hardware** (un registro per ogni pagina): la tabella è caricata in un insieme di registri dedicati all'avvio del processo. Semplice e senza accessi aggiuntivi alla RAM; ma l'insieme di registri è costoso, e con tabelle grandi il **cambio di contesto** richiede di ricaricare tutti i registri → molto lento.
> - **Memoria principale (RAM) + PTBR**: la tabella risiede in RAM e il registro **PTBR** punta all'inizio della tabella del processo corrente. Il cambio di contesto è rapido (si aggiorna solo PTBR); svantaggio: ogni accesso alla memoria virtuale richiede **due accessi RAM** (uno per leggere la voce della tabella, uno per il dato vero e proprio) → mappatura più lenta senza TLB.
### TLB (Translation Lookaside Buffer)
La paginazione ha un problema di prestazioni: ogni istruzione richiede un accesso alla memoria per prelevarla **più** un accesso alla page table → **raddoppio** degli accessi, prestazioni dimezzate. Se un'istruzione impiega 1 ns, la ricerca nella tabella dovrebbe stare sotto 0,2 ns per non creare colli di bottiglia.
La soluzione sfrutta la **località di riferimento**: i programmi fanno molti riferimenti a un **piccolo** numero di pagine.

> [!quote] Definizione — TLB (*Translation Lookaside Buffer*)
> Dispositivo hardware (cache) che mappa indirizzi virtuali in fisici **senza** passare dalla tabella delle pagine, riducendo gli accessi in memoria. Ha poche voci (es. 8–256), ciascuna con numero di pagina virtuale, bit modificato, codice di protezione e frame fisico (più un bit di validità). Nella figura della slide (pagina virtuale → frame; tutte le voci valide): $140 \to 31$ (modificata, RW), $20 \to 38$ (RX), $130 \to 29$ (modificata, RW), $129 \to 62$ (modificata, RW), $19 \to 50$ (RX), $21 \to 45$ (RX), $860 \to 14$ (modificata, RW), $861 \to 75$ (modificata, RW).

Funzionamento: alla richiesta di un indirizzo la MMU controlla **prima** il TLB; se la voce è presente e valida (*TLB hit*), il frame è preso direttamente; se non c'è (**TLB miss**) si fa la ricerca normale nella page table e la voce trovata **rimpiazza** una voce del TLB. Le modifiche ai permessi di una pagina richiedono di **invalidare o aggiornare** la voce corrispondente nel TLB per garantire coerenza.
Su alcune architetture **RISC** (SPARC, MIPS, HP PA) il TLB è gestito **via software**: un TLB miss non innesca una ricerca automatica della MMU, ma genera un *errore di TLB* che il SO gestisce cercando la pagina, aggiornando il TLB e riavviando l'istruzione.
### Page table multi-livello
Uno spazio di indirizzi virtuali molto grande porterebbe a una tabella enorme e a uno **spreco di memoria** (e con 48 bit ci sono 64 miliardi di pagine!). La soluzione è la **tabella delle pagine multi-livello**, «attraversata» (*walked*) dalla MMU.
- **x86 a 2 livelli**: registro **CR3** che punta al vertice della gerarchia; indirizzo a 32 bit diviso in `PT1` (10 bit) + `PT2` (10 bit) + offset (12 bit). Nella figura la tabella di primo livello ha 1024 voci (0-1023), ciascuna delle quali punta a una tabella di secondo livello (anch'essa da 1024 voci); una di queste tabelle è indicata come «page table for the top 4M of memory».
- **x86-64 a 4 livelli**: **PGD** (Page Global Directory) → **PUD** (Page Upper Directory) → **PMD** (Page Mid-level Directory) → **PTE** (Page Table Entry). I campi sono 9+9+9+9 bit + 12 di offset: $2^9 \times 2^9 \times 2^9 \times 2^9 \times 2^{12} = 2^{48}$ byte = 256 TB. Il registro **CR3** punta al PGD. Nella figura della slide ogni tabella ha **512 voci** ($2^9$), i 16 bit alti dell'indirizzo sono inutilizzati (*unused*), e compare anche il caso di una pagina da **2 MB**, con offset di 21 bit (9+9+9 bit di indici), che salta l'ultimo livello.
### Tipi di miss
- I **TLB miss** sono comuni per via del numero limitato di voci (es. 64); aumentare il TLB è costoso e richiede compromessi nel chip.
- **Soft miss**: la pagina è in memoria ma non nel TLB → serve solo aggiornare il TLB.
- **Hard miss**: la pagina **non è in memoria** → serve un accesso alla memoria non volatile (disco/SSD), molto più lento.
- La ricerca nella gerarchia delle tabelle si chiama **page table walk**. Un accesso a un **indirizzo non valido** può portare a un **segmentation fault** e alla terminazione del programma.

> [!info] Terminologia Linux: minor e major page fault *(extra, non da slide)*
> I miss non sono tutti uguali; esaminando la page table walk si distinguono tre casi:
> - **Minor page fault** (variante più costosa del soft miss): la pagina è in RAM ma **non ancora mappata nella page table di *questo* processo** (es. caricata da un altro processo tramite COW, o non ancora inserita). Richiede un page table walk + aggiornamento della PT, senza alcun I/O su disco/SSD. Costo: 10–20 istruzioni, nell'ordine dei nanosecondi. — Il **soft miss** classico (già definito in «Tipi di miss» sopra) è il caso ancora più leggero in cui la pagina è già nella page table ma manca solo dal TLB; non va confuso con il minor page fault.
> - **Hard miss ↔ major page fault**: la pagina **non è in memoria** e deve essere caricata dalla memoria non volatile. Costo: nell'ordine dei millisecondi — milioni di volte più lento del miss soft.
> - **Indirizzo non valido**: la page walk non trova la pagina né in RAM né altrove; il SO invia un segnale al processo (tipicamente **SIGSEGV** → *segmentation fault*) e lo termina.

> [!info] Mettiti alla prova
> Esercizi di calcolo svolti in [06 - Gestione della Memoria (Esercizi)](../../Esercizi/Sistemi%20Operativi/06%20-%20Gestione%20della%20Memoria%20%28Esercizi%29.md):
> - **Traduzione** indirizzo virtuale→fisico → [Es. 1](../../Esercizi/Sistemi%20Operativi/06%20-%20Gestione%20della%20Memoria%20%28Esercizi%29.md#Es.%201%20%E2%80%94%20Traduzione%20indirizzo%20virtuale%20%E2%86%92%20fisico);
> - **Dimensione** della page table (32/64 bit, multi-livello) → [Es. 2](../../Esercizi/Sistemi%20Operativi/06%20-%20Gestione%20della%20Memoria%20%28Esercizi%29.md#Es.%202%20%E2%80%94%20Dimensione%20della%20page%20table);
> - **EAT con TLB** (hit ratio, 1 e 2 livelli) → [Es. 3](../../Esercizi/Sistemi%20Operativi/06%20-%20Gestione%20della%20Memoria%20%28Esercizi%29.md#Es.%203%20%E2%80%94%20Tempo%20di%20accesso%20effettivo%20%28EAT%29%20con%20TLB).
## Algoritmi di sostituzione delle pagine
Quando si verifica un **page fault** e la memoria fisica è piena, il SO deve scegliere **quale pagina** rimuovere (scrivendola su disco se modificata). La paginazione crea l'illusione di una memoria praticamente illimitata. Promemoria sui bit della voce: **M** (modificato/*dirty*) e **R** (riferito/*accessed*).
### Algoritmo ottimale
> [!quote] Definizione — Algoritmo ottimale
> Rimuove la pagina con il **riferimento più distante nel futuro** (quella che non sarà usata per il maggior numero di istruzioni). Es: se una pagina non sarà usata per 8 milioni di istruzioni e un'altra per 6 milioni, si rimuove la prima.

È **impossibile** da realizzare (il SO non può prevedere il futuro), ma serve come **termine di confronto**: se un algoritmo reale è solo l'1% peggiore dell'ottimale, il margine di miglioramento è dell'1%.
### NRU (Not Recently Used)
Usa i bit **R** e **M**, impostati dall'hardware a ogni accesso. Il bit **R** viene **azzerato periodicamente** (es. a ogni interrupt del clock) per identificare le pagine non usate di recente. Le pagine sono divise in **4 classi**:
- **Classe 0**: non referenziata, non modificata.
- **Classe 1**: non referenziata, modificata.
- **Classe 2**: referenziata, non modificata.
- **Classe 3**: referenziata, modificata.

La classe 1 sembra impossibile, ma compare quando un interrupt del clock azzera il bit R di una pagina di classe 3 (gli interrupt **non** azzerano M, informazione necessaria a sapere se riscrivere su disco). NRU rimuove una pagina **a caso dalla classe più bassa non vuota**. Vantaggi: semplicità, efficienza implementativa, prestazioni accettabili.
### FIFO (First-In, First-Out)
Elimina la pagina **più vecchia** in memoria: il SO rimuove la pagina in testa alla lista durante un page fault e aggiunge la nuova in coda. **Problema**: la pagina più vecchia potrebbe essere ancora frequentemente usata, rendendo FIFO poco efficace. Raramente usato nella forma semplice.
### Seconda chance
Miglioramento del FIFO: controlla il bit **R** della pagina più vecchia.
- Se **R = 0**: pagina vecchia e non usata di recente → **sostituita**.
- Se **R = 1**: il bit viene **azzerato**, la pagina è reinserita **in fondo** alla lista e trattata come appena caricata (timestamp aggiornato).

Se trova una pagina non referenziata la rimuove; se **tutte** le pagine sono referenziate, Seconda Chance degenera in **FIFO puro**, con un ciclo completo di reset dei bit R prima di rimuovere la pagina iniziale. Nella figura della slide: (a) le pagine A-H sono in ordine FIFO, con tempi di caricamento $0, 3, 7, 8, 12, 14, 15, 18$; (b) al page fault al tempo $20$, con A che ha il bit R impostato, la lista diventa B-H, A con tempi $3, 7, 8, 12, 14, 15, 18, 20$ (A è trattata come appena caricata).
### Clock
Realizza la stessa idea di Seconda Chance ma con una **lista circolare** di frame e una **lancetta** (come un orologio) che punta alla pagina più vecchia, evitando di spostare continuamente le pagine nella lista (nella figura della slide, 12 frame etichettati A-L disposti su un cerchio, con la lancetta che punta a uno di essi).
- Se **R = 0** sulla pagina puntata → rimossa e sostituita, la lancetta avanza.
- Se **R = 1** → il bit è azzerato e la lancetta avanza alla pagina successiva.

Si ripete finché non si trova una pagina con R = 0. **Più efficiente** di Seconda Chance e FIFO.
### LRU (Least Recently Used)
> [!quote] Definizione — LRU
> Le pagine non usate di recente sono candidate alla sostituzione. Implementazione ideale: una lista con le pagine più usate in testa e le meno usate in coda.

Tende all'ottimo ma è **costoso**: ogni riferimento richiederebbe di aggiornare la lista (uno *stack*) e copiare pagine intere, anche con hardware dedicato. Esiste una variante hardware con un **contatore a 64 bit** per ogni riferimento: al page fault si rimuove la pagina con il contatore più basso (uso meno recente). Praticamente non utilizzato nella forma pura.
### NFU e Aging
**NFU** (*Not Frequently Used*) simula LRU via software: associa un **contatore** a ogni pagina, incrementato a ogni interrupt del clock in base al bit R. Tanti accessi → alto valore → minore probabilità di rimozione. **Limite**: NFU **non dimentica** mai l'uso passato, e può fare scelte subottimali (una pagina usatissima in un periodo e poi abbandonata potrebbe non venire mai sostituita).

> [!quote] Definizione — Aging
> Miglioramento di NFU con contatori a numero di bit **fisso** (es. 8 bit). A ogni interrupt del clock i bit vengono **shiftati a destra** e il bit R viene aggiunto a **sinistra**. Così l'**emula LRU** dando meno peso agli usi passati e preferendo le pagine meno referenziate di recente.

> [!example] NFU e Aging in azione
> Pagina con contatore `00000000`: se accedono diventa `10000000`, poi `11000000`, se non accedono diventa `01100000` (lo shift "spegne" gradualmente i riferimenti vecchi). Nella figura della slide i bit R delle pagine 0-5 ai tick di clock 0-4 sono `101011`, `110010`, `110101`, `100010`, `011000`; dopo il tick 4 i contatori delle pagine 0-5 sono `01111000`, `10110000`, `10001000`, `00100000`, `01011000`, `00101000`. Le pagine 3 e 5 hanno entrambe avuto accesso al tick 2 e nessuna dei tick 3 e 4: con NFU e aging la pagina 3 viene rimossa, perché la 5 ha avuto riferimenti prima (tick 0) e la 3 no. Registrando **un solo bit per intervallo** non si distingue l'ordine esatto dei riferimenti nello stesso tick, ma su più tick l'algoritmo distingue correttamente la pagina usata più di recente.

**Limiti**: l'aging non distingue l'ordine esatto dei riferimenti recenti e ha un orizzonte temporale limitato (non necessariamente un male). **8 bit** sono in genere sufficienti per un buon compromesso tra accuratezza e uso di memoria.
### Working set
> [!quote] Definizione — Working set
> Insieme delle pagine **attualmente** usate da un processo; rappresenta la **località di riferimento**, cioè le pagine a cui il processo accede durante una fase dell'esecuzione. Formalmente $w(k,t)$ è l'insieme di pagine usate negli ultimi $k$ riferimenti.

Con il **demand paging** le pagine sono caricate "on demand", solo quando servono: inizialmente si verificano molti page fault finché tutte le pagine necessarie non sono in memoria. La funzione $w(k,t)$ è **monotona non decrescente** al crescere di $k$ e ha un **asintoto finito** (correlato allo spazio degli indirizzi del programma): esiste un ampio intervallo di $k$ in cui il working set resta invariato.

> [!warning] Thrashing
> Se il working set è completamente in memoria, si hanno **pochi** page fault. Se è **più grande** della memoria disponibile, si verificano **frequenti** page fault che rallentano drasticamente il processo: questo fenomeno è il **thrashing**.

Molti SO tracciano il working set di ogni processo e lo mantengono in memoria; la **pre-paginazione** carica in anticipo le pagine basandosi sul working set. In pratica il working set è definito **in termini di tempo**: le pagine usate negli ultimi $\tau$ secondi di esecuzione.

> [!example] Algoritmo Working Set
> Un interrupt periodico azzera il bit R a ogni ciclo di clock. Durante un page fault si scandiscono tutte le pagine controllando R:
> - **R = 1** → aggiorna il tempo di ultimo utilizzo (la pagina è nel working set).
> - **R = 0 ed età > τ** → la pagina **non** è nel working set → rimossa.
> - **R = 0 ed età ≤ τ** → resta, ma si segna la più vecchia come candidata.
>
> Se nessuna pagina è rimovibile si sceglie la più vecchia con R = 0, altrimenti una a caso.
>
> Nella figura della slide il tempo virtuale attuale è $2204$ e la tabella contiene, come (tempo di ultimo utilizzo, bit R): $(2084,1)$, $(2003,1)$, $(1980,1)$, $(1213,0)$, $(2014,1)$, $(2020,1)$, $(2032,1)$, $(1620,0)$.
### WSClock
Evoluzione del Clock che integra le informazioni del working set; popolare per **semplicità e buone prestazioni**. Usa una lista circolare di frame, ciascuno con tempo di ultimo utilizzo, bit **R** e bit **M**.
- A ogni page fault si esamina la pagina indicata dalla lancetta. Se **R = 1** non è candidata (usata nel ciclo): R viene messo a 0 e la lancetta avanza.
- Se **R = 0** ed **età > τ**:
  - **M = 0** (pulita): non è nel working set ed esiste una copia valida su disco → il frame è riciclato e vi si mette la nuova pagina.
  - **M = 1** (sporca): non c'è copia valida → non può essere sfrattata subito. Per evitare rallentamenti la **scrittura su disco viene schedulata** e rimandata, la lancetta avanza e l'algoritmo procede (lungo la lista potrebbe esserci una pagina pulita e vecchia usabile subito).

Per limitare il traffico su disco si fissa un **numero massimo** di scritture (*n* pagine) per giro di orologio. Al completamento del giro: se ci sono scritture pendenti la lancetta cerca pagine **pulite** (una scrittura completata rende la pagina pulita); se **non** ci sono scritture pendenti significa che tutte le pagine sono nel working set, e si sceglie una pagina pulita **a caso** (o, se non ce ne sono, la corrente, scrivendola su disco). Nella figura della slide il tempo virtuale attuale è $2204$ e i frame, in ordine orario (tempo di ultimo utilizzo, R), sono $(2084,1)$, $(1620,0)$, $(2032,1)$, $(2020,1)$, $(2014,1)$, $(1213,0)$, $(1980,1)$, $(2003,1)$: la lancetta punta a $(2014,1)$, che ha $R=1$, quindi il suo R diventa 0 (la figura (b) riporta $(2204,0)$, ma il testo della slide azzera solo R) e la lancetta avanza; arriva a $(1213,0)$ e, se la sua età supera $\tau$ e la pagina è pulita, il frame è riciclato e la nuova pagina vi entra con tempo $2204$ e $R=1$.

> [!question] Domanda tipica d'esame
> **D:** Cos'è il *working set* di un processo e come lo sfrutta l'algoritmo **WSClock**? **R:** Il **working set** è l'insieme delle pagine che un processo sta usando in una fase dell'esecuzione (formalmente $w(k,t)$, le pagine usate negli ultimi $k$ riferimenti — in pratica negli ultimi $\tau$ secondi): cattura la **località di riferimento**. Se sta tutto in RAM i page fault sono pochi; se eccede la memoria si ha **thrashing**. **WSClock** unisce il [Clock](#Clock) al working set: scorre una lista circolare di frame con bit **R**, bit **M** ed età. Una pagina con $R=1$ è "graziata" ($R \to 0$, lancetta avanza); con $R=0$ ed **età $> \tau$** è fuori dal working set e viene sostituita se **pulita** ($M=0$), mentre se **sporca** ($M=1$) se ne **schedula la scrittura** su disco e si prosegue. Efficiente e con buone prestazioni, perciò molto usato.
### Riepilogo
| Algoritmo | Commento |
|---|---|
| **Ottimale** | Non implementabile, ma utile come termine di confronto |
| **LRU** (Least Recently Used) | Eccellente, ma difficile da implementare con precisione |
| **NRU** (Not Recently Used) | Approssimazione molto rozza dell'LRU |
| **FIFO** | Può eliminare pagine importanti → molti page fault |
| **Seconda chance** | Deciso miglioramento rispetto al FIFO |
| **Clock** | Realistico |
| **NFU** (Not Frequently Used) | Approssimazione abbastanza rozza dell'LRU |
| **Aging** | Efficiente, approssima bene l'LRU |
| **Working set** | Piuttosto dispendioso da implementare |
| **WSClock** | Efficiente e buono |

**Aging** e **WSClock** sono i «migliori» (basati rispettivamente su LRU e sull'idea di working set): buone prestazioni e implementazione efficiente. Windows e Linux adottano **varianti** di questi algoritmi, combinando elementi diversi in base a esigenze e hardware.

> [!question] Domanda tipica d'esame
> **D:** Algoritmi di sostituzione delle pagine: descrivere NRU, Seconda Chance e Clock, spiegare i criteri di scelta (bit R e M) e confrontarne le prestazioni e la complessità implementativa.
>
> **R:** **NRU** classifica le pagine in 4 classi in base ai bit R (riferimento) e M (modificato/dirty); il bit R è azzerato periodicamente a ogni interrupt del clock. Al page fault viene rimossa una pagina a caso dalla classe più bassa non vuota (classe 0 = non referenziata, non modificata; classe 3 = referenziata e modificata). Semplice e veloce, ma approssimazione rozza dell'LRU. **Seconda Chance** migliora FIFO controllando il bit R della pagina più vecchia: se R = 0 la rimuove, se R = 1 azzera R, reinserisce la pagina in fondo alla lista e controlla la successiva; degenera in FIFO puro se tutte le pagine sono referenziate. **Clock** realizza la stessa logica con una lista circolare e una lancetta: se R = 0 sulla pagina puntata la rimuove, se R = 1 azzera R e avanza; più efficiente di Seconda Chance perché evita spostamenti nella lista. Confronto (dalla slide): Clock è più efficiente e più performante di Seconda Chance e di FIFO. *(extra, non da slide)* NRU e Clock hanno complessità O(1) per sostituzione; Seconda Chance può richiedere scansione intera. Clock è considerato il migliore tra i tre per il rapporto prestazioni/semplicità implementativa.

> [!info] Mettiti alla prova
> Simulazioni svolte passo-passo in [06 - Gestione della Memoria (Esercizi)](../../Esercizi/Sistemi%20Operativi/06%20-%20Gestione%20della%20Memoria%20%28Esercizi%29.md):
> - **FIFO / LRU / Ottimale** (conteggio dei page fault) → [Es. 4](../../Esercizi/Sistemi%20Operativi/06%20-%20Gestione%20della%20Memoria%20%28Esercizi%29.md#Es.%204%20%E2%80%94%20Simulazione%20algoritmi%20di%20sostituzione%20%28FIFO%20LRU%20Ottimale%29);
> - **Anomalia di Belady** → [Es. 5](../../Esercizi/Sistemi%20Operativi/06%20-%20Gestione%20della%20Memoria%20%28Esercizi%29.md#Es.%205%20%E2%80%94%20Anomalia%20di%20Belady%20%28FIFO%29);
> - **Clock** (seconda chance circolare) → [Es. 6](../../Esercizi/Sistemi%20Operativi/06%20-%20Gestione%20della%20Memoria%20%28Esercizi%29.md#Es.%206%20%E2%80%94%20Algoritmo%20Clock%20%28seconda%20chance%20circolare%29);
> - **Aging** (NFU con scorrimento) → [Es. 7](../../Esercizi/Sistemi%20Operativi/06%20-%20Gestione%20della%20Memoria%20%28Esercizi%29.md#Es.%207%20%E2%80%94%20Aging%20%28NFU%20con%20scorrimento%29).
## Problemi di progettazione
La paginazione richiede di bilanciare molti aspetti. I problemi più comuni: allocazione **globale vs locale**, **equa vs proporzionale**, dinamica di allocazione, policy di pulizia, dimensione delle pagine, spazi separati istruzioni/dati, pagine e librerie condivise, file mappati in memoria.
### Allocazione globale vs locale
- **Allocazione locale**: ogni processo riceve una porzione **fissa** di memoria. Semplice, ma inefficiente se il working set varia (al page fault si possono rimuovere **solo** pagine dello stesso processo).
- **Allocazione globale**: distribuzione **dinamica** della memoria tra i processi (al page fault si possono rimuovere pagine di **qualsiasi** processo). Più efficace ma più complessa.

Gli algoritmi globali si adattano meglio quando il working set varia nel tempo. Con quelli locali il **thrashing** può verificarsi se il working set cresce oltre la memoria allocata, oppure la memoria si **spreca** se il working set si riduce. Con l'allocazione globale il SO deve assegnare e riassegnare frame dinamicamente; può usare i **bit di aging** per monitorare la frequenza d'accesso (stima approssimativa, non sempre sufficiente a prevenire il thrashing). Nella figura della slide ci sono 16 pagine (A0-A5, B0-B6, C1-C3) con le età $10, 7, 5, 4, 6, 3$ (A), $9, 4, 6, 2, 5, 6, 12$ (B), $3, 5, 6$ (C); il processo A deve allocare la pagina A6. Con l'allocazione **locale** (b) A6 prende il posto di A5, la pagina di A con età minore ($3$); con quella **globale** (c) prende il posto di B3, la pagina con età minore in assoluto ($2$).
### Allocazione equa vs proporzionale
- **Equa**: distribuzione uniforme dei frame (es. 12 416 frame / 10 processi = 1241 frame ciascuno). Non tiene conto delle esigenze diverse.
- **Proporzionale**: frame assegnati in base alla **dimensione** del processo. Rispecchia meglio le necessità.

È importante un **limite minimo di pagine** per processo: garantire abbastanza pagine per le operazioni fondamentali, evitando che istruzioni che attraversano i limiti di pagina non possano eseguire.
### Page Fault Frequency (PFF)
Gestione **dinamica** dei frame: si parte da un'allocazione proporzionale e la si aggiorna durante l'esecuzione.

> [!quote] Definizione — PFF (Page Fault Frequency)
> Monitora la frequenza dei page fault per regolare l'allocazione di memoria di un processo: **aumenta** i frame se i page fault sono troppo frequenti, li **diminuisce** se sono rari. Non specifica *quale* pagina rimuovere, ma la **dimensione** dell'allocazione.

Secondo algoritmi come LRU, più frame → meno page fault. Si contano i page fault al secondo con una **media mobile**: alta frequenza (curva sopra la soglia **A**) → servono più frame; bassa frequenza (sotto la soglia **B**) → il processo ha più memoria del necessario.
### Gestione del thrashing
Anche con il miglior algoritmo, il **thrashing** può sempre verificarsi se i working set di **tutti** i processi eccedono la memoria: il PFF segnala una richiesta collettiva senza che nessun processo possa cedere frame. Strategie di mitigazione:
- **OOM Killer** (*Out Of Memory Killer*): processo di sistema che seleziona e **termina** processi in base a un punteggio di "cattiveria" (alto uso di memoria o minore importanza) per liberare RAM.
- **Swapping**: meno drastico, sposta interi processi su memoria non volatile liberando le loro pagine, senza interromperne l'esecuzione.
- **Scheduling a due livelli**: alcuni processi stanno in memoria non volatile e solo una parte è schedulata attivamente (utile per ridurre l'occupazione dei processi in background nei [sistemi interattivi](01%20-%20Introduzione%20ai%20Sistemi%20Operativi.md)). La selezione considera se i processi sono [CPU bound o I/O bound](05%20-%20Scheduling.md#Comportamento%20dei%20processi) e la loro frequenza di paginazione.
- **Altre tecniche**: **compattamento**, **compressione** e **deduplicazione** (*same page merging*).
### Policy di pulizia e paging daemon
L'aging è più efficace con molti **frame liberi** disponibili: se i frame sono tutti occupati e modificati, occorre scrivere le vecchie pagine su disco prima di caricarne di nuove. È preferibile mantenere un buon numero di frame liberi.

> [!quote] Definizione — Paging daemon
> Processo in background, inattivo per la maggior parte del tempo, che si attiva **periodicamente** per controllare lo stato della memoria. Quando i frame liberi scarseggiano, seleziona pagine da rimpiazzare con un algoritmo di sostituzione.

Se le pagine sono state modificate vengono scritte su memoria non volatile, conservandone il contenuto per un eventuale rapido ripristino. Implementazione con **clock a due lancette**: la **lancetta anteriore** (paging daemon) avanza scrivendo le pagine sporche su disco; la **lancetta posteriore** si occupa della sostituzione, con maggiore probabilità di trovare pagine **pulite** grazie al lavoro del daemon.
### Dimensione delle pagine
La scelta della dimensione delle pagine (es. unire due pagine da 4 KB in una da 8 KB) bilancia fattori opposti:
- **Pagine piccole**: riducono la **frammentazione interna** (spazio sprecato nelle pagine parzialmente vuote) e l'uso di memoria. *Contro*: tabelle delle pagine **più grandi** (più voci), più overhead.
- **Pagine grandi**: tabelle più piccole, ma più frammentazione interna.

> [!example] Calcolo della dimensione ottimale
> Con processo medio di $s$ byte, pagina di $p$ byte, voce di tabella di $e$ byte:
> - numero di pagine per processo $\approx s/p$;
> - spazio occupato dalla tabella: $s \cdot e / p$ byte;
> - memoria sprecata per frammentazione interna nell'ultima pagina: $p/2$ in media (**fenomeno dell'ultima pagina**: l'ultima pagina allocata è spesso parzialmente vuota). Esempio: un processo richiede 10,5 KB e le pagine sono da 4 KB: il sistema alloca 3 pagine, lasciando 1,5 KB inutilizzati nell'ultima.
>
> **Overhead totale**: $\dfrac{se}{p} + \dfrac{p}{2}$. Derivando rispetto a $p$ e ponendo a zero: $-\dfrac{se}{p^2} + \dfrac{1}{2} = 0 \Rightarrow p = \sqrt{2se}$. Per $s = 1$ MB ed $e = 8$ byte, $p$ ottimale ≈ **4 KB**.

La gamma tipica va da 512 byte a 64 KB; la dimensione comune attuale è **4 KB**. Alcuni SO usano pagine di **diverse dimensioni** (es. pagine grandi per il kernel); le **Transparent Huge Pages (THP)** usano pagine grandi spostando la memoria del processo per creare intervalli contigui. La figura delle tabelle a 4 livelli (x86-64) mostra pagine da **4 KB** e da **2 MB**. *(extra, non da slide)* L'architettura **x86-64** supporta nativamente tre dimensioni: **4 KB**, **2 MB** e **1 GB**, mescolabili a discrezione del SO; nella pratica si usano tipicamente 4 KB per le applicazioni utente e 1 GB per il kernel.

> [!question] Domanda tipica d'esame
> **D:** Quali compromessi guidano la scelta della dimensione di pagina e come si ricava quella ottimale? **R:** Le **pagine piccole** riducono la **frammentazione interna** (meno spreco nell'ultima pagina) ma richiedono **tabelle delle pagine più grandi** (più voci, più overhead); le **pagine grandi** rimpiccioliscono le tabelle ma aumentano la frammentazione interna. Bilanciando i due costi — overhead di tabella $se/p$ e spreco medio dell'ultima pagina $p/2$ — si minimizza $\frac{se}{p}+\frac{p}{2}$ derivando rispetto a $p$ e ponendo a zero: $p_\text{ott}=\sqrt{2se}$. Con $s = 1$ MB ed $e = 8$ byte risulta $\approx$ **4 KB**, la dimensione tipica odierna (x86-64 supporta anche 2 MB e 1 GB).
### Spazi separati istruzioni/dati
La maggior parte dei computer ha un **unico** spazio di indirizzi condiviso da programma e dati. Alcuni sistemi storici avevano spazi separati **I-space** (istruzioni) e **D-space** (dati), raddoppiando lo spazio disponibile. Oggi si vedono ancora spazi separati nelle **cache**, nei **TLB** e nella **cache L1**: dove lo spazio è poco, si tende a separare le istruzioni (più importanti) dai dati. Nella figura della slide (a) c'è un solo spazio di indirizzi da $0$ a $2^{32}$ con programma e dati; in (b) due spazi (I-space e D-space), ciascuno da $0$ a $2^{32}$, con una pagina inutilizzata in cima.
### Pagine e librerie condivise (copy on write)
È comune che molti utenti eseguano lo **stesso programma** o usino le **stesse librerie**: condividere pagine è più efficiente che tenerne copie separate.
- Le pagine **di sola lettura** (testo dei programmi) si possono condividere; quelle **dei dati** generalmente **no**.
- Per facilitare la condivisione si separano **I-space** e **D-space**: processi diversi possono usare la **stessa** tabella delle pagine per l'I-space ma tabelle diverse per il D-space. Lo scheduler usa i puntatori per impostare la MMU.

> [!warning] Problemi della condivisione
> Rimuovere un processo dalla memoria può causare numerosi page fault in un altro processo che condivide le stesse pagine: è cruciale sapere se le pagine sono ancora in uso per non liberarle per sbaglio.

> [!quote] Definizione — Copy on Write (COW)
> Dopo una [fork](03%20-%20Processi%20e%20Thread.md#^fork) in UNIX, genitore e figlio condividono testo e dati inizialmente in **sola lettura**. Se un processo **modifica** i dati si genera una trap e viene creata una **copia** della sola pagina modificata (entrambe diventano poi scrivibili). Evita di copiare pagine che non vengono mai modificate: estremamente efficiente.

Le **librerie condivise** (*Dynamic Link Libraries*, DLL; in UNIX: file `.so`, *Shared Objects*) riducono l'ingombro di grandi librerie comuni; per i dati si applica il copy on write. Poiché possono essere caricate a indirizzi diversi nei vari processi, devono essere **compilate con indirizzi relativi** (offset) anziché assoluti. Nella figura della slide la stessa libreria sta a $36$K nello spazio del processo 1 e a $12$K in quello del processo 2, ma in entrambi i casi è mappata sulle stesse pagine della RAM.
### File mappati in memoria
> [!quote] Definizione — File mappati in memoria
> Un processo può **mappare** un file nel proprio spazio di indirizzi virtuali. Alla mappatura **nessuna pagina** viene caricata subito: sono paginate su richiesta man mano che vengono "toccate". Quando il processo termina (o la mappatura è eliminata), tutte le pagine modificate vengono **riscritte sul file**.

Offre un **modello di I/O alternativo**: si accede al file come a un grande array di caratteri in memoria. Se più processi mappano lo **stesso** file, possono **comunicare** attraverso questa memoria condivisa (le modifiche di uno sono immediatamente visibili agli altri).
### Interfaccia della memoria virtuale
Finora la memoria virtuale è stata **trasparente** al programmatore. Alcuni sistemi avanzati permettono invece ai processi di **controllare esplicitamente la propria mappa di memoria**, soprattutto per **condividere** regioni con altri processi: se un processo può *dare un nome* a una regione, può comunicarlo a un altro, che la mappa nel proprio spazio di indirizzi. Tre usi tipici:
- **Memoria condivisa ad alta banda**: due processi mappano le **stesse pagine** — uno scrive, l'altro legge, senza copie intermedie. È la versione *esplicita* di quanto già visto coi [file mappati](#File%20mappati%20in%20memoria).
- **Scambio di messaggi ad alte prestazioni**: invece di **copiare** il messaggio da uno spazio di indirizzi all'altro (costoso), il mittente *toglie* dalla propria mappa la pagina che lo contiene e il destinatario la *mappa* nella sua — il messaggio "passa" senza copia (cfr. [scambio di messaggi](04%20-%20Sincronizzazione.md#Scambio%20di%20messaggi)).
- **Distributed Shared Memory (DSM)**: estende l'idea **attraverso la rete** — più macchine condividono un unico spazio di indirizzi paginato; l'accesso a una pagina non presente in locale genera un fault che la **recupera dalla macchina remota**.
## Dettagli implementativi
### Attività del SO nella paginazione
- **Creazione del processo**: determinare le dimensioni iniziali di programma e dati, creare e inizializzare la tabella delle pagine, allocare lo spazio di scambio su memoria non volatile, inizializzare l'area di scambio e registrare le informazioni nella tabella dei processi.
- **Esecuzione del processo**: azzerare la MMU e svuotare il TLB se necessario, rendere attiva la tabella delle pagine del processo, opzionalmente **pre-paginare** alcune pagine per ridurre i page fault iniziali.
- **Gestione dei page fault**: determinare l'indirizzo virtuale che ha causato il fault, trovare la pagina necessaria su memoria non volatile, scegliere un frame (eventualmente sfrattando pagine vecchie), caricare la pagina e ripristinare il *program counter*.
- **Chiusura del processo**: rilasciare tabella delle pagine, pagine in memoria e spazio su disco/SSD, gestendo le **pagine condivise** (rilasciate solo dopo l'ultimo utilizzo).
### Page fault in 10 passi
> [!example] Sequenza completa di gestione di un page fault
> **A. Inizio**
> 1. **Trap nel kernel**: l'hardware salva il *program counter* sullo stack; le informazioni sull'istruzione corrente vanno nei registri speciali della CPU.
> 2. **Routine di servizio**: una routine in assembly salva i registri e le informazioni volatili, poi invoca il gestore dei page fault.
> 3. **Identificazione della pagina virtuale** mancante (dai registri hardware o analizzando l'istruzione dal PC).
>
> **B. Gestione e risoluzione**
> 4. **Verifica validità e protezione** dell'indirizzo; se invalido → segnale di errore o terminazione.
> 5. **Rilascio di un frame libero**: se non ce ne sono, si esegue un algoritmo di sostituzione; se la pagina scelta è "sporca" viene schedulata per la scrittura e il processo è sospeso.
> 6. **Caricamento della pagina richiesta** nel frame liberato (da disco/SSD); durante il caricamento può girare un altro processo.
>
> **C. Conclusione e ripresa**
> 7. **Aggiornamento delle tabelle**: la page table riflette la nuova posizione; il frame è segnato come disponibile.
> 8. **Ripristino dell'istruzione in errore** allo stato iniziale; il PC torna a puntare a quell'istruzione.
> 9. **Ripresa del processo**: viene rischedulato, si torna alla routine assembly.
> 10. **Ricarica dei registri** e ritorno allo spazio utente, riprendendo da dove era stato interrotto.
### Pinning delle pagine durante l'I/O
> [!warning] Problema con il page fault durante l'I/O
> Un processo avvia una lettura in un buffer nel suo spazio di indirizzi e viene sospeso in attesa. Se un secondo processo genera un page fault, c'è il rischio che la pagina contenente il buffer di I/O venga scelta per la rimozione: se è in corso un trasferimento **DMA** (vedi [Direct Memory Access](08%20-%20Input%20Output.md#DMA)), la rimozione causerebbe scritture errate.

**Soluzione — *pinning***: le pagine usate per l'I/O vengono "bloccate" (*pinned*) in memoria, impedendone la rimozione finché l'operazione non è completa. **Alternativa**: gestire l'I/O nei buffer del **kernel** e poi copiare i dati nelle pagine utente (richiede una copia in più, potenzialmente più lenta).
### Gestione dello spazio di scambio (swap)
*Dove* viene messa una pagina quando è "paginata fuori" dalla memoria?
- **Spazio di scambio** (*file* o **partizione di swap**): il SO prevede una partizione speciale o un dispositivo separato (come nei sistemi UNIX), strutturato in modo diverso dal [file system](07%20-%20File%20System.md) usato per file e cartelle — partizione con file system semplificato e numeri di blocco relativi.
- **Allocazione**: all'avvio si alloca spazio nella partizione pari alla dimensione del processo, gestito come lista di parti libere.
- **Associazione processo–area**: ogni processo ha un'area di scambio; l'indirizzo dove scrivere una pagina si calcola sommando l'offset della pagina all'inizio dell'area di scambio.

Due strategie di paginazione: **(a)** area di scambio **statica**, ogni pagina ha una posizione fissa su disco; **(b)** **salvataggio dinamico**, l'indirizzo su disco è scelto al momento dello scambio (tavola per processo che indica la posizione di ogni pagina). Alcuni SO (es. Windows) usano file pre-allocati nel file system normale. Nella figura della slide: in (a) le pagine in memoria (nella tabella delle pagine) corrispondono a posizioni fisse nell'area di scambio sul disco; in (b) una *mappa del disco* indica dove ogni pagina è stata scritta.
## La segmentazione
La memoria vista finora è **monodimensionale**: gli indirizzi virtuali vanno da 0 a un massimo, disposti in modo lineare e contiguo. Questo è **problematico** in scenari come la **compilazione**, dove diverse tabelle (testo sorgente, tabella dei simboli, costanti, albero di parsing, stack) crescono dinamicamente e in modo imprevedibile: la crescita di una tabella può causare **sovrapposizioni** con un'altra. Nella figura della slide le cinque tabelle (stack delle chiamate, albero di parsing, tabella delle costanti, testo sorgente, tabella dei simboli) stanno in uno spazio unico e la tabella dei simboli è finita contro il testo sorgente; nella memoria segmentata ciascuna è un segmento a sé (segmento 0 tabella dei simboli, 1 testo sorgente, 2 costanti, 3 albero di parsing, 4 stack delle chiamate) e cresce o si riduce indipendentemente dalle altre.
### Memoria monodimensionale vs segmentata
> [!quote] Definizione — Segmentazione
> Introduce spazi di indirizzi virtuali **multipli e indipendenti** detti **segmenti**. Ciascun segmento ha una sequenza lineare di indirizzi da 0 a un massimo **variabile**; segmenti diversi possono avere lunghezze diverse e cambiare dimensione durante l'esecuzione, **crescendo o riducendosi senza interferire** l'uno con l'altro. Un indirizzo si specifica con due parti: **numero di segmento** e **indirizzo nel segmento**.
### Vantaggi
- **Flessibilità**: i segmenti crescono/si riducono indipendentemente (es. lo stack del compilatore senza toccare le altre tabelle), eliminando le collisioni della memoria monodimensionale.
- **Semplificazione del linking**: se ogni procedura occupa un segmento separato, il linking diventa più semplice (modifiche a una procedura non richiedono di aggiornare gli indirizzi delle altre).
- **Condivisione e protezione**: facilita la condivisione di risorse (es. librerie condivise) tra processi e permette di applicare **livelli di protezione** diversi ai segmenti (sola lettura, sola esecuzione).
### Paginazione vs segmentazione
| Considerazione | Paginazione | Segmentazione |
|---|---|---|
| Il programmatore deve saperlo? | NO | SI |
| Quanti spazi di indirizzi lineari? | 1 | Molti |
| Lo spazio totale può superare la memoria fisica? | SI | SI |
| Procedure e dati distinti e protetti separatamente? | NO | SI |
| Tabelle a dimensione variabile gestite facilmente? | NO | SI |
| Condivisione di procedure tra utenti facilitata? | NO | SI |
| Perché fu inventata? | Spazio di indirizzi grande senza più memoria fisica | Spezzare programmi/dati in spazi logicamente indipendenti, facilitando condivisione e protezione |

La segmentazione offre più flessibilità e gestione delle strutture dati, ma è **più complessa da implementare**.

> [!question] Domanda tipica d'esame
> **D:** Paginazione e segmentazione a confronto: differenze strutturali, vantaggi e limiti di ciascun approccio, con un esempio concreto di traduzione degli indirizzi (da virtuale a fisico) per entrambi i modelli.
>
> **R:** La **segmentazione** introduce spazi di indirizzi multipli e indipendenti a dimensione variabile, visibili al programmatore (l'indirizzo ha due componenti: numero di segmento e offset); favorisce condivisione e protezione per unità logiche (procedure, dati, stack). La **paginazione** suddivide lo spazio di indirizzi lineare in pagine fisse trasparenti al programmatore; risolve il problema di avere uno spazio virtuale grande senza più memoria fisica. Traduzione indirizzi: in **paginazione** il numero di pagina virtuale viene usato come indice nella page table per ottenere il frame fisico, l'offset è copiato direttamente (es. indirizzo virtuale 8192 = pagina 2 × 4 KB, frame 6 → indirizzo fisico 24576 + offset); in **segmentazione** la coppia (numero di segmento, offset) viene risolta tramite la tabella dei segmenti che fornisce base e limite del segmento in memoria fisica.
### Segmentazione pura e frammentazione esterna
A differenza delle pagine (dimensione fissa), i **segmenti** hanno dimensione variabile. Sostituendo segmenti di taglie diverse la memoria si suddivide in parti, alcune con segmenti e altre vuote: è la **frammentazione esterna** (*checkerboarding*), risolvibile con la **compattazione**. Nella figura della slide: (a) cinque segmenti (0 da 4K, 1 da 8K, 2 da 5K, 3 da 8K, 4 da 7K); (b) il segmento 1 è rimosso e al suo posto va il segmento 7 (5K), che è più piccolo, lasciando 3K inutilizzati; (c) il segmento 4 è sostituito dal segmento 5 (4K), lasciando 3K; (d) il segmento 3 è sostituito dal segmento 6 (4K), lasciando 4K; (e) dopo la compattazione i buchi (3K + 4K + 3K) diventano un unico spazio da 10K.
### MULTICS
> [!info] MULTICS — pioniere di segmentazione + paginazione
> Progetto di ricerca del **M.I.T.**, operativo nel **1969** e influente fino al 2000 (impatto su UNIX, architettura x86, TLB). Forniva fino a $2^{18}$ segmenti per programma, ciascuno lungo fino a $2^{16} = 65\,536$ parole. I **segmenti** erano trattati come spazi di memoria virtuale **indipendenti e paginati**.

Ogni segmento ha un **descrittore** a **36 bit** con la seguente struttura (i numeri indicano la larghezza in bit di ogni campo):

| Campo | Bit | Significato |
|---|---|---|
| Indirizzo memoria fisica tabella pagine | 18 | Dove si trova la page table del segmento in RAM |
| Lunghezza segmento (in pagine) | 9 | Numero di pagine del segmento |
| Dimensione pagina | 1 | 0 = 1024 parole; 1 = 64 parole |
| Paginato/non paginato | 1 | 0 = segmento paginato; 1 = non paginato |
| Campo da 1 bit non usato (tratteggiato in figura) | 1 | Nessuna funzione indicata dalla slide |
| Bit miscellanei | 3 | Vari flag di sistema |
| Bit di protezione | 3 | Permessi di accesso |

Il *descriptor segment* raccoglie tutti i descrittori. L'indirizzo virtuale a **34 bit** è diviso in: numero di segmento (18 bit) + indirizzo nel segmento, a sua volta numero di pagina (6 bit) + offset nella pagina (10 bit).

> [!example] Conversione di un indirizzo MULTICS
> 1. Il numero di segmento individua il **descrittore** del segmento.
> 2. Si verifica che la tabella delle pagine del segmento sia in memoria.
> 3. Si esamina la voce della pagina virtuale: se non in memoria → page fault; altrimenti si estrae l'indirizzo d'inizio della pagina.
> 4. Si ottiene l'indirizzo in memoria principale sommando l'**offset** all'origine della pagina.
> 5. Avviene la lettura o il salvataggio.

MULTICS fu il **primo** sistema a usare un **TLB** (16 parole) per accelerare la ricerca degli indirizzi: programmi con working set minore del TLB raggiungono maggiore efficienza. Nella figura della slide le voci (numero di segmento, pagina virtuale, frame, protezione, età, bit «voce usata») sono: $(4,1,7,\text{Read/write},13,1)$, $(6,0,2,\text{Read only},10,1)$, $(12,3,1,\text{Read/write},2,1)$, una voce non usata, $(2,1,0,\text{Execute only},7,1)$, $(2,2,12,\text{Execute only},9,1)$. Ogni voce del TLB conteneva sei campi: **Segment number** e **Virtual page** (campo di confronto usato per la ricerca), **Page frame** (risultato della traduzione), **Protection** (permessi), **Age** e un bit **"Is this entry used?"** (voce presente/valida). L'esistenza di **due dimensioni di pagina** (1024 e 64 parole) rendeva il TLB reale più complesso di questa versione semplificata.
### Segmentazione in x86
Fino all'x86-64, Intel x86 rifletteva il modello MULTICS combinando segmentazione e paginazione (16 000 segmenti indipendenti, ognuno fino a 1 miliardo di parole a 32 bit). Nell'**x86-64** la segmentazione diventa **obsoleta**, mantenuta via software solo per compatibilità, perché i SO chiave (UNIX, Windows) non la adottano per portabilità e Intel ha preferito ottimizzare lo spazio del chip. L'architettura x86 è apprezzata per l'equilibrio tra paginazione, segmentazione e retrocompatibilità.
## Il comando `free` (Linux)
> [!info] `free` — monitorare la memoria
> Fornisce dettagli sull'utilizzo della memoria fisica e dello **swap**. Colonne principali:
> - `total`: memoria fisica totale disponibile.
> - `used`: memoria attualmente in uso.
> - `free`: memoria libera/non utilizzata.
> - `shared`: memoria condivisa (obsoleta, presente solo per compatibilità).
> - `buff/cache`: memoria per buffer/cache/**slab**, recuperabile se necessario.
> - `available`: stima della memoria disponibile per nuove applicazioni, considerando buffer e cache.

Opzioni utili: `-h` (formato leggibile MB/GB); `-b`, `--kilo`, `--mega`, `--giga` (unità di misura); `-t` (mostra i totali); `-s N` (aggiornamento continuo ogni N secondi, simile a `watch`).

> [!info] Collegamenti con Architettura
> La struttura della **CPU**, dei registri e della gerarchia di cache è approfondita nel corso di Architettura dei Sistemi di Elaborazione del primo anno: vedi [02 - Organizzazione dei sistemi di calcolo](../../../../Primo%20Anno/Architettura%20dei%20Sistemi%20di%20Elaborazione/Appunti/Architettura%20dei%20Calcolatori/02%20-%20Organizzazione%20dei%20sistemi%20di%20calcolo.md) e la nota dedicata [03 - Gestione della Memoria](../../../../Primo%20Anno/Architettura%20dei%20Sistemi%20di%20Elaborazione/Appunti/Sistemi%20Operativi/03%20-%20Gestione%20della%20Memoria.md), che copre lo stesso materiale di Tanenbaum (paginazione, MMU, sostituzione delle pagine) da una prospettiva architetturale.

^collegamenti-architettura
