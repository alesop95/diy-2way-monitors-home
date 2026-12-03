# Fase 4: progettazione completa del monitor

> Quarta fase operativa, articolata in tre sotto-fasi. È il ramo del workflow che lavora in campo libero, cioè senza la stanza, e che produce la firma acustica del diffusore. Procede in parallelo al ramo della stanza e converge con esso nella fase 5.

## Perché qui la stanza non c'è

La separazione fra questa fase e quelle sulla stanza è deliberata e va tenuta ferma, perché mescolarle è l'errore che rende una progettazione non interpretabile. Qui si lavora sui parametri Thiele/Small dei driver, sulla direttività e sul crossover, e l'uscita attesa è la risposta del diffusore ideale in condizioni controllate. Solo quando quella risposta è nota si può chiedere che cosa la stanza le fa: se si progettasse direttamente dentro la stanza, non si potrebbe distinguere un difetto del diffusore da un effetto dell'ambiente.

## 4a: progettazione acustica in VituixCAD 2

VituixCAD è lo strumento centrale di questa fase. È completo, gestisce sistemi multivia, simula in camera anecoica virtuale e supporta direttività e risposta in potenza.

Il punto cruciale è la definizione congiunta del volume del box e del crossover, e l'approccio è ibrido fra dati di targa e misure reali. Si importano i parametri Thiele/Small dei driver e la risposta misurata dell'altoparlante in campo vicino, che si ottiene con REW; si definisce il volume del box e il tipo, cioè chiuso oppure bass reflex; si simula la risposta totale su pannello infinito insieme alla direttività; si simula il crossover, passivo o attivo, con la possibilità di importare la risposta reale del driver già montato in cassa. Le uscite sono la curva SPL e i diagrammi polari.

L'uso della risposta reale del driver in cassa, invece dei soli dati di targa, è la differenza fra una simulazione plausibile e una utile, perché il pannello frontale e il volume interno modificano la risposta del driver in modo che i parametri Thiele/Small da soli non catturano.

## 4b: progettazione meccanica in FreeCAD

La progettazione meccanica non è un passaggio di documentazione a valle: materiale, spessore e posizione dei driver influenzano risonanze e direttività, quindi retroagiscono sul risultato acustico.

Il lavoro consiste nel costruire il box con gli spessori dettati dal materiale scelto, inserire i fori del bass reflex o le eventuali guide d'onda secondo quanto stabilito in VituixCAD, e posizionare i driver sul pannello frontale. Le esportazioni servono a tre destinazioni diverse: il formato `.fcstd` è il progetto nativo che rimane la fonte modificabile, i formati `.stl` e `.step` servono al taglio a controllo numerico o alla stampa, e il formato `.dxf` serve ai pannelli da tagliare manualmente.

Il formato `.dxf` è quello che conta davvero per questo progetto, perché l'ipotesi di realizzazione registrata negli appunti è il taglio del legno da parte di un artigiano, non una fresatura a controllo numerico.

## 4c: ottimizzazione dell'accordo, e perché è opzionale

WinISD è più semplice di VituixCAD ed è ottimo per la progettazione del volume e dell'accordo bass reflex. Va però registrata la conclusione del documento sorgente, che è un giudizio di ridondanza: se si usano già VituixCAD e Akabak, WinISD è in buona parte superfluo, e quindi non serve propriamente in un workflow ottimizzato.

Questa conclusione ha una conseguenza sull'ambiente e vale renderla esplicita, perché è il tipo di semplificazione che si perde per inerzia. WinISD è il solo programma del corredo che richiede un prefix Wine a 32 bit, con i suoi runtime datati. Rinunciarvi elimina un prefix, una architettura da mantenere e una classe di problemi, cioè esattamente gli errori su `kernel32.dll` documentati nella pagina di troubleshooting. Su una installazione pulita conviene non installarlo, e aggiungerlo soltanto se emerge un bisogno concreto che gli altri due strumenti non coprono.

## Le decisioni di progetto già prese

Dagli appunti del progetto emergono alcune scelte che non sono ancora verificate in simulazione ma che orientano la fase, e vanno registrate come ipotesi di partenza e non come risultati.

La configurazione ipotizzata è a due vie con caricamento bass reflex, con un woofer da quattro pollici. Sulla dimensione del tweeter l'appunto originale dice quattro pollici come il woofer, che per un tweeter è una misura fuori scala e va letta come un errore di trascrizione: un tweeter a cupola per un due vie da nearfield sta tipicamente fra i tre quarti di pollice e l'oncia. La misura effettiva è una decisione ancora da prendere, e dipende dalla frequenza di incrocio che uscirà dalla fase 4a.

