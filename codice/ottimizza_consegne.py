#!/usr/bin/env python3
"""PW 23 Pegaso — soluzione esatta per enumerazione completa, senza librerie esterne.

Esecuzione dalla radice PW23_Fase2: python3 codice/ottimizza_consegne.py
Legge le matrici generate nella Fase 2 e le ipotesi dichiarate nella Fase 3.
"""
from __future__ import annotations
import csv
import itertools
import json
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
DATI = RADICE / 'dati'
RISULTATI = RADICE / 'risultati'


def matrice(nome: str) -> dict[str, dict[str, float]]:
    path = RISULTATI / nome
    if not path.exists():
        raise FileNotFoundError(f"Manca {path}. Esegui prima il calcolo delle distanze.")
    with path.open('r', encoding='utf-8-sig', newline='') as f:
        righe = list(csv.DictReader(f, delimiter=';'))
    nodi = ['D','C1','C2','C3','C4','C5']
    if {r['da_a'] for r in righe} != set(nodi):
        raise ValueError(f"Nodi non coerenti nella matrice {nome}")
    m = {r['da_a']: {n: float(r[n]) for n in nodi} for r in righe}
    if any(abs(m[n][n]) > 1e-6 for n in nodi):
        raise ValueError(f"La diagonale della matrice {nome} deve essere 0")
    if any(m[a][b] < 0 for a in nodi for b in nodi):
        raise ValueError('Non sono ammesse distanze o durate negative')
    return m


def lunghezza(percorso: tuple[str,...], m: dict) -> float:
    sequenza = ('D',) + percorso + ('D',)
    return sum(m[a][b] for a,b in zip(sequenza, sequenza[1:]))


def migliore_ordine(clienti: tuple[str,...], m: dict) -> tuple[tuple[str,...],float]:
    return min(((p, lunghezza(p,m)) for p in itertools.permutations(clienti)), key=lambda x:(x[1],x[0]))


def soluzione_un_veicolo(clienti: tuple[str,...], m: dict):
    return migliore_ordine(clienti,m)


def soluzione_due_veicoli(clienti: tuple[str,...], m: dict, quantita: dict, capacita: int):
    # Due veicoli identici: C1 sempre nel gruppo A, per eliminare i duplicati A/B.
    # Tutte le bipartizioni non vuote e tutte le permutazioni dei giri sono esaminate.
    candidati=[]
    n=len(clienti)
    for mask in range(1, 2**n-1):
        if not (mask & 1):
            continue
        a=tuple(c for j,c in enumerate(clienti) if mask & (1<<j))
        b=tuple(c for j,c in enumerate(clienti) if not mask & (1<<j))
        qa=sum(quantita[c] for c in a)
        qb=sum(quantita[c] for c in b)
        if qa > capacita or qb > capacita: continue
        pa,ca=migliore_ordine(a,m)
        pb,cb=migliore_ordine(b,m)
        candidati.append({'percorsi':[pa,pb], 'somma':ca+cb,
                          'carichi_kg':[qa,qb], 'numero_partizioni_ammissibili':None})
    if not candidati:
        raise ValueError('Nessuna partizione ammissibile: rivedere le capacita e le quantita')
    ottima=min(candidati,key=lambda r:(r['somma'],r['percorsi']))
    ottima['numero_partizioni_ammissibili']=len(candidati)
    return ottima


def arrotonda(x): return round(float(x),3)


