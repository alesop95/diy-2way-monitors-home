# Reflex, direttività e cabinet: progetto nominale completato

Stato del 25 novembre 2026. Questa pagina completa i confronti e i dettagli geometrici rimasti aperti nella [relazione 63](63-sistema-autonomo-driver-e-collaudo.md). I calcoli, le tavole e gli assiemi sono stati eseguiti; rimangono nominali finché non esistono misure degli esemplari e del sistema montato. Le verifiche fisiche restano sospese per ADR-055. Nessun acquisto, taglio o nuovo profilo operativo è autorizzato da questa consegna.

## Risultato e scelta di continuità

A24 chiusa con SB16/SB26 rimane la base di studio già proposta. La trasformazione LT nominale più HP35 raggiunge il bersaglio matematico a 60 Hz. Il confronto quantifica le alternative reflex attraverso ingombro, occupazione e velocità del condotto. C24 offre più volume nominale di A24. [Trasformazione per la cassa chiusa, Linkwitz Lab, § 9](https://www.linkwitzlab.com/filters.htm#9) · [Calcolo HP35/LT](../../../research-vault/sistema-autonomo-20261120/fattibilita-basso.json) · [Varianti nominali](../../../config/cabinet/progetto-candidato.json)

Il [rapporto numerico](../../../research-vault/completamento-20261125/risultati.json) contiene 108 scenari reflex, 27 scenari di incrocio/offset e 18 ipotesi elettriche. Conserva anche i condotti che non entrano: 36 scenari rispettano la condizione geometrica rettilinea, contando tre valori di perdita per geometria. Le figure sono direttamente apribili: [chiusa/reflex](../../figure/completamento-20261125/chiusa-reflex.svg), [condotto](../../figure/completamento-20261125/condotto-ingombro-velocita.svg), [direttività](../../figure/completamento-20261125/direttivita-ideale.svg), [condensatore e livelli](../../figure/completamento-20261125/condensatore-e-livelli.svg).

## Il circuito reflex e la sua verifica

![Confronto nominale della cassa chiusa protetta e dei tre accordi reflex.](../../figure/completamento-20261125/chiusa-reflex.svg)

Il modello usa frequenza normalizzata $z=jf/f_s$, rapporto $h=f_b/f_s$, rapporto dei volumi $\alpha=V_{as}/V_b$ e resistenza del condotto rappresentata da $Q_p$. Si risolve l'ammettenza della cavità; non si divide per un'impedenza infinita nel punto di accordo ideale.

$$ Y(z)=z+\frac{h^2}{z+h/Q_p},\qquad D(z)=\left(z+\frac{1}{Q_{ts}}+\frac{1}{z}\right)Y(z)+\alpha . $$

$$ H_w=\frac{zY}{D},\qquad H_p=-\frac{zh^2}{(z+h/Q_p)D},\qquad H_{tot}=H_w+H_p=\frac{z^2}{D}. $$

Il segno del condotto è parte del risultato: sotto accordo i contributi possono cancellarsi. La prova modifica quel segno, osserva il fallimento e verifica il ripristino del sorgente. Nel caso senza perdite, con $h=1$, $\alpha=\sqrt{2}$ e $Q_{ts}=\sin(\pi/8)$, il modello coincide con un Butterworth del quarto ordine: modulo $1/\sqrt{2}$ a $f_b$ e pendenza asintotica di 24 dB/ottava. All'accordo ideale la corsa del cono si annulla mentre il condotto continua a emettere.

Il circuito equivalente di Small distingue assorbimento, fughe e perdita del condotto. Qui si modella la sola resistenza del condotto con $Q_p$ ipotetico pari a 5, 10 o 20. Rimangono fuori dal modello induttanza di bobina, compressione e turbolenza. Dagli appunti EEASE II, capitoli 4-5, le relazioni $F=Bl\,i$ ed $e_m=Bl\,u$ danno il termine motorio $(Bl)^2/Z_m$ all'ingresso elettrico, con $Z_m$ riferita alla velocità del diaframma. Questa relazione collega il modello meccanico alla misura d'impedenza ai morsetti. [Small, parte I, p. 365, figura 1 ed equazione (3)](https://aes.org/publications/elibrary/elibrary-page/?id=1967) · [Appunti EEASE II](../../../knowledge/wiki/sources/eease-2.md)

La parte IV di Small fornisce i coefficienti del B4. Eliminando le frazioni da $H_{tot}$ nel caso senza perdite si ottiene il denominatore seguente. [Small, parte IV, p. 636](https://aes.org/publications/elibrary/elibrary-page/?id=1941)

$$ P(z)=z^4+a_1 z^3+a_2 z^2+a_1 z+1,\qquad a_1=\sqrt{4+2\sqrt{2}},\quad a_2=2+\sqrt{2}. $$

Per $a_2$, nel facsimile il valore decimale stampato è 3,1412. La forma esatta vale 3,41421356. Usare il decimale stampato darebbe -1,15 dB alla frequenza di accordo, contro -3,01 dB della forma esatta. Il test confronta $H_{tot}$ e $z^4/P(z)$ in modulo e fase su 161 frequenze da 4 a 400 Hz. Lo scarto complesso massimo misurato è $7{,}41\times10^{-16}$. [Small, parte IV, p. 636](https://aes.org/publications/elibrary/elibrary-page/?id=1941) · [Test B4](../../../tools/test_acustica_cabinet.py)

## Lunghezza, volume e velocità del condotto

![Ingombro rettilineo e velocità di picco per i condotti dello studio.](../../figure/completamento-20261125/condotto-ingombro-velocita.svg)

Il volume utile e la lunghezza si calcolano insieme. Nel calcolo del volume spostato entra il tratto del tubo interno alla cavità. La correzione delle estremità di 1,46 raggi interni e la parete del tubo da 2 mm sono parametri di questo scenario. [Ipotesi di geometria](../../../config/cabinet/progetto-candidato.json) · [Calcolo del tubo](../../../tools/acustica_cabinet.py)

$$ f_b=\frac{c}{2\pi}\sqrt{\frac{A_i}{V_b L_{eff}}},\qquad L_{eff}=L+1{,}46r,\qquad V_b=V_0-A_o(L-t). $$

Qui $L$ è la lunghezza fisica complessiva, $t$ lo spessore del pannello e $A_i,A_o$ le aree interna ed esterna del tubo. La soluzione positiva deve lasciare una cavità di volume positivo. La condizione nominale richiede il tratto interno e un diametro di luce davanti alla bocca per lo scenario rettilineo. [Calcolo e controllo della geometria](../../../tools/acustica_cabinet.py) · [Criterio di ingombro](../../../config/cabinet/progetto-candidato.json)

Il volume $V_0$ sottrae una stima di 1,5 L di occupazione complessiva, comprensiva del rinforzo. La tabella usa i volumi del modello e i guadagni derivati dalla configurazione nominale. [Ipotesi di occupazione](../../../config/cabinet/progetto-candidato.json) · [Risultati, sezione `sealed`](../../../research-vault/completamento-20261125/risultati.json)

| Cabinet | Woofer | Volume prima del tubo L | Guadagno massimo LT+HP35 dB |
|---|---|---|---|
| A24 | SB16 | 9,664 | 3,28 |
| B27 | SB15 | 7,237 | 3,68 |
| C24 | SB16 | 12,016 | 2,60 |

La tabella estrae quattro casi con $Q_p=10$ e HP35. Velocità ed escursione sono massimi fra 20 e 500 Hz con eccitazione corrispondente a 90 dB SPL RMS ideali in campo intero a un metro. [Calcolo `radiation_requirements`](../../../tools/studio_completamento.py) · [Risultati, sezione `reflex`](../../../research-vault/completamento-20261125/risultati.json)

| Cabinet | Accordo Hz | Diametro mm | Lunghezza totale mm | Risposta 60 Hz dB | Mach picco | Corsa picco mm |
|---|---|---|---|---|---|---|
| A24 | 40 | 30 | 115,6 | -2,78 | 0,037 | 2,47 |
| A24 | 50 | 40 | 128,5 | -2,32 | 0,031 | 2,28 |
| B27 | 45 | 30 | 123,8 | -2,28 | 0,049 | 3,30 |
| C24 | 40 | 30 | 88,2 | -1,72 | 0,045 | 2,60 |

Small collega il volume spostato $V_d=S_dx_{\max}$ al limite di escursione e mostra che il massimo può cadere sotto la banda utile. Ricalcolando lo scenario A24/40 Hz/30 mm con $Q_p=10$ e lo stesso livello di riferimento, il picco di corsa senza passa-alto è 8,37 mm a 20 Hz, al bordo inferiore della griglia. Con HP35 il picco è 2,47 mm a 72,19 Hz. Entrambi sono valori di picco su un solo lato e si confrontano con i 4,5 mm nominali del woofer. [Small, parte II, pp. 438-439, equazione (37) e figura 17](https://aes.org/publications/elibrary/elibrary-page/?id=1959) · [Calcolo della corsa](../../../tools/studio_completamento.py) · [SB16PFCR25-8, escursione dichiarata](https://sbacoustics.com/wp-content/uploads/2024/01/6in-SB16PFCR25-8.pdf)

Small indica di misurare prima i parametri del driver e poi quelli del sistema assemblato. I due riscontri entrano nella scheda del prototipo. [Small, parte III, p. 553, § 13](https://aes.org/publications/elibrary/elibrary-page/?id=1951) · [Scheda di collaudo](../../70-realizzazione/70a-scheda-collaudo-a24.md)

Il caso C24/40 Hz rientra nel bersaglio nominale a 60 Hz. Il numero di Mach 0,05 è una soglia ipotizzata nello studio. Il confronto riguarda un modello concentrato e geometrie rettilinee, con gli esiti di ingombro nel rapporto numerico. [Soglia tracciata nella figura](../../../tools/figure_completamento.py) · [Risultati, sezione `reflex`](../../../research-vault/completamento-20261125/risultati.json) · [Small, parte II, vincoli del condotto](https://aes.org/publications/elibrary/elibrary-page/?id=1959)

## Direttività e centri acustici

![Direttività verticale ideale con LR4 a 2600 Hz e condensatore da 47 µF; centri acustici coincidenti in profondità.](../../figure/completamento-20261125/direttivita-ideale.svg)

Per ciascun driver si considera un pistone di area equivalente alla superficie efficace $S_d$. Il diagramma normalizzato usa l'approssimazione dell'apertura circolare su baffle rigido. [Modello di Russell](https://www.acs.psu.edu/drussell/demos/baffledpiston/baffledpiston.html) · [Geometrie e aree efficaci usate](../../../data/driver-geometria.json)

$$ D(\theta,f)=\frac{2J_1(ka\sin\theta)}{ka\sin\theta},\qquad a=\sqrt{S_d/\pi},\quad k=2\pi f/c . $$

Per continuità il valore sull'asse è uno. La somma complessa conserva anche il segno oltre il primo nullo. Il programma integra l'apertura con quadratura deterministica. La prova usa $2J_1(1)=0{,}88010117149$ e il primo zero positivo a 3,83170597021. [NIST DLMF, § 10.2.2, serie di $J_\nu$](https://dlmf.nist.gov/10.2.E2) · [NIST DLMF, § 10.21, zeri](https://dlmf.nist.gov/10.21) · [Prova di regressione](../../../tools/test_acustica_cabinet.py)

Alla somma LR4 si applicano la proiezione dell'interasse verticale e un offset di profondità ipotetico. Nel piano orizzontale la proiezione dell'interasse verticale è nulla. [Linkwitz Lab, filtri LR4](https://www.linkwitzlab.com/filters.htm#3) · [Implementazione della somma angolare](../../../tools/acustica_cabinet.py)

$$ H=H_{LP}D_w+H_{HP}D_t e^{jk(d\sin\theta+\Delta z\cos\theta)} . $$

Gli incroci a 2,0/2,6/3,2 kHz e gli offset -20/0/+20 mm sono ipotizzati. A 2,6 kHz e ±10°, con offset zero e senza condensatore, il calcolo dà -1,52 dB per SB16 con interasse 132 mm e -1,20 dB per SB15 con interasse 119 mm. Con offset +20 mm, il risultato A24 arriva a -5,70 dB da un lato. La scelta del ritardo richiede la fase relativa delle due vie montate. [Risultati, sezione `directivity`](../../../research-vault/completamento-20261125/risultati.json) · [Misura e somma su file](../../50-progettazione/66-somma-acustica-e-crossover-su-file.md)

## Condensatore e livelli: che cosa ora è calcolato

![Effetto del condensatore e richieste elettriche nei guadagni ipotizzati.](../../figure/completamento-20261125/condensatore-e-livelli.svg)

Il condensatore da 47 µF entra nel modello con un carico puramente resistivo di 3,2 ohm, pari alla resistenza DC di targa. Il polo vale 1058,21 Hz. A 2,6 kHz il ramo perde 0,666 dB e anticipa di 22,15°. La somma ideale scende di 0,489 dB sull'asse. La taratura deve includere l'effetto del condensatore sul ramo reale. [SB26STCN-C000-4, resistenza DC](https://sbacoustics.com/wp-content/uploads/2020/02/SB26STCN-C000-4.pdf) · [Funzione `series_capacitor_response`](../../../tools/acustica_cabinet.py) · [Risultati `capacitor_resistive_model`](../../../research-vault/completamento-20261125/risultati.json)

$$ H_C(j\omega)=\frac{j\omega RC}{1+j\omega RC}. $$

Le ipotesi partono da +16 dBu di massimo dichiarato per l'interfaccia, preguadagno -12 dB e limite software di sviluppo Main -6 dB. Le richieste teoriche in tabella includono il massimo della LT+HP35 nominale e il margine dello shelving di ascolto, con guadagni di amplificazione ipotizzati di 20/26/32 dB. [Guida UMC1820, specifiche](https://cdn-media.empowertribe.com/2b9a46d7e1104b78b8881f726c18a4d0/QSG_BE_0805-AAN_UMC1820_WW.pdf) · [Ipotesi DSP](../../../data/driver-candidati.json) · [Calcolo delle richieste elettriche](../../../tools/studio_completamento.py) · [Risultati `electrical_hypotheses`](../../../research-vault/completamento-20261125/risultati.json)

| Cabinet, modo ascolto | Guadagno ipotetico dB | Richiesta woofer Vrms | Equivalente resistivo 8 ohm W |
|---|---|---|---|
| A24 | 20 | 11,30 | 15,97 |
| A24 | 26 | 22,55 | 63,56 |
| A24 | 32 | 44,99 | 253,03 |
| B27 | 26 | 23,62 | 69,72 |
| C24 | 26 | 20,85 | 54,36 |

Con alimentazione 32 V, il limite teorico di una sinusoide differenziale BTL con picco pari all'alimentazione è $32/\sqrt{2}=22{,}63$ Vrms. La domanda di 44,99 Vrms eccede quel tetto. I 63,56 W della tabella sono il calcolo su 8 ohm resistivi, prima di cadute, limiti di corrente e comportamento del driver. La potenza di targa del tweeter va letta con le condizioni di prova del produttore. [Limiti del modello elettrico](../../../tools/studio_completamento.py) · [Misura della configurazione BTL, TI, § 3.1](https://www.ti.com/lit/an/sloa068a/sloa068a.pdf) · [Scheda SB26STCN-C000-4](https://sbacoustics.com/wp-content/uploads/2020/02/SB26STCN-C000-4.pdf)

## Cabinet, frontali e distinta

Il diametro posteriore del cestello e il cerchio dei fissaggi provengono dai disegni del produttore. Il gioco diametrale di 1 mm e la profondità di incasso pari alla flangia sono ipotesi di lavorazione. La tabella applica tali ipotesi alle quote lette. [Disegno SB16](https://sbacoustics.com/wp-content/uploads/2024/01/6in-SB16PFCR25-8.pdf) · [Disegno SB15](https://sbacoustics.com/wp-content/uploads/2020/02/5in-SB15NRX2C30-8.pdf) · [Disegno SB26](https://sbacoustics.com/wp-content/uploads/2020/02/SB26STCN-C000-4.pdf) · [Quote e assunzioni CAD](../../../config/cabinet/progetto-candidato.json)

| Variante | Taglio woofer mm | Incasso woofer mm × profondità | Taglio tweeter mm | Incasso tweeter mm × profondità | Interasse mm |
|---|---|---|---|---|---|
| A24/C24 | 145,5 | 177 × 4,1 | 47,15 | 73 × 3 | 132 |
| B27 | 124,9 | 151 × 6,5 | 47,15 | 73 × 3 | 119 |

I centri dei quattro fissaggi seguono i cerchi di targa. Il ponte fra gli incassi è di 7 mm. Il rinforzo è un settimo pannello con finestra, bordo 20 mm, arretramento di 20 mm dal lato interno del frontale e quota inferiore 201 mm. Il modello controlla le collisioni fra i pannelli e con gli inviluppi dei driver. [Assunzioni CAD](../../../config/cabinet/progetto-candidato.json) · [Verifiche e volumi, sezione `cabinet_details`](../../../research-vault/completamento-20261125/risultati.json)

| Cabinet | Legno per diffusore L | Solidi di legno | Distinta per coppia |
|---|---|---|---|
| A24 | 6,639 | 7 | 14 pezzi, prima di sfridi e prove di fresatura |
| B27 | 5,844 | 7 | 14 pezzi, prima di sfridi e prove di fresatura |
| C24 | 7,455 | 7 | 14 pezzi, prima di sfridi e prove di fresatura |

Le giunzioni sono a battuta incollata nel modello, senza una verifica strutturale della colla o del serraggio. Sigillatura, assorbente, passacavi e terminali non hanno ingombri esecutivi definitivi: rimangono compresi nell'occupazione nominale da riscontrare. Non si inventano fresature per connettori ancora da scegliere.

La consegna raccoglie FCStd, STEP, DXF, tavole PDF/SVG e distinta CSV. FreeCAD 1.1.4 ha verificato riapertura, sette solidi, volumi, assenza di sovrapposizioni e reimportazione STEP. La mutazione della larghezza di 10 mm è stata ricomputata e ripristinata. Un raggio errato ha fatto fallire il confronto dei volumi. CADCraft 0.20.1 ha riletto dodici profili per variante. [Ricevuta e impronte](../../../research-vault/completamento-20261125/consegna.json) · [Indice della consegna locale](../../../build/consegna-completamento-20261125/README.md)

## Sequenza replicabile eseguita

Sulla postazione Windows, dalla radice di questo repository:

```powershell
cd "E:/diy-2way-monitors-home"
python tools/studio_completamento.py
python tools/figure_completamento.py
python tools/cabinet-dettagli-cadcraft.py --out build/completamento-20261125-cadcraft-verificato
python tools/collauda-cabinet-dettagli.py --host studio --out build/completamento-20261125-freecad-verificato --gui
python tools/consegna_documenti.py
python tools/consegna_completamento.py
python -m pytest tools/test_acustica_cabinet.py tools/test_progetto_cabinet.py tools/test_studio_completamento.py tools/test_consegna_cabinet.py tools/test_figure_completamento.py tools/test_consegna_completamento.py -q
python tools/studio_completamento.py --check
python tools/figure_completamento.py --check
python tools/consegna_completamento.py --check
```

I comandi di generazione CAD e figure richiedono destinazioni di lavoro nuove. Con risultati già presenti, si eseguono prima i controlli; per rigenerare si conserva la cartella precedente e si ricreano i percorsi indicati. Gli SVG pubblicati invariati vengono riconosciuti, quelli cambiati passano dal generatore con archivio della versione precedente. Il nome SSH del collaudo è quello della postazione su cui il comando è stato eseguito; su un clone va passato il proprio alias verificato. FreeCAD riceve soltanto il banco temporaneo; non vengono modificati servizi audio o installazioni ordinarie e non vengono rimossi file remoti.

## Troubleshooting osservato

### Ricostruire senza il vecchio kit in build

La prova del 25 novembre successiva a MS-319 ha estratto i soli sorgenti del commit dcb5e18. I generatori non trovavano i font perché li cercavano nella copia ignorata di un kit precedente; tre test della consegna richiedevano anche CAD e PDF già generati. I verdi precedenti descrivevano la postazione su cui erano stati eseguiti e non dimostravano quel caso.

La selezione condivisa in tools/font_personali.py usa prima l'argomento esplicito, poi DIY_STUDIO_FONT_DIR, quindi la skill dell'account attivo e i font installati. Un percorso esplicito incompleto fallisce; non viene sostituita la famiglia tipografica. Le figure registrano gli hash dei font, le tavole anche quello del modulo che li seleziona. Nessun font viene installato o pubblicato nel repository. Per le figure è disponibile --font-dir; per le tavole resta --font.

I test del manifesto costruiscono file opachi in una cartella temporanea e verificano composizione e alterazioni prima/dopo la firma. Non attestano la validità di un FCStd o di uno STEP. Questa rimane coperta dai generatori e dai collaudi reali. tools/test_ricostruzione_sorgenti.py esegue grafici e CADCraft da una copia senza i vecchi build e confronta gli SVG ricostruiti con le figure correnti; prova anche il rifiuto della risorsa mancante. I comandi osservati sulla postazione sono:

```powershell
cd "E:/diy-2way-monitors-home"
python tools/test_font_personali.py
python tools/test_ricostruzione_sorgenti.py
python tools/test_consegna_completamento.py
```

La ricostruzione del kit finale richiede ancora i CAD realmente collaudati e il PDF corrente: le fixture dei test non li sostituiscono. Le prove su cartelle temporanee richiedono i permessi appropriati nell'ambiente Windows, come descritto sotto.

### FreeCAD rifiuta un alias del foglio

Osservato su Ubuntu il 25 novembre, FreeCAD 1.1.4: gli alias W, H e T vengono rifiutati, mentre D e i nomi prefissati DimW/DimH/DimT sono accettati. Una prova sul foglio nudo ha isolato il problema prima di cambiare il modello. La correzione usa il prefisso Dim per tutte le quote. Il primo rapporto conserva il fallimento; il successivo collaudo dei solidi e la prova negativa sono riusciti.

### Il sandbox Windows nega il file temporaneo della prova

Osservato il 25 novembre: la suite del rapporto ha incontrato PermissionError nella cartella temporanea, prima di produrre il JSON. La stessa suite eseguita con il permesso di esecuzione appropriato passa, inclusi alterazione del risultato e pulizia. Non è stato cambiato il codice fisico per aggirare il problema.

### La vista PNG del CAD ha sfondo scuro

L'esportazione PNG predefinita di CADCraft usa il fondo del modello. Le tavole PDF/SVG sono su carta bianca; la verifica di stampa è stata fatta sul PDF reso con PdfCraft. Le viste FreeCAD usano impostazioni GUI isolate e colori del design system, senza cambiare le preferenze ordinarie del proprietario.
