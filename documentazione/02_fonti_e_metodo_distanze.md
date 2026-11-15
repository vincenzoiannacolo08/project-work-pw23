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

## Come otteniamo le distanze effettive

1. Con Nominatim di OpenStreetMap convertiamo gli indirizzi in coordinate geografiche, memorizzando il risultato, la query e l'indicazione di precisione.
2. Con il servizio OSRM Table (profilo auto) chiediamo **in un'unica richiesta** distanze in metri e tempi in secondi di tutti i 30 tragitti direzionali tra punti distinti.
3. Salviamo le matrici in chilometri e minuti, con i metadati della richiesta, la data di calcolo e le coordinate che consentono di riprodurla.
4. Confrontiamo gli indirizzi e le localizzazioni via Google Maps o OpenStreetMap; finché non è completata la verifica, i numeri sono **provvisori**.

OSRM Table: https://project-osrm.org/docs/v26.5.0/http (cercare "Table service"). La documentazione precisa che le distanze sono quelle dei **percorsi più rapidi**, non quelle dei **percorsi più corti**.

Nominatim Search: https://nominatim.org/release-docs/latest/api/Search/

Policy Nominatim: https://operations.osmfoundation.org/policies/nominatim/ (uso limitato, massimo 1 richiesta/s, User-Agent personalizzato, attribuzione, cache).

Demo OSRM: https://github-wiki-see.page/m/Project-OSRM/osrm-backend/wiki/Demo-server (servizio non garantito, uso didattico limitato; non più di 1 richiesta/s).

Attribuzione obbligatoria: **© OpenStreetMap contributors, dati ODbL 1.0**. https://www.openstreetmap.org/copyright

## Stato del dato

- Indirizzi dei sei punti: **VERIFICATI nelle fonti elencate**.
- Coordinate esatte associate ai civici: **DA GEOCODIFICARE E VERIFICARE**.
- Distanze stradali tra tutti i sei punti: **DA CALCOLARE E VERIFICARE**.
- Tempi automobilistici: **DA CALCOLARE**, saranno stime senza traffico live.
- Quantità, prezzi, veicoli: **DA DEFINIRE COME IPOTESI ECONOMICHE DOCUMENTATE**.

Non inserire valori stimati o misure in linea d'aria nella matrice dei dati reali.
