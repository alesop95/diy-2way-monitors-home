# Rapporto degli interventi su Ubuntu Studio

Il comando `tools/interventi_studio.py` genera il rapporto dalle prove concluse.

| Data | Intervento | Riscontro |
|---|---|---|
| 2026-12-09 | Rivedere aggiornamenti e compatibilità | Simulazione APT su cache locale, 191 aggiornabili, 0 nuovi, 0 rimozioni, 15 trattenuti. Nessun aggiornamento applicato. |
| 2026-12-07 | Provare il recupero su un sistema separato | Secondo avvio QEMU senza sorgente e rete, 35 file e 8556721 byte riletti, servizi attivi e pannello silenziato a -60 dB. |
| 2026-12-07 | Ripetere il banco audio su file | CamillaDSP su file a 44,1 e 48 kHz, test automatici PCM e routing DAW riusciti. |

<!-- diy-studio-interventi-1
{
  "banco_audio:acaa57b198a62d5acd8d3028ce7f9afe5548dfda1efcaa44bb109a3c6851769e": {
    "data": "2026-12-07",
    "prova": "CamillaDSP su file a 44,1 e 48 kHz, test automatici PCM e routing DAW riusciti."
  },
  "prova_recupero:54a5fbc33bf22995d05139ff167df2034350f356c5c4237d5826f831e65fac1e": {
    "data": "2026-12-07",
    "prova": "Secondo avvio QEMU senza sorgente e rete, 35 file e 8556721 byte riletti, servizi attivi e pannello silenziato a -60 dB."
  },
  "revisione_software:2026-12-09": {
    "data": "2026-12-09",
    "prova": "Simulazione APT su cache locale, 191 aggiornabili, 0 nuovi, 0 rimozioni, 15 trattenuti. Nessun aggiornamento applicato."
  }
}
-->
