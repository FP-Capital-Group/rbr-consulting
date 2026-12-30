# Catenarie su Plateform: foto nelle mail e reinvio a chi l'ha persa

*(contributi di Nicola Marra, 2026-11-07 e 2026-11-14, da un caso reale)*

⚠️ Tutte e due le procedure fanno partire **mail vere a clienti veri**: prima l'ok del consulente su
testo, foto e numero di destinatari.

## Mettere la foto (il nodo «Invia email» non ha il pulsante immagine)

1. **Ospita le foto**: Marketing → Campagne → Email → Elenco template → Crea nuovo template, trascina
   il blocco Immagine e carica le foto, anche più insieme. Finiscono sul CDN della struttura: copia gli
   indirizzi ed esci **senza salvare** il template. In alternativa usa foto già sul sito WordPress del
   cliente.
2. **Apri il nodo** in Automazioni v2 con un doppio clic **reale**: gli eventi sintetici non lo aprono.
   L'editor del testo è Froala e accetta `<img>` in HTML. Dalla console:
   ```js
   const ed = document.querySelector('textarea')['data-froala.editor'];   // la textarea del nodo aperto
   ed.html.set('<p><img src="URL" width="560" style="width:100%;max-width:560px;height:auto"></p>' + ed.html.get());
   ```
   Poi **Salva** del modale e **Salva** dell'automazione. Funziona anche ad automazione attiva, che
   resta accesa: la modifica è subito in onda.
3. **Verifica**: la risposta di `backend/api/vue2/engagements/getengagement` contiene l'`<img>` in
   `engagementFlow[...].options.emailTexts.it`.

⚠️ Il pulsante «Preview» del nodo **invia una mail vera**.

## Reinviare una catena «Applicazione tag» a chi l'ha persa

L'automazione parte solo **nel momento** in cui il tag viene applicato: se era spenta, accenderla dopo
non recupera nessuno. Prima controlla che promozioni e catene siano **attive** (nel caso reale 2 su 3
erano spente da giorni). Poi:

1. Impostazioni → Tag → crea un tag temporaneo (es. `tmp-reinvio-coupon`): in blocco si scelgono solo
   tag esistenti.
2. Clienti → Ricerca avanzata: ha il tag della catena, nuovo gruppo (E) **non** ha il tag di chi ha già
   prenotato. Salva come segmento e conta i clienti.
3. Seleziona tutti → aggiungi il tag temporaneo.
4. Rimuovi il tag della catena.
5. Cerca per tag temporaneo → seleziona tutti → aggiungi il tag della catena. **Qui parte.**
6. Automazioni → Logs: ci sono tutti? I log compaiono dopo 10-20 secondi.
7. Elimina il tag temporaneo da Impostazioni → Tag (lo toglie a tutti).