Gli appunti fissano un bersaglio prima di scegliere i driver. Il criterio storico di planarità riguarda la misura diretta del diffusore montato. La risposta alla seduta si confronta con una curva in ambiente, con geometria e profilo dichiarati. Toole mostra come riflessioni e modi cambino le curve a parità di diffusore. [Toole 2006, §7, figura 17](https://aes.org/publications/elibrary/elibrary-page/?id=13686) · [Toole 2015, p. 518 e figura 13](https://doi.org/10.17743/jaes.2015.0064).

Il materiale ipotizzato è MDF, con densità fra 700 e 750 chilogrammi per metro cubo e spessore dei pannelli fra 18 e 25 millimetri, valori che nella fase 5 servono direttamente come parametri di simulazione.

## Il piano operativo della 4a, e fin dove si arriva senza acquisti

Sezione scritta il 2026-10-06, quando l'utente ha chiesto di procedere con la 4a e di sapere fin dove si arriva prima di doversi fermare, tenendo conto che la base bibliografica non è ancora ingerita per intero. Il principio è quello di ADR-043: si legge a fondo solo ciò che serve al passo che si sta facendo.

Il primo passo sono i requisiti, ricavati con il calcolo e non scelti a occhio: la distanza d'ascolto in campo vicino, la pressione sonora massima al punto d'ascolto con il suo margine per i picchi, e la frequenza più bassa da riprodurre. Da questi tre numeri seguono il volume d'aria che il woofer deve spostare a bassa frequenza, quindi la sua superficie e la sua escursione, e la potenza degli amplificatori. È il passo che dice se un woofer da quattro pollici basta per un obiettivo da 60 Hz, oppure se serve un cinque o un sei pollici e mezzo, e si fa con le relazioni di Thiele e Small, che la tesi deve comunque dimostrare.

Il secondo passo è stabilire riferimento, banda e condizioni delle due misure. Il profilo Mix parte dal bersaglio diretto. Il profilo Ascolto potrà usare un diverso bilanciamento solo dopo il confronto in ambiente, a livello comparabile. [Criterio di collaudo](../70-realizzazione/70-realizzazione-e-verifica.md) · [Toole 2015, pp. 518 e 526-527](https://doi.org/10.17743/jaes.2015.0064).

Il terzo passo è la rosa degli altoparlanti. Si scelgono candidati con i parametri Thiele/Small pubblicati e con i file di risposta in frequenza e impedenza che VituixCAD importa, privilegiando il costo con il criterio dell'utente, e si controlla che la frequenza di incrocio sia compatibile con la direttività del woofer e con la frequenza di risonanza e la tenuta in potenza del tweeter.

Il quarto passo è la simulazione: cassa e accordo bass reflex, poi crossover attivo in VituixCAD sui dati dei costruttori, con la risposta in asse e fuori asse e il confronto con il criterio di uscita qui sotto. La simulazione sui dati di targa è un risultato provvisorio, come questa pagina dichiara, e diventa utile quando si misura il driver in cassa.

Ci si ferma a tre punti, tutti fuori dal perimetro di una simulazione. La misura della stanza e quella degli altoparlanti in cassa richiedono il microfono e l'interfaccia. Il rilievo geometrico della stanza, PA-020, richiede uno strumento di misura. Gli acquisti, per ADR-027, si fanno alla fine. Fino a quei punti il lavoro procede, e produce una progettazione completa sulla carta, con le scelte motivate.

## Il criterio di uscita

Il traguardo quantitativo dichiarato per il diffusore è 60 Hz-20 kHz entro ±2 dB, con livello di riferimento comune. La verifica minima campiona asse e ±10° nei due piani. Le cinque direzioni hanno esiti individuali. Per descrivere l'andamento fra angoli si usano ulteriori acquisizioni. Questo campionamento è il criterio interno del progetto. La finestra d'ascolto illustrata da Toole usa una media su più direzioni. [Manifesto del confronto su file](../../data/caratterizzazione-demo/manifest.json) · [Toole 2008, §18.2.2, pp. 376-378](https://shop.elsevier.com/books/sound-reproduction/toole/978-0-240-52009-4) · [Toole 2015, §6.1 e figura 20](https://doi.org/10.17743/jaes.2015.0064).

La risoluzione nominale di una finestra di durata $T$ è $1/T$. Una finestra utile di 4 ms dà una spaziatura di 250 Hz. Un periodo a 60 Hz dura circa 16,7 ms. La durata del periodo è un riferimento per giudicare la risoluzione, mentre la banda valida dipende anche dalla finestra e dalla qualità dei dati. Per estendere il risultato al basso occorre un'acquisizione a bassa frequenza con riferimento e sovrapposizione documentati. Se manca, il requisito di 60 Hz resta non verificato. [Toole 2015, §6.1, p. 533](https://doi.org/10.17743/jaes.2015.0064) · [Struck e Temme 1994, §6, pp. 474-476](../../research-vault/paper/struck1994freefield.md) · [Criteri di copertura su file](65-caratterizzazione-aperta-e-dati-di-misura.md).
