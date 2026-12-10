#!/usr/bin/env python3
"""PW23 Pegaso — genera la pagina HTML dai risultati reali delle fasi 2 e 3.

Nessuna libreria esterna e nessuna richiesta di rete.
Dalla cartella PW23_Fase2: python3 codice/genera_pagina_html.py
"""
from __future__ import annotations
import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
RISULTATI = BASE / 'risultati'
DATI = BASE / 'dati'
SITO = BASE / 'sito'
NODI = {'D':'Deposito', 'C1':'Bellizzi', 'C2':'Montecorvino Pugliano',
        'C3':'Giffoni Valle Piana', 'C4':'Battipaglia', 'C5':'Salerno'}


def carica_csv(percorso):
    with percorso.open('r', encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file, delimiter=';'))


def main():
    risultato = RISULTATI / 'ottimizzazione_e_confronto.json'
    if not risultato.is_file():
        raise SystemExit('ERRORE: manca risultati/ottimizzazione_e_confronto.json. Esegui prima ottimizza_consegne.py')
    with risultato.open(encoding='utf-8') as f:
        ott = json.load(f)
    coord = DATI / 'coordinate_geocodificate.csv'
    dist = RISULTATI / 'matrice_distanze_km.csv'
    tempi = RISULTATI / 'matrice_tempi_min.csv'
    for p in [coord, dist, tempi]:
        if not p.is_file():
            raise SystemExit('ERRORE: manca '+str(p))
    punti = carica_csv(coord)
    distanze = carica_csv(dist)
    durate = carica_csv(tempi)
    if set(row['id'] for row in punti) != set(NODI):
        raise SystemExit('ERRORE: le coordinate non contengono esattamente i sei punti previsti.')
    dati = {
        'risultato': ott,
        'punti': [dict(r, nome=NODI[r['id']]) for r in punti],
        'nomi': NODI,
        'distanze': distanze,
        'tempi': durate,
    }
    template = SITO / 'template.html'
    if not template.is_file():
        raise SystemExit('ERRORE: manca sito/template.html. Verifica di aver copiato tutta la Fase 4.')
    contenuto = template.read_text(encoding='utf-8')
    segnaposto = '__PW23_DATI_JSON__'
    if contenuto.count(segnaposto) != 1:
        raise SystemExit('ERRORE: segnaposto dati non valido nel template HTML.')
    # Escape di sicurezza: il JSON non può chiudere il tag script HTML.
    json_testo = json.dumps(dati, ensure_ascii=False, separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    pagina = contenuto.replace(segnaposto, json_testo)
    destinazione = SITO / 'index.html'
    destinazione.write_text(pagina, encoding='utf-8')
    print('=== PW23: PAGINA HTML GENERATA ===')
    print('Creato:', destinazione.relative_to(BASE))
    print('Contenuti: contesto aziendale, dati e matrici, grafi schematici, costi e analisi di sensibilita.')
    print('Apri sito/index.html in Chrome o Edge: non serve Internet per visualizzare la pagina.')
    print('NOTA METODOLOGICA: 4 coordinate al livello via/piazza; distanze OSRM e costi didattici dichiarati.')

if __name__ == '__main__':
    main()
