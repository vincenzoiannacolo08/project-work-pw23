# PW 23 — Fase 1: selezione dell'impresa e contesto logistico

**Data della ricerca:** 13 novembre 2026  
**Corso di studio:** Informatica per le Aziende Digitali (L-31), Università Pegaso  
**Traccia:** PW 23, «Sviluppo di un codice Python per la pianificazione e il confronto economico dei percorsi di consegna di un'impresa agroalimentare».

## 1. Impresa selezionata

**Aziende Agricole De Divitiis** è un'attività agricola con sede dichiarata in **Via Lago Caldonazzo 13, 84098 Pontecagnano Faiano (SA)**. Sul sito ufficiale descrive la propria attività come produzione e vendita di ortaggi freschi per la grande distribuzione e forniture a operatori professionali, compresi ristoranti, supermercati e distributori.

**Prodotti documentati sul sito aziendale:** rucola, spinacino, lattughino romano e verde, lattughino rosso, red chard, tatsoi, mizuna verde e rossa e varietà di foglia di quercia. Per il caso didattico sono stati selezionati rucola, spinacino e lattughino, per mantenere leggibile la simulazione delle consegne.

L'indirizzo sopra indicato è **una sede pubblicamente dichiarata**, non la prova che costituisca il deposito reale delle consegne simulate.

## 2. Caso di studio proposto (simulazione didattica)

Si ipotizza che un deposito situato presso l'indirizzo aziendale sia il punto di partenza di una giornata di consegna di ortaggi freschi verso cinque clienti ipotetici, ciascuno in uno dei cinque comuni confinanti con Pontecagnano Faiano:

1. Bellizzi (C1)
2. Montecorvino Pugliano (C2)
3. Giffoni Valle Piana (C3)
4. Battipaglia (C4)
5. Salerno (C5)

L'applicazione confronta due configurazioni: un solo veicolo capace di soddisfare tutta la domanda e due veicoli identici, di capacità inferiore, il cui impiego congiunto è necessario. I percorsi ammissibili sono stati confrontati tramite **enumerazione completa**, come richiesto dalla traccia. Il confronto include costi e analisi di sensibilità al variare del prezzo giornaliero di noleggio del veicolo grande.

**Attenzione:** clienti, quantitativi, veicoli, contratti di consegna, prezzi e percorsi rappresentano **ipotesi di esercizio**. Non si sostiene che esistano relazioni commerciali tra l'impresa e i clienti simulati. Gli indirizzi di riferimento sono documentati e le distanze stradali sono state calcolate con OSRM fra i punti geocodificati; per quattro punti la precisione è a livello di via o piazza, non di accesso civico.

## 3. Perché questa scelta è pertinente

- **Collocazione territoriale:** il deposito di studio si trova nel comune di residenza richiesto dalla traccia.
- **Settore merceologico:** ortaggi freschi, per cui tempi di consegna e organizzazione logistica sono questioni realistiche.
- **Fonti consultabili:** sito ufficiale con sede, prodotti e segmenti di clientela dichiarati.
- **Comuni confinanti:** cinque località reali associate a punti di riferimento documentati e a una matrice di percorsi stradali. Per D, C2, C3 e C4 la geocodifica identifica la via o la piazza, non il civico esatto.

## 4. Dati e risultati prodotti

- I sei punti geografici e la precisione di geocodifica sono archiviati in `dati/coordinate_geocodificate.csv`.
- Le matrici direzionali delle distanze e dei tempi automobilistici sono disponibili nella cartella `risultati/`.
- Le quantità ipotetiche (530 kg complessivi), le capacità e i costi unitari sono documentati in `dati/ipotesi_operativi.json`.
- L'enumerazione completa individua 77,742 km e 163,58 € con un veicolo, contro 102,214 km e 173,18 € con due veicoli.
- Il codice Python, i dati, la pagina HTML interattiva e i file per riprodurre le elaborazioni sono inclusi nel repository.

I risultati sono quelli della simulazione definita e non equivalgono a dati logistici o commerciali effettivi dell'impresa.

## 5. Fonti consultate

1. Aziende Agricole De Divitiis — sito istituzionale, attività, prodotti, clientela: https://www.aziendeagricolededivitiis.com/
2. Aziende Agricole De Divitiis — contatti e sede: https://www.aziendeagricolededivitiis.com/contacts
3. Aziende Agricole De Divitiis — coltivazioni: https://www.aziendeagricolededivitiis.com/our-crops
4. Comune di Pontecagnano Faiano — Piano di emergenza comunale, relazioni e comuni confinanti: https://pontecagnanofaiano.servizigis.it/Resources/Documenti/PIANO%20PEMERGENZA%20COMUNALE%20-%20PEC/Relazioni.pdf
5. Traccia ufficiale PW 23 e modello Project Work Pegaso, consultati per definire il caso e redigere la relazione; i documenti universitari originali sono conservati separatamente dal repository pubblico.

## Nota metodologica

Questa scheda documenta la fase iniziale della ricerca, completata dai dati, dagli script e dalla relazione finale. I riferimenti pubblici e i dati simulati sono distinti anche nel codice e nella pagina HTML. Le distanze utilizzate sono lunghezze di itinerari stradali restituiti da OSRM, **non distanze in linea d'aria** tra centri urbani.
