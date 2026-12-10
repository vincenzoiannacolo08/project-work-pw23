# PW 23 - Pianificazione delle consegne agroalimentari

Project Work L-31 - Informatica per le Aziende Digitali, Universita Telematica Pegaso. **Caso di studio didattico**, non ricostruzione dei clienti o dei costi reali di Aziende Agricole De Divitiis.

## Finalita

Confrontare un percorso ottimo di consegna con un veicolo capiente e due percorsi con due veicoli identici di capacita inferiore. Il calcolo usa **enumerazione completa**, senza solver o euristiche. Si confrontano distanze, tempi stimati, costi e sensibilita al noleggio.

## Avvio (Python 3, libreria standard)

Aprire un terminale nella radice di questa cartella e lanciare in ordine:

```bash
python3 codice/ottimizza_consegne.py
python3 codice/genera_pagina_html.py
```

Su Windows con Python disponibile il comando puo essere `python` o `py -3` anziche `python3`.

Aprire quindi `sito/index.html` in Chrome o Edge. Funziona anche senza connessione Internet. I file `sito/style.css` e `sito/app.js` devono restare accanto a `sito/index.html`.

Per **ricalcolare da zero** le matrici stradali (richiede accesso Internet a Nominatim/OSRM e accettazione delle rispettive condizioni di uso), eseguire `python3 codice/calcola_matrice_stradale.py`. Non e necessario farlo per riprodurre i risultati gia allegati.

## Dati in ingresso

- `dati/punti_consegna.csv`: sede ipotizzata come deposito e cinque punti geografici in comuni limitrofi.
- `dati/coordinate_geocodificate.csv`: coordinate ottenute durante l'esecuzione dell'istanza.
- `dati/ipotesi_operativi.json`: quantita, capacita, tariffe e tempi operativi **ipotizzati**.
- `risultati/matrice_distanze_km.csv`, `risultati/matrice_tempi_min.csv`: matrici direzionali OSRM riportate dall'esecuzione del 13 novembre 2026.

## Dati in uscita

- `risultati/ottimizzazione_e_confronto.json`: rotte, costi, capacita e punto di pareggio.
- `risultati/sensibilita_noleggio_grande.csv`: variazione del canone di noleggio del veicolo grande.
- `sito/index.html`: pagina interattiva con tabelle, grafi schematici e grafico dei costi.

## Verifiche di riproducibilità

Il codice usa soltanto la libreria standard di Python. Il ricalcolo con i dati archiviati produce gli stessi itinerari, i vincoli di carico ammissibili e gli importi riportati qui. La pagina HTML è generata da `sito/template.html` insieme ai risultati JSON e alle matrici: modifiche ai dati richiedono la rigenerazione dei file di output. La precisione geografica dei nodi è dichiarata e non equivale a verifica sul campo.

## Risultati di riferimento

| Scenario | Km totali | Min guida cumulati | Costo didattico |
|---|---:|---:|---:|
| Un veicolo | 77,742 | 109,38 | 163,58 EUR |
| Due veicoli | 102,214 | 138,24 | 173,18 EUR |

Risparmio nell'ipotesi di base: 9,60 EUR a favore di un veicolo. Soglia del noleggio del veicolo grande: 94,60 EUR/giorno.

## Limiti da dichiarare

1. D, C2, C3 e C4 sono geocodificati a livello di strada o piazza, non di accesso esatto; percio le distanze non vanno descritte come misure al metro dell'accesso fisico.
2. OSRM Table restituisce le distanze dei percorsi automobilistici piu rapidi stimati, non necessariamente dei percorsi minimi in chilometri sull'intera rete stradale.
3. Il modello non considera traffico live, finestre temporali, temperatura registrata, pedaggi non modellati, emissioni ne tutti i costi reali.
4. Clienti, quantita, tariffe e attivita di consegna sono ipotesi di esercizio, non dati dell'impresa reale.
5. Le due rotte hanno guida in parallelo; la somma 138,24 minuti non e il tempo di completamento simultaneo.

## Fonti

- Traccia ufficiale PW 23 e modello Project Work Pegaso consegnati dallo studente; non inclusi nel repository per evitare la pubblicazione di documenti personali.
- Aziende Agricole De Divitiis: https://www.aziendeagricolededivitiis.com/
- OSRM API: https://project-osrm.org/docs/v26.5.0/http
- Nominatim Search API: https://nominatim.org/release-docs/latest/api/Search/
- Nominatim Usage Policy: https://operations.osmfoundation.org/policies/nominatim/
- OpenStreetMap: https://www.openstreetmap.org/copyright

Attribuzione dati cartografici: **© OpenStreetMap contributors, ODbL 1.0**.
