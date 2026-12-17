---
generated-from-branch: main
generated-date: 2026-12-16
covers-paths:
  - tools/lint-memoria.py
  - tools/lint-didattica.py
  - tools/didattica.json
  - tools/roadmap-items.yml
last-verified-commit: 4f99da9e4e2429428a251a39b05c952215837f35
---

# Lavoro svolto, chiusura registrata e residuo operativo

La richiesta del proprietario è arrivare a una consegna con cui sapere che cosa fare fino al collegamento di Studio sulla rete di casa. Per raggiungerla serve distinguere il risultato tecnico dalla sua registrazione e dalle condizioni che rimangono esterne. Questa distinzione permette anche di sospendere il tutor senza perdere la documentazione tecnico-didattica del progetto.

## Il risultato era presente, la chiusura aveva un'altra data

Il lavoro MS-410/411 è descritto nel registro operativo e nella memoria. Il work-log conserva l'intestazione del giorno in cui è cominciato:

```markdown
## 2026-12-14 - Verifica-link collaudato e lezioni alla fonte, MS-410/411
```

Le verifiche conclusive del 15 dicembre erano state aggiunte nel corpo di quella voce. Il proprietario aveva poi salvato il progetto nel commit `776bbb8`. Il controllo della memoria non cerca ogni data nella prosa: estrae le intestazioni del formato dichiarato e prende la più recente. Questo è il codice effettivo di `tools/lint-memoria.py`:

```python
def ultima_voce_worklog():
    testo = io.open(WORKLOG, encoding="utf-8").read()
    date = RE_VOCE.findall(testo)
    return (max(date) if date else None), testo
```

Il confronto successivo segnala un commit di codice quando la sua data supera quella dell'ultima intestazione. Di conseguenza il commit del 15 risultava successivo al lavoro registrato il 14, anche se il risultato era già spiegato. La presenza dei file e dei paragrafi non crea da sola un riscontro strutturato della chiusura.

## Registrare il fatto osservato senza riscrivere l'inizio

La riconciliazione conserva MS-410/411 e aggiunge il riscontro datato della chiusura. MS-412 riporta il commit del progetto, i trentasei file preparati, la coincidenza delle impronte, il commit delle ventidue lezioni nel template e la successiva correzione di tre file. Le ricevute rimangono nei rispettivi progetti. La voce aggiunta il 16 dichiara che indicizza verifiche osservate il 15, così che data dell'osservazione e data della registrazione siano distinguibili.

Non occorre modificare l'algoritmo per questo caso. Il rilievo iniziale e il successivo controllo hanno lo stesso consumatore e lo stesso codice; cambia il riscontro documentale che mancava nel formato riconosciuto. La nuova voce cita i contenuti verificati e i loro riferimenti: una data recente scritta senza quel collegamento avrebbe soltanto fatto tacere il sensore.

Il limite del controllo resta dichiarato. Il massimo delle date è un sensore di ritardo e non certifica che ogni modifica di ogni commit sia spiegata. La verifica del perimetro e delle impronte conserva un contratto diverso, per questo il riscontro di chiusura li accompagna.

## L'agenda conserva il residuo, la storia conserva il percorso

La roadmap operativa nasce da `tools/roadmap-items.yml`. Quando una voce è conclusa, il suo identificativo esce dalla lista attiva e rimane citato nella storia con data e criterio di completamento. Il registro delle azioni differite conserva apertura, aggiornamenti ed esito corrente; un'intestazione che dichiara il testo storico impedisce di leggere uno stato di ottobre come istruzione di dicembre.

Le ventidue lezioni ricevute dal template non sono altrettante attività ancora da svolgere. I requisiti storici di PA-003 si verificano separatamente: alcuni riguardano strumenti generici del template e non la consegna dei monitor. Analogamente l'OCR storico è concluso sul perimetro dichiarato, mentre le nuove letture tematiche e la manutenzione del vault rimangono attività aperte. La distinzione impedisce di rigenerare un'intera biblioteca per completare un esercizio di mixing.

Il tutor costituisce un caso diverso dalla chiusura tecnica. L'adozione e la configurazione sono conservate, ma ADR-070 lo sospende per privilegiare lo sviluppo. R46 esce dall'agenda attiva per questa decisione; nessuna unità viene dichiarata erogata o superata. La timeline conserva entrambe le decisioni, l'adozione e la sospensione.

## La pratica adottata deve avere un’istanza eseguita

Il controllo didattico era nel pacchetto modello, mentre la chiusura dei progetti cerca i controlli in tools e scripts. Non esisteva ancora la copia nativa: la pratica era adottata ma quel controllo non veniva eseguito. L’esecuzione diretta nel modello non era una scorciatoia equivalente, perché il programma determina la propria radice con questa istruzione:

```python
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
```

Nel modello la radice calcolata è quella del pacchetto; nella copia tools/lint-didattica.py è quella del progetto. I tre strumenti sono stati istanziati senza modificarne il codice e tools/didattica.json dichiara percorsi e inizio del controllo formale. La pratica risale al settembre precedente; la nuova istanza pretende le dichiarazioni dal 16 dicembre. Questo confine è dichiarato e non certifica retroattivamente le dichiarazioni formali precedenti; rimandi, schede e promesse mantengono il proprio controllo.

Il primo avvio nativo ha rilevato una nuova voce priva del rimando didattico. Dopo la dichiarazione riconosce diciassette schede e diciassette rimandi, senza promesse aperte; i quindici autotest passano. Le tre controprove usano il verificatore reale: adozione senza file rifiutata, copia intera accettata, rimozione di un file di nuovo rifiutata. La ricetta e la lezione L-024 sono state portate alla fonte canonica.

## La consegna ha un confine verificabile

La disponibilità del software, le prove su file e la preparazione della procedura precedono il trasferimento. La prima connessione sulla rete di casa richiede valori che dipendono da quella rete; il collaudo del deposito richiede inoltre TrueNAS già preparato nel suo progetto. I collaudi acustici e dei dispositivi dipendono dalla riapertura delle verifiche fisiche. Queste dipendenze devono essere esplicite nella consegna, senza trasformarsi in richieste immediate di collegamenti, misure o acquisti.

Quando il progetto cambia ancora, la stessa regola guida l'aggiornamento: registrare il risultato tecnico, registrare la chiusura osservata e aggiornare nello stesso giro il solo residuo operativo. Il registro operativo alimenta la timeline; il master didattico indica questo approfondimento; memoria e schede di stato portano il punto da cui riprendere.
