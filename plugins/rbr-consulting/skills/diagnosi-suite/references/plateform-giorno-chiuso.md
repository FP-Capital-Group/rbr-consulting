# Plateform: giorno speciale chiuso nel widget anche se l'esperienza esiste

*(contributo di Nicola Marra, 2026-11-23)*

**Sintomo**: dal tasto Prenota del sito il 25/12 o il 31/12 è grigio, ma l'esperienza (menù di Natale o
Capodanno) esiste ed è attiva.

**Causa**: servono **due** cose insieme.

1. **Eccezione del giorno** (Impostazioni → Orari e turni → Eccezioni): prenotazioni «Aperto»,
   «Consenti prenotazione senza esperienza» **spento**, ma con almeno **un turno e i suoi orari**. Es.
   turno 12:30-12:44, orario prenotabile 12:30, coperti totali e massimo per slot pari alla capienza.
   Senza turni sparisce anche l'esperienza: deve stare dentro un orario aperto.
2. **Modulo prenotazione** (Impostazioni → Moduli prenotazioni → Modifica): «Esperienze attive»
   **acceso**. Se è spento il widget non mostra mai le esperienze.

⚠️ Modulo con le esperienze spente ed eccezione coi turni = si prenota un **tavolo normale senza menù**.
Accendi le esperienze su **tutti** i moduli (sito, header, campagne, social). Effetto collaterale: nei
giorni con un'esperienza attiva il cliente la vede proposta anche dai link delle campagne.

**Verifica**: apri `/r/<modulo>`, scegli persone e data. Devono comparire «In questa data sono
disponibili queste esperienze» e «In questa data non è disponibile la prenotazione senza esperienza».
Prova anche un giorno normale: deve mostrare gli orari standard.

**Note tecniche**: il pannello è su `admin.plateform.app`, non sul sottodominio del locale. I moduli si
leggono da pinia `reserveModulesStore.reserveModulesList` (campo `flagEsperienze` 0/1); l'editor è
`/vue/reservemodules/editor/<id>`.
