# Pacchetti pertinenti e token economy

Il 18 dicembre 2026 il proprietario delega la selezione dei pacchetti pertinenti e chiede di verificare compatibilità e idempotenza anche per Codex. Il riepilogo precedente mostrava ottanta rinvii senza le motivazioni: alcuni indicavano una capacità già disponibile sulla macchina, altri la sospensione del tutor o l’assenza di un lavoro specifico. Il registro conserva le ragioni, non ottanta giudizi di inutilità.

## Scelta per il lavoro corrente

| Capacità | Scelta | Riscontro e limite |
|---|---|---|
| Misura con ccusage | Usare la catena già presente e correggerne i riscontri | Frontend comune ai due client, versione 20.1.3 fissata, errori distinti da consumo nullo. Baseline Codex offline su sei giornate. Nessuna seconda installazione negli account. |
| RTK | Primo candidato per un pilota di compressione degli output | La fonte dichiara supporto a Claude e Codex. Binario, integrazione automatica e risparmio sul progetto ancora da collaudare; nessun hook attivato. |
| Instradamento e riserva | Conservare i meccanismi esistenti, con i loro limiti | Codex riceve modello e sforzo nei ruoli di progetto; la mod interna di Claude usa eventi propri. Generare un ruolo non dimostra l’instradamento di una sessione reale. |
| scientific-skills | Riesaminare una selezione per il metodo scientifico richiesto dal prossimo lavoro | La mappa non richiede installare l’intera raccolta. Le procedure già disponibili per EEASE, prove e bibliografia restano operative. |
| diagram-design | Collegare l’eventuale adozione a un diagramma tecnico concreto | Il progetto usa già Mermaid e CAD. Una figura editoriale autonoma è un caso distinto, da scegliere quando serve. |
| context-mode e headroom | Conservare il rinvio all’introduzione di nuovi servizi | Le fonti dichiarano supporto Codex, ma occorre qualificare conservazione dei dati, servizi e beneficio rispetto alla soluzione più semplice. Nessun proxy o nuova memoria globale introdotti. |

L’installazione locale di un duplicato e l’uso della catena di macchina sono decisioni diverse. Il censimento nel registro del progetto conserva questa distinzione. La delega non modifica la disciplina di commit, push e deploy manuali e non riapre tutor o prove fisiche.

## Tre proprietà da verificare separatamente

Compatibilità: lo strumento deve poter svolgere il compito nel client usato. Idempotenza: una seconda esecuzione deve conservare lo stato desiderato senza doppioni, e una copia incompleta deve poter essere riparata. Qualifica in esercizio: il meccanismo deve essere effettivamente disponibile e attivo nella sessione e nel perimetro dichiarati.

La parità di istruzioni, wrapper e ruoli non rende eseguibile dentro Codex una mod interna di Claude. Un controllo della cartella cache non dimostra che un plugin Codex sia installato e attivo. L’audit ha quindi verificato i frontend di macchina, senza installazioni negli account reali.

## Correzioni e prove

`Consumo-Agenti.ps1` ora usa la versione fissata di ccusage e seleziona esplicitamente Claude o Codex per ogni radice. Il modo JSON emette soltanto JSON. Un report valido e vuoto restituisce zero; comando fallito o schema sconosciuto restituiscono un valore nullo, lo stato di errore e uscita non nulla. Il dettaglio riusa i report già letti. La valuta, dove fornita dallo strumento, è un valore nozionale e non una fattura del piano in abbonamento.

`Installa-Plugin.ps1` legge per Codex il registro esposto dalla CLI tramite `codex-plugin-stato.py`. Distingue attivo, disabilitato, assente e stato indeterminato. Conserva una disabilitazione esplicita, non installa quando lo stato è sconosciuto e verifica l’esito dopo l’installazione. La lettura è limitata nel tempo; il timeout termina anche i processi figli avviati dalla sonda. Le prove verificano la conservazione dei file di account fittizi. Nessun plugin è stato installato negli account reali in questa passata; la CLI può contattare il proprio catalogo e aggiornare le proprie cache.

Le prove iniziali avevano dieci casi: otto fallivano e due controlli di doppia esecuzione già passavano. Le quindici prove finali passano, compresi cache orfana riparata senza forzatura, schema inatteso, stato disabilitato, preservazione dei file di account finti e timeout con figlio reale. Sono prove su profili isolati, non una certificazione dello stato dei plugin negli account accesi.

Comando eseguito per la qualifica dei frontend su Windows:

```powershell
python -B -X utf8 .claude/templates/agenti-terminale/tests/test_token_economy.py
```

Le evidenze e le baseline restano nel livello privato del progetto. Il catalogo è aggiornato sulla base della [documentazione ccusage](https://github.com/ccusage/ccusage), del [sorgente CLI Codex 0.172.0](https://github.com/openai/codex/blob/rust-v0.172.0/codex-rs/cli/src/plugin_cmd.rs) e della [tabella dei client RTK](https://github.com/rtk-ai/rtk). Il supporto dichiarato da RTK non viene trasformato in una prova eseguita qui.

## Sviluppo successivo indipendente dalla rete domestica

Il piano di backup della ricerca ha sei gruppi e lascia fuori configurazioni private, mappe di anonimizzazione e archivi delle sessioni. Il fronte consigliato è estendere la conservazione esistente e provare un recupero locale verificato. La scelta del deposito esterno resta distinta; non serve TrueNAS per sviluppare e collaudare quel flusso su dati di prova.

L’evoluzione di Agenda Studio verso un percorso guidato è una nuova funzione possibile, da scegliere come tale. La base software per il primo collegamento LAN resta consegnata; le nuove funzioni non sono prerequisiti retroattivi.