def main():
    km=matrice('matrice_distanze_km.csv')
    minuti=matrice('matrice_tempi_min.csv')
    with (DATI/'ipotesi_operativi.json').open(encoding='utf-8') as f:
        cfg=json.load(f)
    clienti=('C1','C2','C3','C4','C5')
    q={c:cfg['quantita_kg'][c] for c in clienti}
    tot=sum(q.values())
    grande=cfg['veicolo_grande']
    piccolo=cfg['veicolo_piccolo']
    if tot > grande['capacita_kg']:
        raise ValueError('Il veicolo grande deve poter servire tutti i clienti')
    if not(piccolo['capacita_kg'] < tot <= 2*piccolo['capacita_kg']):
        raise ValueError('Devono essere indispensabili entrambi i veicoli piccoli')
    p1,k1=soluzione_un_veicolo(clienti,km)
    p1t,t1opt=soluzione_un_veicolo(clienti,minuti)
    s2=soluzione_due_veicoli(clienti,km,q,piccolo['capacita_kg'])
    s2t=soluzione_due_veicoli(clienti,minuti,q,piccolo['capacita_kg'])
    k2=s2['somma']
    t1=lunghezza(p1,minuti)
    t2=sum(lunghezza(tuple(p),minuti) for p in s2['percorsi'])
    carico=cfg['minuti_carico_iniziale_per_veicolo']
    scarico=cfg['minuti_scarico_per_cliente']
    autista=cfg['costo_autista_euro_ora']
    ore1=(t1+carico+scarico*len(clienti))/60
    ore2=(t2+2*carico+scarico*len(clienti))/60
    base1=k1*grande['costo_euro_km']+ore1*autista
    costo1=grande['noleggio_euro_giorno']+base1
    costo2=2*piccolo['noleggio_euro_giorno']+k2*piccolo['costo_euro_km']+ore2*autista
    soglia_noleggio_grande=costo2-base1
    analisi=[]
    for prezzo in range(50,131,5):
        val=prezzo+base1
        analisi.append({'noleggio_grande_euro':prezzo,'costo_un_veicolo_euro':round(val,2),
                        'costo_due_veicoli_euro':round(costo2,2),
                        'scenario_piu_economico':'uno' if val<costo2 else ('due' if val>costo2 else 'pari')})
    output={
        'stato':'CASO DI STUDIO COMPLETATO — quattro nodi (D, C2, C3, C4) localizzati a livello di strada/piazza; precisione dichiarata',
        'metodo':'Enumerazione completa delle 120 permutazioni (un veicolo), delle bipartizioni e permutazioni (due veicoli)',
        'nota':'Matrici OSRM: lunghezza e tempo stimati degli itinerari automobilistici scelti dal servizio; non garanzia del tragitto piu corto in km',
        'quantita_kg':q,'totale_kg':tot,
        'uno':{'percorso':['D',*p1,'D'],'distanza_km':arrotonda(k1),'tempo_guida_min':arrotonda(t1),
               'percorso_min_tempo':['D',*p1t,'D'],'tempo_minimo_min':arrotonda(t1opt),
               'costo_euro':round(costo1,2)},
        'due':{'percorsi':[['D',*p,'D'] for p in s2['percorsi']],
               'carichi_kg':s2['carichi_kg'],
               'distanza_complessiva_km':arrotonda(k2),'tempo_guida_somma_min':arrotonda(t2),
               'percorsi_min_tempo':[['D',*p,'D'] for p in s2t['percorsi']],
               'tempo_minimo_somma_min':arrotonda(s2t['somma']),
               'partizioni_ammissibili':s2['numero_partizioni_ammissibili'],
               'costo_euro':round(costo2,2)},
        'confronto':{'piu_economico':'uno' if costo1<costo2 else 'due',
                     'risparmio_euro':round(abs(costo1-costo2),2),
                     'noleggio_grande_pareggio_euro_giorno':round(soglia_noleggio_grande,2),
                     'sensibilita_noleggio_grande':analisi},
        'ipotesi_economiche':cfg,
    }
    RISULTATI.mkdir(parents=True,exist_ok=True)
    with (RISULTATI/'ottimizzazione_e_confronto.json').open('w',encoding='utf-8') as f:
        json.dump(output,f,indent=2,ensure_ascii=False)
    with (RISULTATI/'sensibilita_noleggio_grande.csv').open('w',encoding='utf-8-sig',newline='') as f:
        campi=list(analisi[0])
        writer=csv.DictWriter(f,fieldnames=campi,delimiter=';');writer.writeheader();writer.writerows(analisi)
    print('=== PW23: OTTIMIZZAZIONE E CONFRONTO ECONOMICO ===')
    print('UN VEICOLO :', ' -> '.join(['D',*p1,'D']), f'| {k1:.3f} km | {t1:.2f} min | {costo1:.2f} EUR')
    print('DUE VEICOLI:')
    for p,car in zip(s2['percorsi'],s2['carichi_kg']):
        print('  ', ' -> '.join(['D',*p,'D']), '| carico',car,'kg')
    print(f'  Totali: {k2:.3f} km | {t2:.2f} min guida cumulati | {costo2:.2f} EUR')
    print(f'Scenario piu economico: {output["confronto"]["piu_economico"]} | differenza {abs(costo1-costo2):.2f} EUR')
    print(f'Noleggio veicolo grande al pareggio: {soglia_noleggio_grande:.2f} EUR/giorno')
    print('CREATI: risultati/ottimizzazione_e_confronto.json e risultati/sensibilita_noleggio_grande.csv')
    print('NOTA METODOLOGICA: D, C2, C3 e C4 sono localizzati a livello di via/piazza; non sono accessi civici certificati.')

if __name__=='__main__':
    main()
