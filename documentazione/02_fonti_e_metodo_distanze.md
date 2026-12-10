# PW23 — Fase 2: fonti geografiche e metodo di misurazione

Data della ricognizione: **13 novembre 2026**.

## Requisito Pegaso

La traccia PW 23 richiede un deposito nel **comune di residenza** dello studente, cinque clienti in **località limitrofe reali** e **distanze chilometriche effettive**. Per la pianificazione con un deposito e 5 clienti occorre rilevare anche tutte le tratte tra coppie di clienti: 6 × 6 = 36 caselle, 30 con origine e destinazione differenti.

## Scelte geografiche (indirizzi documentati)

| Codice | Comune | Punto usato | Fonte |
| --- | --- | --- | --- |
| D | Pontecagnano Faiano | Via Lago Caldonazzo 13, sede dichiarata Aziende Agricole De Divitiis | https://www.aziendeagricolededivitiis.com/ |
| C1 | Bellizzi | Via Daniele Manin 23, municipio | https://comune.bellizzi.sa.it/unita-organizzativa/ufficio-urp-e-protocollo |
| C2 | Montecorvino Pugliano | Via Roma 1, Santa Tecla, municipio | https://www.comune.montecorvinopugliano.sa.it/it/vivere/754343 |
| C3 | Giffoni Valle Piana | Via Vignadonica 19, municipio | https://www.comune.giffonivallepiana.sa.it/index.php/it/vivere/municipio |
| C4 | Battipaglia | Piazza Aldo Moro, sede Comune | https://piao.dfp.gov.it/data/documents/164921/PIAO_2025_2027.pdf |
| C5 | Salerno | Via Roma 1, Palazzo di Città | https://comune.salerno.it/amministrazione/ufficio/nucleo-palazzo-di-citta |

Riscontro dei comuni confinanti: https://www.tuttitalia.it/campania/25-pontecagnano-faiano/27-comuni-limitrofi/

**Chiarimento sull'interpretazione:** le cinque sedi municipali rappresentano soltanto punti stradali reali per una simulazione, **non** clienti commerciali reali dell'azienda. L'indirizzo D è la sede aziendale dichiarata; il suo uso come deposito di partenza è un'**ipotesi**.

## Procedura utilizzata per le distanze stradali

1. Gli indirizzi sono stati convertiti in coordinate con Nominatim di OpenStreetMap, memorizzando risultato, query e precisione della geocodifica.
2. Il servizio OSRM Table (profilo auto) ha fornito distanze e tempi dei 30 tragitti direzionali tra punti distinti, utilizzando le coordinate disponibili.
3. Le matrici sono state salvate in chilometri e minuti, con coordinate, data di rilevazione e file di provenienza utili a ricostruire il metodo.
4. Sono stati registrati i livelli di precisione: per D, C2, C3 e C4 la localizzazione è a livello di strada o piazza; non si assume di aver identificato l’accesso esatto al civico.

OSRM Table: https://project-osrm.org/docs/v26.5.0/http (cercare "Table service"). La documentazione precisa che le distanze sono quelle dei **percorsi più rapidi**, non quelle dei **percorsi più corti**.

Nominatim Search: https://nominatim.org/release-docs/latest/api/Search/

Policy Nominatim: https://operations.osmfoundation.org/policies/nominatim/ (uso limitato, massimo 1 richiesta/s, User-Agent personalizzato, attribuzione, cache).

Demo OSRM: https://github-wiki-see.page/m/Project-OSRM/osrm-backend/wiki/Demo-server (servizio non garantito, uso didattico limitato; non più di 1 richiesta/s).

Attribuzione obbligatoria: **© OpenStreetMap contributors, dati ODbL 1.0**. https://www.openstreetmap.org/copyright

## Stato del dato

- Indirizzi dei sei punti: **riferimenti pubblici documentati nelle fonti elencate**.
- Coordinate: **geocodificate e archiviate**; C1 e C5 risultano a livello di civico, D, C2, C3 e C4 a livello di via/piazza.
- Distanze tra le sei posizioni: **matrice OSRM completa**; valori riferiti ai punti geocodificati, non ad accessi certificati.
- Tempi automobilistici: **matrice OSRM completa**, con stime senza traffico in tempo reale.
- Quantità, prezzi e capacità: **definiti come ipotesi didattiche** in `dati/ipotesi_operativi.json`.

La matrice utilizza lunghezze di itinerari automobilistici restituite da OSRM, non distanze in linea d’aria. OSRM restituisce le distanze delle rotte più rapide secondo il suo modello, non necessariamente i percorsi chilometricamente più brevi.
