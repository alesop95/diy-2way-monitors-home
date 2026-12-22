---
generated-from-branch: main
generated-date: 2026-12-22
last-verified-commit: 484dd2eff8bcbb55e2359a708c712ddbed1b9898
covers-paths:
  - tools/osserva_lan_studio.py
  - tools/test_osserva_lan_studio.py
  - docs/10-ambiente/arrivo-sulla-rete-di-casa.md
---

# Collegare il gateway all'interfaccia osservata

La procedura per la prima LAN raccoglieva indirizzo, route e MAC in comandi separati. Alla console si poteva vedere un indirizzo sulla scheda Ethernet e un gateway del Wi-Fi, per poi annotarli insieme. MS-425 aggiunge un riscontro automatico sui dati che devono appartenere alla stessa interfaccia.

## Dichiarare l'interfaccia e leggere il suo stato

`osserva_lan_studio.py` riceve il nome dell'interfaccia collegata al router. I due comandi `ip` hanno argomenti fissi e un limite di tempo. Il lettore cerca il nome dichiarato, verifica i flag di collegamento e controlla che il MAC e l'indirizzo siano utilizzabili. Un indirizzo rimasto configurato dopo aver scollegato il cavo non basta. Un indirizzo di autoconfigurazione locale lascia incompleto il riscontro.

La funzione del gateway usa la stessa interfaccia:

```python
for row in routes:
    if row.get("dst") != "default" or row.get("dev") != name or "linkdown" in row.get("flags", []):
        continue
```

La sottorete si ricava dal prefisso letto. Se due gateway distinti sono dichiarati sulla stessa interfaccia, il controllo lascia la scelta all'operatore. Lo stesso vale per più indirizzi IPv4 utilizzabili. Un errore del comando produce un esito distinto dalla configurazione incompleta, così un errore di lettura non viene scambiato per un guasto del cavo o per l'assenza del lease.

## Che cosa misura la prova

Le sette prove usano risposte strutturate fittizie. La route del Wi-Fi ha una priorità più alta nella fixture e appartiene a un'altra interfaccia. Rimuovere il filtro sul nome fa fallire due prove. Ignorare la mancanza di collegamento attivo ne fa fallire una. Un container Linux con rete disabilitata ha verificato la CLI con risposte sintetiche per gli esiti 0 e 1, e con un comando `ip` incompatibile per l'esito 2. Il banco e le ricevute sono in _notes/lan-studio-20261222.

Il comando restituisce informazioni per preparare la prenotazione sul router. La sua osservazione locale lascia distinti rinnovo del lease, controllo dell'identità SSH e accesso dal client di casa. La [procedura della prima LAN](../../docs/10-ambiente/arrivo-sulla-rete-di-casa.md#riscontro-di-indirizzo-mac-e-gateway) conserva i comandi manuali per l'installazione precedente.

## MS-426: verificare gli argomenti sul produttore reale

Il banco di MS-425 sostituiva ip con una fixture che riportava sempre il MAC. Su iproute2 6.1.0 il filtro IPv4 nella lettura degli indirizzi omette address e link_type. Sulla stessa interfaccia del container il modulo precedente restituisce 1 per MAC non utilizzabile.

La lista indirizzi ora conserva il livello di collegamento. Il parser seleziona IPv4 dopo aver trovato la scheda, così un'interfaccia con solo IPv6 resta visibile e restituisce «IPv4 assente». La lettura delle route mantiene il filtro per IPv4. Nel banco reale il modulo nuovo restituisce 0, con indirizzo, MAC e gateway riferiti alla stessa interfaccia. Ottava prova aggiunta per distinguere una scheda con solo IPv6 da una scheda assente. Ricevute private in _notes/revisione-lan-20261222.
