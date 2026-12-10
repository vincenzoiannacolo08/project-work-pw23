# PW 23 — Enumerazione completa e confronto economico

## Dati di ingresso
Il programma `codice/ottimizza_consegne.py` legge le matrici stradali **direzionali** della Fase 2 (`risultati/matrice_distanze_km.csv` e `risultati/matrice_tempi_min.csv`) e le **ipotesi dichiarate** nel file `dati/ipotesi_operativi.json`.

Le distanze e i tempi provengono da itinerari automobilistici del servizio OSRM: rappresentano rispettivamente la lunghezza e il tempo stimati del tragitto scelto dal router, e **non garantiscono** che ogni itinerario sia il più breve in chilometri. I punti D, C2, C3 e C4 sono stati geocodificati a livello di via/piazza e **non rappresentano una verifica dell’accesso civico**. Il limite è stato documentato e conservato nel caso di studio completato.

## Metodo esatto
- Un veicolo: tutte le 5! = 120 permutazioni dei cinque clienti, con partenza e ritorno al deposito D.
- Due veicoli identici: tutti i possibili raggruppamenti non vuoti in due insiemi, evitando il doppio conteggio delle etichette dei due veicoli. Ogni carico deve rispettare la capacità e per ogni gruppo si enumerano tutti gli ordini di visita.
- Obiettivo principale: minimizzare i chilometri cumulati. Si calcola anche la soluzione che minimizza il **tempo di guida complessivo**. Non si usano euristiche né solutori esterni.

## Ipotesi didattiche, non dati aziendali
- C1=80 kg, C2=120 kg, C3=100 kg, C4=140 kg, C5=90 kg; totale **530 kg**.
- Veicolo grande: capacità **600 kg**; un veicolo sufficiente.
- Veicoli piccoli: due capacità **300 kg** ciascuno; entrambi indispensabili.
- Noleggio per giornata: **85 €** per il grande; **45 € ciascuno** per i piccoli.
- Costo chilometrico: **0,45 €/km** per il grande; **0,28 €/km** per ciascun piccolo.
- Autista: **15 €/ora** per le ore di lavoro, stimate come tempo di guida + **15 minuti di carico per veicolo** + **10 minuti di scarico per cliente**.
- Sono assunti, a fini didattici, veicoli e condizioni idonee ai prodotti freschi; non si tratta di offerte di noleggio né di dati reali del personale o dei veicoli dell'impresa citata.
- I costi non includono tutte le possibili voci (per esempio pedaggi, oneri assicurativi specifici o fasce di traffico); queste sono semplificazioni da esplicitare in relazione.

## Analisi di sensitività
Si modifica il prezzo unitario del **noleggio giornaliero del grande** fra 50 e 130 euro a passi di 5 euro. Per ciascun valore si ricomputano i costi dei due scenari, senza cambiare i percorsi, che sono ottimizzati sui chilometri. Viene inoltre calcolato il prezzo di pareggio analitico.

## Controllo qualità
Il file `risultati/ottimizzazione_e_confronto.json` presenta percorsi, tempi, distanza, carichi, costi e punto di pareggio; `risultati/sensibilita_noleggio_grande.csv` contiene la tabella utilizzata nel grafico HTML, già generato e disponibile in `sito/index.html`.

*Stato: progetto didattico completato, con dati stradali e parametri economici espliciti. La geocodifica a livello strada/piazza per quattro nodi è una limitazione dichiarata, non una conferma dell’accesso al numero civico.*
