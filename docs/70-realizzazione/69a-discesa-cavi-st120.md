# Discesa dei cavi dietro lo Stagecaptain ST-120

MS-327, 27 novembre 2026. Il confronto conserva l'A24 a 30° e le due coppie sul connettore NL4MPXX del [retro quotato](69-retro-a24-e-passaggio-cavi.md). La decisione dipende dallo spazio fra bordo posteriore del ripiano e parete. Il [rapporto numerico](../../data/discesa-st120-a24.json) conserva le quattro alternative e le impronte dei dati di ingresso. Il proprietario riferisce che il ripiano superiore tocca la parete, con luce utile nulla nel punto di contatto.

## La spina e la curva del cavo

Il cavo candidato BITNER LP0285 ha quattro conduttori da 1,5 mm² e guaina Ø9,1 mm. Entrambe le quote rientrano nei limiti dichiarati per la NL4FXX-W-S. Il cavo specifica cinque diametri di raggio minimo, pari a 45,5 mm. Il modello assume prudenzialmente questa quota all'intradosso e usa 50,05 mm sull'asse. [Scheda BITNER, pagine 1-2](https://bitner-cablefactory.com/data/t4txt_photos/09383060420_BiTsound%C2%AEINSTAL%20Speaker%20Cable%20OFC.pdf).

Dal disegno della spina si prende 82,5 mm come lunghezza totale massima. Si somma tutta la sporgenza della presa, 7,05 mm, senza sottrarre la parte che entrerà nell'accoppiamento. Si aggiungono 5 mm ipotetici di tratto rettilineo e il quarto di cerchio. Il tratto verticale inizia quindi a 144,6 mm dalla piastra e circa 25 mm sopra il ripiano. Il raggio della guaina è 4,55 mm. I 110 mm del capitolo 69 sono il primo riferimento geometrico privo di questa curva. [Disegno Neutrik 20003841](https://www.neutrik.com/media/17072/download/NL4FXX-W-S.pdf?v=1).

Neutrik indica la spina a gomito NL4FRX come fuori produzione. Nella pagina della serie FXX le due spine a quattro poli documentate sono W-L e W-S diritte. Il progetto conserva quindi la diritta e confronta una flangia arretrata che ne diminuisce l'ingombro. [NL4FRX](https://www.neutrik.com/en/product/nl4frx), [serie FXX](https://www.neutrik.com/en/neutrik/products/speakon-r-loudspeaker-connectors/speakon-r-cable-connectors/fxx-series).

## Come leggere le quote sul ripiano

Il ripiano superiore nominale misura 1.180 × 300 mm a quota 930 mm. Si pone `Y=0` al bordo davanti e `Y=300` al bordo dietro. Per il cabinet sinistro `X=0` è il bordo laterale esterno. La cassa destra è speculare. Con `F` distanza del punto anteriore del cabinet dal bordo, `p` coordinata trasversale locale crescente verso il lato più arretrato, `D=190`, `t=3` ed `e` arretramento della piastra, l'asse della discesa è a `Y = F + p sin(30°) + (D+t-e+144,6) cos(30°)`. La formula sul rettangolo dà 274,5 mm di profondità e 285,5 mm di larghezza per il cabinet a 30°. [Dati ST-120](../../data/postazione-st120.json).

Si aggiungono 4,55 mm di guaina e 5 mm di margine sia verso il bordo sia verso la parete. Per paragonare lo sgancio si riservano 15 mm di traslazione assiale con una fascia di presa larga 50 mm. Questi valori di progetto distinguono il cavo fermo dallo spazio di manovra. L'effettiva rotazione della ghiera, la presa con le dita e il percorso oltre il ripiano richiedono prova sul posto. Sul ripiano si conservano 10 mm davanti e dietro al rettangolo di appoggio. La sagoma reale e le rientranze restano da riscontrare.

| Variante a 30° | Posizione e arretramento della presa | Luce bordo-parete per cavo fermo | Luce con riserva di sgancio | Esito del modello |
|---|---|---:|---:|---|
| Centrale | `p=110`, `e=0`, `F=10`, bordo laterale cassa a 10 mm | 66,9 mm | 79,9 mm | Tiene la piastra già quotata. L'asse di discesa è a 357,4 mm dal bordo anteriore. |
| Spostata | `p=60`, `e=0`, `F=10`, bordo laterale cassa a 10 mm | 41,9 mm | 54,9 mm | La guaina esce 16,4 mm oltre la fascia laterale del ripiano. La posizione è scartata nel modello. |
| Arretrata al centro | `p=110`, `e=30`, `F=10`, bordo laterale cassa a 10 mm | 40,9 mm | 53,9 mm | La fascia laterale rientra. Serve un vano sigillato con una nuova tavola costruttiva. |
| Compatta | `p=60`, `e=30`, `F=14`, bordo laterale cassa a 24 mm | 19,9 mm | 32,9 mm | Restano 5,84 mm tra guaina e bordo posteriore e 5,11 mm dalla fascia laterale nello scenario di sgancio. |

Con la variante compatta lo spazio nominale per il telaio dello schermo passa da 569 a 541 mm. I 540 mm del confronto precedente entrano con circa 1 mm di margine ulteriore oltre alle distanze già riservate. La compatta richiede sedi speculari nei due mobili, mantenendo il verso di montaggio della flangia. L'arretramento da 30 mm lascia 9,7 mm fra l'inviluppo interno ipotizzato e il woofer. La verifica tiene conto dell'inviluppo corrente e non comprende ingombro reale di un vano, utensili o capicorda.

## Scelta condizionata e verifica

Con circa 80 mm disponibili nel modello si conserva la piastra centrale, che richiede meno lavorazioni. A partire da circa 54 mm si può approfondire la centrale arretrata, conservando spazio per lo schermo. Con circa 33 mm la compatta entra nelle riserve calcolate. Una luce inferiore richiede di rivedere il percorso, la spina o l'accesso alla presa fuori dal ripiano. A filo parete nessuna delle quattro discese rispetta la riserva. Queste soglie valgono per le posizioni in tabella. I decimali facilitano il confronto e non stimano la precisione del mobile installato.

Il cavo candidato ha resistenza massima di 12,8 Ω/km per conduttore a 20 °C. Tre metri di tratta, scelti solo come caso di confronto, danno circa 0,077 Ω per andata e ritorno e 0,17 dB di attenuazione su 4 Ω resistivi. La lunghezza reale dipende dall'ansa e dalla posizione dei finali. Lo schema conserva i quattro conduttori e nessun ritorno comune. [Dati di sezione e resistenza](https://bitner-cablefactory.com/data/t4txt_photos/09383060420_BiTsound%C2%AEINSTAL%20Speaker%20Cable%20OFC.pdf).

Verificati 101 punti del quarto di cerchio contro il massimo analitico. Tre contrasti rendono leggibile la soglia: parete al bordo respinge tutte, parete a 50 mm distingue centrale e compatta nella riserva di sgancio, e spostare soltanto la presa porta la guaina fuori fascia. Il rilascio della piastra resta subordinato alla luce reale, alla possibilità di sgancio e alla tenuta del vano. Le verifiche fisiche restano differite per ADR-055.

## Posizionamento simmetrico degli A24

I due bordi laterali del ripiano fanno da riferimento per le casse. Lo schermo futuro si centra sulla mezzeria a 590 mm da ciascun lato. La base nominale usa il [modello degli ingombri](../50-progettazione/59-studio-ingombri-cabinet.md) con i frontali ruotati a specchio di 30° verso l'interno.

Su ogni lato il punto più esterno del cabinet già ruotato dista 10 mm dal bordo laterale corrispondente. Il punto più avanzato di ciascuna cassa dista 12,7 mm dal bordo anteriore, con pari margine dietro alla sagoma. I centri geometrici in pianta sono a 152,8 mm dal rispettivo bordo laterale e a 150 mm dal bordo anteriore.

Restano 588,9 mm fra gli ingombri delle casse. Accantonando 10 mm di aria per lato, la larghezza totale di schermo e cornice arriva a circa 569 mm al centro del ripiano. Quel limite riguarda la proiezione dei cabinet, con appoggio sul ripiano reale, base dello schermo e percorso delle spine ancora da verificare. Per il ripiano a filo parete si sviluppa la discesa laterale.

## Discesa dai due fianchi esterni a filo parete

Nel layout simmetrico, il centro dell'estremità del corpo della spina posteriore centrale oltrepassa di circa 12 mm il piano della parete nel modello cautelativo, già prima della curva del cavo. Far piegare il cavo verso il lato lascia invariato questo ingombro della spina. Il candidato sposta le due prese sui fianchi esterni, a sinistra sulla cassa sinistra e a destra sulla destra. Si modellano la stessa spina, la stessa curva del cavo e una piastra speculare per lato.

Il centro della piastra candidata è a 125 mm dal frontale del cabinet e a 75 mm dal fondo. Con una piastra da 80 × 70 × 3 mm resta un margine nominale minimo di 7 mm fra il suo contorno e le giunzioni del fianco. La riserva interna esaminata nel capitolo 69 passa a circa 12 mm dall'inviluppo dei driver in profondità. Il passaggio del cablaggio interno, i fissaggi e la tenuta vanno verificati nella revisione della tavola.

Per il fianco sinistro si mantiene X misurata dal bordo sinistro verso la mezzeria, Y dal bordo anteriore verso la parete e Z dal piano del ripiano verso l'alto. Il centro della piastra è a circa (39,9, 119,5, 75) mm. L'asse del cavo avanza per 144,6 mm lungo la normale esterna, con componenti orizzontali negative di modulo cos(30°) e sin(30°), poi scende in verticale. Al termine della curva l'asse passa 85,3 mm fuori dal bordo, a 47,2 mm dal davanti e a 25,0 mm sopra il ripiano. A destra il modello si specchia.

Con raggio della guaina e margine di 5 mm l'ingombro laterale arriva a 94,9 mm. Con i 15 mm di traslazione per lo sgancio e la fascia di presa da 50 mm arriva a 107,9 mm. Il modello lo colloca nei primi 150 mm di profondità dal davanti e lascia il retro libero. La larghezza utile per lo schermo resta quella della disposizione simmetrica.

Il 30 novembre 2026 il proprietario ha confermato lo spazio di circa 11 cm oltre ciascun bordo laterale esterno, nella fascia dei primi 15 cm dal davanti, con discesa libera. Il riscontro basta per sviluppare la variante laterale. La riserva oltre i 107,9 mm del modello è di circa 2 mm alla soglia di 110 mm. La prova di innesto e sgancio a secco dovrà quindi usare spina e cavo effettivi e il cabinet nella posizione prevista.

### Quote nominali per la tavola dei fianchi

La [tavola PDF](../figure/fianchi-a24-20261130/fianchi-a24.pdf) mostra i due fianchi e le piastre in vista esterna. Il [DXF](../figure/fianchi-a24-20261130/fianchi-a24.dxf) è in millimetri. Il [riscontro CAD](../figure/fianchi-a24-20261130/riscontro.json) conserva centri, conteggio dei profili e impronte dei file.

Per riprodurre e verificare in una cartella `build` nuova:

```powershell
python -B tools/tavola_fianchi_a24.py --out build/fianchi-a24-riproduzione
python -B tools/test_tavola_fianchi_a24.py
```

La rilettura verifica 22 profili e le unità del DXF. La prova di integrazione capovolge la diagonale M3 del solo dettaglio destro e verifica che il DXF alterato venga respinto.

Si usa il fianco esterno sinistro per la cassa L e quello destro per la R. Nella tabella ogni coppia è (profondità dal frontale, altezza dal fondo) in millimetri. Le coordinate M3 danno la stessa diagonale, alto-sinistra e basso-destra, guardando ogni piastra dall'esterno. I due pannelli posteriori restano pieni.

| Elemento | Cassa L | Cassa R |
|---|---|---|
| Centro piastra 80 × 70 × 3, foro MDF Ø50 e apertura flangia Ø24,2 | (125, 75) | (125, 75) |
| Quattro centri M4 per piastra, passaggi Ø4,5 nel metallo | (94, 49), (94, 101), (156, 49), (156, 101) | Come L |
| Due fori M3 Ø3,4 nel metallo | (134,5; 87), (115,5; 63) | (115,5; 87), (134,5; 63) |

I centri M4 restano almeno a 16 mm dalle giunzioni del fianco. Fra foro centrale e fori M3 rimangono circa 1,5 mm di metallo. La prova con pezzo e guarnizione deve verificare tolleranza dei fori, tenuta, serraggio e appoggio del connettore.

La coppia LF passa sotto il rinforzo. Per la HF si riserva un corridoio di raggio 8 mm nella finestra esistente, con centro a 70 mm dal fianco esterno e 130 mm dal frontale su entrambe le casse. Il modello lascia almeno 14 mm dal corridoio al bordo della finestra. La revisione del cablaggio deve lasciare un'ansa per estrarre la piastra mantenendo i capicorda scarichi da trazione.

## Assiemi 3D dei due A24

| Cassa | FreeCAD modificabile | STEP |
|---|---|---|
| Sinistra | [A24 L](../figure/fianchi-a24-20261130/assieme/A24-L-fianco.FCStd) | [STEP L](../figure/fianchi-a24-20261130/assieme/A24-L-fianco.step) |
| Destra | [A24 R](../figure/fianchi-a24-20261130/assieme/A24-R-fianco.FCStd) | [STEP R](../figure/fianchi-a24-20261130/assieme/A24-R-fianco.step) |

Ogni file contiene sette solidi in legno e la piastra forata sul fianco esterno. Nel foglio `Quote` si possono modificare centro e diametro del foro MDF e ingombro della piastra. La vista salvata mostra il fianco con la presa. Il pannello posteriore rimane pieno secondo la configurazione laterale. Il modello comprende le forature della piastra e lascia al provino la scelta degli inserti e la verifica della tenuta.

FreeCAD 1.1.4 ha riaperto entrambi i nativi e reimportato entrambi gli STEP. Il controllo verifica solidi, volumi, assenza di sovrapposizioni e apertura sul lato corretto. L'inviluppo interno riservato alla presa resta a 11,7 mm dai driver lungo la profondità e il corridoio HF attraversa la finestra del rinforzo. Spostare il centro di 5 mm propaga la modifica al foro, poi il valore nominale viene ripristinato prima del salvataggio. Controllare ciascun modello come se fosse dell'altra cassa fa fallire la prova. [Riscontro e impronte](../figure/fianchi-a24-20261130/assieme/riscontro-3d.json).

Per verificare i file consegnati dalla postazione Windows:

```powershell
python -B tools/collauda_fianchi_a24.py --check --out docs/figure/fianchi-a24-20261130/assieme
```

Per rigenerare si usa il nativo A24 già verificato del kit del 25 novembre e una cartella di uscita nuova. Il seguente comando ha generato la consegna sul banco FreeCAD già configurato:

```powershell
python -B tools/collauda_fianchi_a24.py --host studio --out docs/figure/fianchi-a24-20261130/assieme
```

La cartella temporanea del banco viene eliminata al termine. La prova a secco verifica inserimento e sgancio della spina, fissaggi, guarnizione e stabilità dell'appoggio prima di autorizzare i tagli.
