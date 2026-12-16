[Lezione Precedente](07A%20-%20Equazioni%20differenziali%20attrito%20viscoso.md)
# Lavoro di una Forza Costante
Il **lavoro** $(W)$ compiuto da una forza costante $F$ su un corpo che subisce uno spostamento $\Delta r$ è una grandezza scalare definita come il prodotto scalare tra la forza e lo spostamento:$$W=F\Delta r=|F||\Delta r|cos\theta$$
dove $\theta$ è l'angolo tra la direzione della forza e quella dello spostamento. 
Il lavoro è positivo se la forza ha una componente concorde con lo spostamento $(0°\leq\theta<90°)$, 
negativo se è discorde $(90°<\theta\leq180°)$ 
e nullo se la forza è perpendicolare allo spostamento $(\theta=90°)$. 
L'unità di misura del lavoro nel Sistema Internazionale è il **Joule** $(J)$, che equivale a un $N⋅m$.

Un'interpretazione geometrica del lavoro di una forza costante è l'area sottesa dal grafico della componente della forza lungo la direzione dello spostamento in funzione dello spostamento stesso.
# Lavoro di una Forza Variabile
Se una forza non è costante, il lavoro compiuto può essere calcolato integrando la forza lungo il percorso. In un moto rettilineo lungo l'asse x, il lavoro è dato da:$$W=\int_{x_i}^{​x_f}​​F_x​(x)dx$$
In due o tre dimensioni, si usa l'integrale di linea del prodotto scalare tra la forza e lo spostamento infinitesimo lungo la traiettoria:$$W=\int_{\vec{r}_i}^{\vec{r}_f} \vec{F} \cdot d\vec{r}$$Questa formulazione è equivalente all'integrale temporale del prodotto scalare tra forza e velocità:$$W = \int_{t_i}^{t_f} (\vec{F}(t) \cdot \vec{v}(t))dt$$
# Forza Elastica e Lavoro
La **legge di Hooke** descrive la forza elastica di una molla, che è proporzionale allo spostamento x dalla sua posizione di riposo:$$F_{x}x​=-kx$$
dove $k$ è la **costante elastica** della molla. 
Il segno negativo indica che la forza è sempre di richiamo verso la posizione di equilibrio. 
Il lavoro compiuto da una forza elastica quando una molla si sposta da una posizione iniziale $x_i$​ a una finale $x_f$​ è:$$W_{el}​=\frac{1}{2}k(x_i^2​-x_f^2​)$$
# Energia Cinetica e Teorema dell'Energia Cinetica
L'**energia cinetica** $(K)$ di un corpo di massa m che si muove con velocità $|\vec{v}|$ è una grandezza scalare che rappresenta l'energia associata al suo movimento:$$K=\frac{1}{2}​m|\vec{v}|^2$$
Anche l'energia cinetica si misura in Joule $(J)$.

Il **teorema dell'energia cinetica** stabilisce che il lavoro totale compiuto dalla forza risultante su un corpo è uguale alla variazione della sua energia cinetica:$$W_{ris}​=\Delta K=Kf​-Ki​=\frac{1}{2}​m|\vec{v}_f​|^2-\frac{1}{2}​m|\vec{v}_i​|^2$$
Questo teorema è una potente alternativa alle leggi di Newton per risolvere problemi di dinamica che coinvolgono spostamenti e velocità, poiché permette di ignorare i dettagli del moto tra i punti iniziale e finale.
# Potenza
La **potenza** $(P)$ è la grandezza che misura la rapidità con cui viene compiuto un lavoro. 
La potenza media è definita come il lavoro totale diviso per l'intervallo di tempo: $$P_{med} = \frac{\Delta W}{\Delta t}$$La **potenza istantanea** è il limite della potenza media per un intervallo di tempo che tende a zero ed è data dal prodotto scalare della forza e della velocità:$$P(t)=F(t)\cdot v(t)$$
L'unità di misura della potenza nel Sistema Internazionale è il **Watt** $(W)$, che equivale a un Joule al secondo $(J/s)$.

[Lezione Successiva](09%20-%20Energia%20potenziale%20e%20forze%20conservatrici.md)
[Esercizi svolti sul capitolo](../../Esercizi/Eserciziario.md#^de2908)