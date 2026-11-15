# PW 23 — Fase 1: selezione dell'impresa e contesto logistico

**Data della ricerca:** 13 novembre 2026  
**Corso di studio:** Informatica per le Aziende Digitali (L-31), Università Pegaso  
**Traccia:** PW 23, «Sviluppo di un codice Python per la pianificazione e il confronto economico dei percorsi di consegna di un'impresa agroalimentare».

## 1. Impresa selezionata

**Aziende Agricole De Divitiis** è un'attività agricola con sede dichiarata in **Via Lago Caldonazzo 13, 84098 Pontecagnano Faiano (SA)**. Sul sito ufficiale descrive la propria attività come produzione e vendita di ortaggi freschi per la grande distribuzione e forniture a operatori professionali, compresi ristoranti, supermercati e distributori.

**Prodotti documentati sul sito aziendale:** rucola, spinacino, lattughino romano e verde, lattughino rosso, red chard, tatsoi, mizuna verde e rossa e varietà di foglia di quercia. Per il caso didattico ci concentreremo su rucola, spinacino e lattughino, per mantenere leggibile la simulazione delle consegne.

L'indirizzo sopra indicato è **una sede pubblicamente dichiarata**, non la prova che costituisca il deposito reale delle consegne simulate.

## 2. Caso di studio proposto (simulazione didattica)

Si ipotizza che un deposito situato presso l'indirizzo aziendale sia il punto di partenza di una giornata di consegna di ortaggi freschi verso cinque clienti ipotetici, ciascuno in uno dei cinque comuni confinanti con Pontecagnano Faiano:

1. Bellizzi (C1)
2. Montecorvino Pugliano (C2)
3. Giffoni Valle Piana (C3)
4. Battipaglia (C4)
5. Salerno (C5)

L'applicazione dovrà confrontare due configurazioni: un solo veicolo capace di soddisfare tutta la domanda e due veicoli identici, di capacità inferiore, la cui utilizzazione sia effettivamente necessaria. I percorsi ammissibili saranno confrontati tramite **enumerazione completa**, come richiesto dalla traccia. Seguono confronto dei costi e analisi di sensibilità al variare di almeno un prezzo unitario.

**Attenzione:** clienti, quantitativi, veicoli, contratti di consegna, prezzi e percorsi rappresentano **ipotesi di esercizio**. Non si sostiene che esistano relazioni commerciali tra l'impresa e i clienti simulati. La ricerca delle distanze chilometriche effettive e degli indirizzi di consegna è ancora da completare.

## 3. Perché questa scelta è pertinente

- **Collocazione territoriale:** il deposito di studio si trova nel comune di residenza richiesto dalla traccia.
- **Settore merceologico:** ortaggi freschi, per cui tempi di consegna e organizzazione logistica sono questioni realistiche.
- **Fonti consultabili:** sito ufficiale con sede, prodotti e segmenti di clientela dichiarati.
- **Comuni confinanti:** cinque località reali già individuate, da associare ad indirizzi esatti e a distanze stradali verificabili.

## 4. Dati ancora da raccogliere

- Un punto stradale esatto e verificabile per ciascuno dei cinque clienti simulati.
- Matrice delle distanze stradali tra tutti e sei i nodi (e, se i sensi di marcia lo richiedono, anche nella direzione opposta).
- Quantità da distribuire, capacità effettive ipotizzate per i veicoli e verifica della fattibilità.
- Costi unitari dei due scenari e rispettive fonti/assunzioni.
- Programma Python, output, grafi, pagina HTML, repository e relazione nel template ufficiale.

## 5. Fonti consultate

1. Aziende Agricole De Divitiis — sito istituzionale, attività, prodotti, clientela: https://www.aziendeagricolededivitiis.com/
2. Aziende Agricole De Divitiis — contatti e sede: https://www.aziendeagricolededivitiis.com/contacts
3. Aziende Agricole De Divitiis — coltivazioni: https://www.aziendeagricolededivitiis.com/our-crops
4. Comune di Pontecagnano Faiano — Piano di emergenza comunale, relazioni e comuni confinanti: https://pontecagnanofaiano.servizigis.it/Resources/Documenti/PIANO%20PEMERGENZA%20COMUNALE%20-%20PEC/Relazioni.pdf
5. Traccia ufficiale PW 23 e template Project Work Pegaso, documenti consegnati dallo studente (da mantenere nella cartella `documentazione`).

## Nota metodologica

Questa scheda è un documento preparatorio, non la relazione finale. I riferimenti pubblici e i dati simulati vanno mantenuti distinti anche nel codice e nella pagina HTML. La scelta delle distanze deve basarsi su percorsi stradali, **non sulle distanze in linea d'aria** tra centri urbani.
