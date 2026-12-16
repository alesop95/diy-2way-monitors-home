# Percorso di apprendimento: acustica e mixing

Stato dal 16 dicembre 2026: percorso sospeso per decisione esplicita del proprietario, ADR-070. Nessuna unità erogata o superata; lo sviluppo e la consegna operativa hanno la priorità.

Preferenze dichiarate dal proprietario il 14 dicembre 2026: partire dalle basi, dimostrare matematicamente i risultati senza saltare i prerequisiti e arrivare al livello avanzato. Usare spiegazioni, formalizzazione, schemi ed esercizi. Tempo per sessione e frequenza non sono noti: il percorso procede a richiesta, per unità logiche, senza calendario o durata inventati.

```yaml
topic: "Acustica dei monitor, segnali, registrazione e mixing"
category: conceptual
level: beginner
target_level: advanced
session_minutes: null
cadence: null
pacing_mode: on_demand_logical_units
profile_status: ready_for_on_demand_units
kb_mcp: none             # nome del server MCP di knowledge base connesso, o "none"
anki_mcp: none           # nome del server MCP Anki connesso, o "none"
cognitive_profile: {}
style: [textual, visual, hands_on]
special_interests: [monitor_A24, registrazione, mixing]
progress:
  roadmap_module: null
  next_unit: R00.1
  completed_units: []
  recall_errors: []
  anki_deck: null
```

I valori null sul tempo registrano la risposta «non lo so» e non una domanda dimenticata. Non riproporre la calibrazione del tempo a ogni unità. Ogni sessione affronta un concetto con un esito verificabile; il proprietario può interrompere o riprendere. I moduli sotto sono una mappa delle dipendenze, non un numero fissato di sessioni.

## Contratto di rigore

Prima di usare una nozione, dichiararne definizione e prerequisiti. Se un prerequisito non è stato verificato, aprire la relativa unità oppure svolgerlo esplicitamente nello stesso passaggio. Esplicitare gli assiomi e gli strumenti matematici adottati: anche una dimostrazione rigorosa parte da premesse dichiarate.

Per un risultato matematico scrivere enunciato, dominio di validità, ipotesi e passaggi della dimostrazione. Giustificare trasformazioni algebriche, segni, unità e condizioni dei casi limite. Un teorema richiamato senza dimostrazione resta un prerequisito aperto, non una conoscenza attribuita al learner.

Per un modello fisico distinguere le leggi o le relazioni assunte dalle conseguenze dedotte. Per un dato empirico indicare fonte, misura e incertezza disponibile. Per una scelta di mixing distinguere criterio operativo e risultato artistico dalle proprietà dimostrate del segnale. Non presentare una misura o una preferenza come teorema.

Ogni unità alterna intuizione, formalizzazione, schema o grafico pertinente, esempio svolto ed esercizio. La domanda di verifica richiede ricostruzione o applicazione; attendere la risposta prima di mostrare la soluzione. Registrare un'unità come completata soltanto dopo questa verifica. Nessun modulo è ancora stato erogato o superato.

## Roadmap progressiva

| ID | Obiettivo del modulo | Prerequisiti da verificare | Collegamento al progetto |
|---|---|---|---|
| R00 | Definizioni, ipotesi, dimostrazione, modello e misura; come leggere una formula | Nessuna padronanza presunta; le convenzioni introdotte vengono dichiarate | Separare calcolo, simulazione e prova fisica |
| R10 | Numeri, operazioni, proporzioni, unità, algebra, funzioni e grafici; trigonometria, vettori e numeri complessi quando necessari | R00; ogni strumento viene sviluppato prima dell'uso | Rapporti, livelli, fase e geometria |
| R20 | Limiti, derivate, integrali, equazioni differenziali e algebra lineare; probabilità e incertezza | Parti pertinenti di R10, verificate singolarmente | Modelli dinamici e lettura delle misure |
| R30 | Segnali nel tempo, sistemi lineari, risposta impulsiva, convoluzione e trasformate | Parti pertinenti di R10-R20 | Sinusoidi, spettri, RMS, risposta in frequenza e fase |
| R40 | Circuiti, trasduzione elettromeccanica e acustica lineare, con ipotesi fisiche esplicite | R20-R30 e grandezze introdotte prima dell'uso | Driver a bobina mobile e parametri del modello |
| R50 | Carichi acustici, cabinet, direttività, somma delle vie e ambiente | Parti pertinenti di R30-R40 | A24, varianti di carico, collocazione e bersagli |
| R60 | Campionamento, quantizzazione, filtri digitali, calibrazione, finestratura e confronto delle misure | R20-R30; parti di R40-R50 richieste dal caso | DSP, riferimenti comuni e limiti delle acquisizioni |
| R70 | Catena di registrazione, gain staging, EQ, dinamica, routing e confronto all'ascolto | Parti pertinenti di R30 e R60 | Banco di mixing e sessioni Ardour del progetto |
| R80 | Integrazione avanzata: dipendenze fra modello, implementazione, misure e decisioni | Unità effettivamente necessarie dei moduli precedenti | Verifica critica dell'intero sistema e dei suoi limiti |

La sequenza si dettaglia quando si apre un modulo. L'ordine delle sotto-unità segue le dipendenze del problema affrontato; gli esempi del progetto rendono visibile l'utilità delle basi. Non comprimere una dimostrazione per rispettare una durata che non è stata dichiarata.

## Fonti e perimetro

Punto d'ingresso delle fonti di registrazione e mixing: `docs/home-recording/README.md`, con copertura delle letture e lotto PA-033. Per i modelli dei diffusori usare le fonti già autorizzate e la disciplina della skill `libro-eease-modellazione-diffusori`. La mappa dei riferimenti è `docs/90-riferimenti/fonti-progetto.md`; gli usi sono in `research-vault/usi-fonti-progetto.json`.

Il retrieval legge ogni volta i passaggi pertinenti e conserva riferimento e copertura. Una voce bibliografica o un'edizione identificata non equivale al capitolo letto. Se le fonti autorizzate non coprono una domanda, dichiarare la lacuna prima di proporre altre letture. Non aprire documenti personali o nuovi lotti per deduzione dall'adozione del tutor.

Gli esercizi pratici possono usare calcoli, codice e segnali su file. Restano sospese le verifiche che richiedono hardware, ascolto o interventi fisici del proprietario. Knowledge MCP e Anki non sono connessi; il progresso e gli errori si registrano qui, senza dichiarare uno scheduling automatico dei ripassi.

La configurazione del tutor non avvia una lezione durante lo sviluppo del progetto. Le unità partono da una richiesta di apprendimento; una conferma di prosecuzione conserva l'attività in corso. Questo chiarimento non modifica livello, preferenze, cadenza non nota o progresso.
