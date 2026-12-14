# Eccezioni che scadono quando cambia il contenuto

Il primo audit del pacchetto di anonimizzazione non coincide con la semplice esecuzione del riconoscitore. Nel progetto esistono listini pubblici e coordinate di figure. Il primo gruppo può sembrare un importo riservato; il secondo può contenere sequenze di cifre che passano la verifica di Luhn, nata per controllare i numeri delle carte di pagamento. Il riconoscimento della forma è corretto, mentre il significato dipende dal documento.

## La scorciatoia fragile

Il modello offre esclusioni per prefisso e categoria. Questa forma serve a contenuti omogenei distribuiti da altri, ma usarla per tutti gli importi sotto `docs/` avrebbe tolto dal controllo anche una fattura aggiunta domani. L'eccezione avrebbe avuto una durata maggiore della revisione che la giustificava. Limitarsi a ignorare l'avviso avrebbe invece lasciato la chiusura bloccata dai listini.

Il meccanismo preesistente decide dalla coppia percorso e categoria:

```python
voce = next((v for v in voci if percorso.startswith(v["prefisso"]) and cat in v["categorie"]), None)
```

Quel confronto resta per le esclusioni del modello. La scelta locale è aggiungere un controllo più preciso prima di applicarlo.

## Legare la decisione al contenuto letto

In `tools/Test-Anonymization.py`, `escludi_per_decisione` rilegge la riga completa e costruisce il messaggio da improntare:

```python
payload = cat + "\0" + path + "\0" + lines[r[1]-1].rstrip("\r")
digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
```

L'anteprima del rapporto è tagliata e non può fare da identità del contenuto. L'impronta usa perciò l'intera riga, compresa la parte oltre l'anteprima. Categoria e percorso impediscono che la decisione valga per un altro riconoscitore o per una copia spostata. Il numero di riga resta fuori: aggiungere una premessa non modifica il contenuto già letto.

La configurazione privata richiede anche il motivo. Una corrispondenza senza motivo resta un riscontro. Il dato reale non entra nel sorgente, e la lista delle eccezioni non viene pubblicata. Il compromesso è esplicito: una modifica legittima del listino richiede una nuova lettura e un'impronta nuova. È il costo che impedisce a una vecchia decisione di nascondere contenuto mai valutato.

## Le prove che distinguono i due comportamenti

Prima dell'implementazione falliscono l'ammissione della riga verificata e il suo passaggio nella CLI. Dopo la correzione la stessa riga passa. Cambiare il prezzo, aggiungere testo oltre l'anteprima, copiare la riga in un altro file o togliere il motivo la fa riemergere. Un nominativo aggiunto blocca il processo; un file ignorato resta privato, mentre un nuovo file non ignorato viene controllato.

L'audit ha trovato anche una seconda distanza fra riconoscimento e risultato: la categoria dei percorsi personali era prodotta da `analizza` e mancava dalla lista `ordine` del riepilogo. La prova locale costruisce un solo percorso e richiede un avviso nel risultato. Prima della correzione leggeva zero; ora legge uno. Una categoria rilevata internamente deve essere visibile anche all'operatore.

Per estendere questo schema, aggiungere una prova che reintroduca il dato nella superficie effettivamente controllata. Non costruire l'esito verde aggiungendo un'esclusione per tutta la cartella della nuova prova. La [procedura operativa](../../docs/10-ambiente/anonimizzazione-e-controlli.md) conserva comandi e limiti del controllo.

## La fixture deve rispettare anche il perimetro di lavoro

Nel giro successivo il censimento degli hook fa emergere una cartella vuota che Git non riesce a leggere. Il prefisso e la data la legano alla prova dei modelli tipografici. La suite era verde per il contenuto, mentre la sua destinazione temporanea era sbagliata. I due fatti richiedono osservazioni diverse.

La versione precedente creava la fixture sotto la radice del progetto per mantenerla nella vista di Git. Spostarla semplicemente fuori avrebbe fatto saltare il file corretto dal filtro e svuotato la prova. La versione corrente crea invece un repository Git isolato nella cartella temporanea e vi copia i tre strumenti reali. I loro percorsi risolvono la radice della fixture; i file della prova sono visibili a Git. Restano le asserzioni sulla prosa realmente modificata e sui modelli protetti con e senza override.

L'audit degli eventi tempfile osserva sedici creazioni nel processo della suite. Prima della correzione sono fuori dall'area assegnata pur con la suite verde; dopo sono tutte nell'area assegnata e rimosse. La ricevuta distingue questa proprietà dall'esito delle verifiche tipografiche. Il controllo dello scratchpad, da solo, non avrebbe mai trovato il residuo creato altrove.
