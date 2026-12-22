# Campo vicino, somma delle sorgenti e raccordo

Lotto PA-027, MS-420. Ricognizione iniziata il 18 dicembre 2026; riscontro del 21 dicembre. Il risultato prepara l'acquisizione A24; le prove sul prototipo restano non eseguite. [Esemplari e copertura letta](sources.md).

## Dalla pressione alla portata

Keele, p. 155, eq. (2) e (4), considera un pistone circolare rigido di raggio efficace $a$ in un piano infinito. Con $ka<1$, $U$ portata volumetrica di picco, $k=2\pi f/c$ e distanza lontana $r\gg a$, le ampiezze sono

$$p_N=\frac{\rho c k U}{\pi a},\qquad p_F=\frac{\rho c k U}{2\pi r}.$$

Segue $p_F=a p_N/(2r)$ per il semispazio. Le dimensioni tornano: $\rho c k U/a$ è una pressione. A frequenza fissata la portata è proporzionale ad $a p_N$. Per sorgenti coerenti, sotto le stesse ipotesi e con origine temporale e geometria comuni, il contributo lontano è proporzionale a $\sum_i a_i\underline p_{N,i}$. Portando fuori il raggio di riferimento e usando $S_i=\pi a_i^2$:

$$\underline H_{N,\mathrm{eq}}=\sum_i\frac{a_i}{a_1}\underline H_i =\sum_i\sqrt{\frac{S_i}{S_1}}\,\underline H_i.$$

La radice è visibile in AN 38, p. 2, e nel rapporto fra diaframma e condotto di Keele, p. 161. L'estrazione testuale di AN 38 la perde. Entrambe le espressioni sono adimensionali: controllare soltanto le unità lascerebbe passare l'errore.

## Controprova indipendente

Esempio costruito, senza quote A24: $a_1=0{,}10$ m, $a_2=0{,}05$ m; pressioni vicine normalizzate $1$ e $-2$, in opposizione di fase. Le portate sono proporzionali a $0{,}10\cdot1$ e $0{,}05\cdot(-2)$: la loro somma è nulla. Il peso corretto $0{,}5$ restituisce $1+0{,}5(-2)=0$. Il rapporto delle aree $0{,}25$ lascia invece $0{,}5$; sommare i moduli con il peso corretto darebbe $2$. La cancellazione distingue sia la radice perduta sia la fase cancellata.

Il [riscontro numerico](calcoli.json) verifica anche $\sqrt{133/75}\simeq1{,}332$, circa $2{,}49$ dB (Keele, p. 161). Per la distanza usa la sua eq. (7), p. 156: $g(\eta)=\sqrt{1+\eta^2}-\eta$, con $\eta=z/a$. A $\eta=0{,}11$ la differenza dal valore alla superficie è circa $-0{,}95$ dB nel limite di bassa frequenza. Non comprende l'incertezza del microfono o del cono reale.

## Dati e limiti del protocollo

La [scheda di acquisizione](../../docs/70-realizzazione/70a-scheda-collaudo-a24.md#campo-vicino-e-raccordo-nel-basso) registra superfici efficaci e provenienza, posizione del microfono, eccitazione e risposta complessa, conservando i dati grezzi. Traslare indipendentemente il picco di ogni impulso può cancellare la fase fisica. Cammini fino al punto comune e correzioni vanno dichiarati; sorgenti distanti o su facce diverse richiedono un modello geometrico appropriato, senza estendere automaticamente l'approssimazione compatta.

AN 38, pp. 1-3, richiede il posizionamento molto vicino e la fase totale. Il limite geometrico $ka=1$ dà $f=c/(2\pi a)$: con $c=343$ m/s e raggio dimostrativo $0{,}10$ m, circa $546$ Hz. Non è una frequenza scelta per A24 né una garanzia sull'intera banda sottostante. Escursione, flusso al condotto, rumore e forma del radiatore possono restringere l'intervallo utile.

AN 39, pp. 3-4 e 6, descrive anche una misura singola presso il punto di cancellazione fra woofer e condotto, rinviando ad AN 38 quando quel punto non è praticabile. Qui si prepara la somma delle misure separate. La risposta lontana viene finestrata prima delle riflessioni; la durata utile limita la risoluzione nel basso. Il raccordo richiede una banda comune realmente valida. I 400-500 Hz sono il valore predefinito dell'esempio AN 39, non un criterio per il nostro mobile. Conservare banda, livello, ritardo e residuo del confronto, in continuità con Struck e Temme, §6, pp. 474-476, già letto il 3 dicembre. Se manca la sovrapposizione, occorre cambiare acquisizione.

Keele, pp. 155-156, distingue semispazio e spazio intero, con denominatori $2r$ e $4r$. I circa 6 dB di differenza appartengono a queste idealizzazioni; non correggono la diffrazione del mobile in tutta la banda. La misura vicina del basso non qualifica direttività, incrocio con il tweeter o risposta in ambiente.

Tre esemplari acquisiti, metadati e passaggi utili controllati. Nessuna lettura integrale dichiarata per Keele o AN 39. La lettura del nuovo facsimile di Keele resta legata ai nuovi byte, distinti dall'esemplare storico su J. Manutenzione del vault e ulteriori letture restano PA-027; tredici PDF protetti esclusi.

Sviluppo MS-422 del 21 dicembre: il [sommatore su file](../../docs/70-realizzazione/70c-somma-campo-vicino.md) applica questo metodo a sorgenti separate e conserva la fase indefinita nelle cancellazioni. Le controprove alterano peso e fase su copie; il banco sintetico concatena la CLI al raccordo esistente. Copertura delle letture e limiti fisici rimangono quelli dichiarati sopra.
