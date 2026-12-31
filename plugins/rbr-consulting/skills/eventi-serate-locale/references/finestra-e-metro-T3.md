# Finestra di prenotazione e metro T−3

(contributo di Andrea Chirivì, 2026-10-12)

## Il metro T−3
Per giudicare se una serata futura va bene o male, non si guarda il numero assoluto di coperti
prenotati: si guarda quanti erano prenotati **tre giorni prima** (T−3) nelle serate passate dello stesso
format, e si confronta con quanti sono prenotati oggi a T−3 per la serata che arriva. È un confronto
relativo, serata-tipo contro serata-tipo, non una soglia fissa valida per tutti i locali.

## Come si costruisce
Dal campo `created` delle prenotazioni (data e ora di creazione, non la data della serata) si conta
quante erano già arrivate a 0, 1, 2, 3 giorni di anticipo rispetto alla serata. Si ripete per ogni serata
passata dello stesso format e si fa la media, per avere il confronto a T−3 di oggi.

## ⚠️ Il dato sulla finestra di prenotazione NON è ancora verificato
Una prima lettura su un locale cliente RBR aveva indicato che circa l'86% delle prenotazioni arriva nella
finestra martedì–venerdì prima della serata; un ricalcolo parziale sulla finestra più stretta
mercoledì–venerdì (182 prenotazioni su 5 venerdì) dà invece il 73%. I due numeri misurano finestre diverse
e non sono stati ricalcolati insieme sullo stesso mese: **non citare nessuno dei due a un cliente finché
non viene ricalcolato con dati di un mese intero e la finestra chiaramente definita** (quali giorni,
quante serate, quale format). Nel frattempo si può usare l'indicazione qualitativa: la maggior parte delle
prenotazioni per una serata a tema arriva nei giorni immediatamente precedenti, non con settimane di
anticipo — utile per decidere quando spingere la comunicazione (Passo 6 di `../SKILL.md`), non per
promettere percentuali precise.
