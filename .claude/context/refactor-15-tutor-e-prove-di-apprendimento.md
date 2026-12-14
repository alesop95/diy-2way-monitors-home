# Un percorso di studio con prerequisiti e progresso osservato

Il proprietario chiede di partire dalle basi, dimostrare matematicamente i risultati e arrivare al livello avanzato. Non conosce un tempo disponibile fisso e desidera spiegazioni, schemi ed esercizi. L'adozione del tutor deve trasformare queste risposte in uno stato leggibile alla ripresa, senza convertirle in un calendario inventato.

## Il rischio di un profilo compilato per sembrare pronto

Il modello iniziale contiene campi null per topic, livello e tempo. Sostituirli con un blocco convenzionale di minuti e una frequenza settimanale avrebbe reso il file formalmente pieno attribuendo al proprietario una risposta mai data. Anche il campo di progresso richiede attenzione: aver costruito una roadmap o identificato un libro non dimostra che una nozione sia stata appresa.

Il modello separa già tutor, recupero degli estratti e verifica. Nel progetto questa separazione si lega a due vincoli esistenti: una fonte elencata resta distinta da una fonte letta, e una verifica fisica sospesa non può essere introdotta come esercizio soltanto perché si attiva un tutor.

## Uno stato pronto senza una durata inventata

Il profilo dichiara insieme la risposta sul tempo e il modo di procedere:

```yaml
session_minutes: null
cadence: null
pacing_mode: on_demand_logical_units
profile_status: ready_for_on_demand_units
```

Qui null conserva un'informazione: il tempo non è noto. La prontezza riguarda la possibilità di affrontare a richiesta un concetto con un esito verificabile. Il numero di sessioni e la loro durata restano indeterminati. La roadmap descrive dipendenze fra argomenti e si dettaglia quando si apre un modulo.

Il progresso iniziale resta distinto dal prossimo passo:

```yaml
progress:
  roadmap_module: null
  next_unit: R00.1
  completed_units: []
  recall_errors: []
```

R00.1 è la prossima unità proposta. Nessuna unità è già superata. Il tutor presenta la domanda di richiamo o applicazione, attende la risposta e registra l'esito prima di avanzare. Il registro vuoto degli errori significa che non sono ancora stati osservati errori; non attribuisce padronanza.

## Che cosa vuol dire rigore nel progetto audio

Una dimostrazione matematica deve rendere visibili enunciato, dominio, ipotesi e passaggi. Se usa un teorema non ancora affrontato, quel teorema diventa un prerequisito da sviluppare. In un modello fisico si distinguono invece le relazioni assunte dalle loro conseguenze dedotte. Un parametro misurato porta fonte e incertezza disponibile. Le scelte di mixing mantengono esplicito il criterio operativo o artistico che le governa.

Questo contratto evita che una simulazione venga presentata come qualifica del prototipo o che una convenzione di lavoro diventi una legge matematica. Non elimina le ipotesi: le rende leggibili prima della conclusione. La prima unità riguarda proprio il significato di definizione, ipotesi, dimostrazione, modello e misura.

La procedura è disponibile in `LEARNER_PROFILE.md`. In Codex l'ingresso è `$learn-topic`; in Claude Code anche `/learn`. Knowledge MCP e Anki restano fuori dall'adozione corrente. Installazione, parità dei file e qualità del percorso di apprendimento hanno prove diverse: la prima lezione e la risposta del proprietario restano ancora da osservare.
