#!/usr/bin/env python3
"""PW23: geocodifica sei indirizzi e scarica la matrice direzionale stradale.

Richiede Python 3.9+ e connessione a Internet. Nessuna libreria esterna.
Dati OSM: (c) contributori OpenStreetMap, ODbL; Nominatim e OSRM.
Da eseguire una sola volta per l'esercizio (con cache per non ripetere le ricerche).
"""

import csv
import datetime as dt
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "dati"
OUTPUT = BASE / "risultati"
CACHE = DATA / "cache_geocodifica.json"
INPUT = DATA / "punti_consegna.csv"
# Nominatim e OSRM richiedono un User-Agent identificativo.
UA = "PW23-Pegaso-Pianificazione-Consegne/1.0 (progetto didattico non commerciale)"
CODES = ["D", "C1", "C2", "C3", "C4", "C5"]
URL_NOMINATIM = "https://nominatim.openstreetmap.org/search"
URL_OSRM = "https://router.project-osrm.org/table/v1/driving/"


def normalizza(s):
    t = unicodedata.normalize("NFKD", str(s).casefold())
    return " ".join(re.sub(r"[^a-z0-9]+", " ", "".join(ch for ch in t if not unicodedata.combining(ch))).split())


def scarica_json(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": UA, "Accept": "application/json", "Accept-Language": "it"},
    )
    with urllib.request.urlopen(request, timeout=45) as risposta:
        return json.load(risposta)


def carica_punti():
    with INPUT.open("r", newline="", encoding="utf-8-sig") as f:
        points = list(csv.DictReader(f, delimiter=";"))
    if [p["id"] for p in points] != CODES:
        raise ValueError("Ordine dei punti non valido: attesi D,C1,C2,C3,C4,C5")
    return points


def salva_csv(path, intestazioni, righe):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(intestazioni)
        writer.writerows(righe)


def salva_cache(cache):
    CACHE.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")


def ricerca_geografica(p, cache, last_request):
    chiave = p["id"] + ":" + p["indirizzo"] + ":" + p["localita"]
    if chiave in cache:
        print("  %s: coordinate lette dalla cache" % p["id"])
        return cache[chiave], last_request

    queries = [
        f'{p["indirizzo"]}, {p["localita"]}, Salerno, Campania, Italia',
        f'{p["indirizzo"]}, {p["comune"]}, Campania, Italia',
        f'{p["indirizzo"]}, {p["localita"]}, Italia',
    ]
    via = normalizza(re.sub(r"\b\d+\b", "", p["indirizzo"]))
    for q in dict.fromkeys(queries):
        # max 1 richiesta/sec a Nominatim, anche se un indirizzo richiede tentativi.
        wait = 1.2 - (time.monotonic() - last_request)
        if wait > 0:
            time.sleep(wait)
        params = urllib.parse.urlencode({
            "q": q, "format": "jsonv2", "addressdetails": 1,
            "limit": 7, "countrycodes": "it",
        })
        url = URL_NOMINATIM + "?" + params
        last_request = time.monotonic()
        risultati = scarica_json(url)
        for r in risultati:
            label = normalizza(r.get("display_name", ""))
            # Il risultato deve riferirsi alla località e almeno alla via/piazza,
            # MAI al solo centro del comune (non e' una distanza reale tra indirizzi).
            comune_match = normalizza(p["localita"]) in label or normalizza(p["comune"]) in label
            via_match = via in label
            country_ok = r.get("address", {}).get("country_code") == "it"
            if not (comune_match and via_match and country_ok):
                continue
            indirizzo_num = re.search(r"\b\d+\b", p["indirizzo"])
            house_number = normalizza(r.get("address", {}).get("house_number", ""))
            quality = "numero_civico_trovato" if indirizzo_num and house_number == indirizzo_num.group(0) else "via_verificare_su_mappa"
            point = {
                "lat": float(r["lat"]), "lon": float(r["lon"]),
                "display_name": r["display_name"], "qualita": quality,
                "osm_type": r.get("osm_type", ""), "osm_id": r.get("osm_id", ""),
                "query": q, "url_ricerca": url,
            }
            cache[chiave] = point
            salva_cache(cache)
            print(f'  {p["id"]}: {r["display_name"]} [{quality}]')
            return point, last_request
    raise RuntimeError(
        f'Geocodifica non sufficientemente precisa per {p["id"]}: '
        f'{p["indirizzo"]}, {p["localita"]}. Nessuna distanza inventata: '
        'verifica il punto su una mappa e aggiorna il file punti_consegna.csv.'
    )


def calcola_osrm(geocodificati):
    coordinate = ";".join(f'{x["lon"]:.7f},{x["lat"]:.7f}' for x in geocodificati)
    url = URL_OSRM + coordinate + "?annotations=duration,distance"
    j = scarica_json(url)
    if j.get("code") != "Ok":
        raise RuntimeError("OSRM ha restituito: " + str(j.get("code", "errore sconosciuto")))
    dists = j.get("distances")
    times = j.get("durations")
    if not dists or not times or len(dists) != 6 or len(times) != 6:
        raise ValueError("Matrice OSRM incompleta")
    for i in range(6):
        if len(dists[i]) != 6 or len(times[i]) != 6:
            raise ValueError(f"Riga incompleta nel risultato OSRM: {i}")
        for k in range(6):
            if dists[i][k] is None or times[i][k] is None:
                raise ValueError(f"Percorso stradale non disponibile: {CODES[i]} -> {CODES[k]}")
            if dists[i][k] < 0 or times[i][k] < 0:
                raise ValueError("Risultato OSRM numericamente non valido")
    return url, j


def main():
    print("\n=== Project Work PW23 - MATRICE STRADALE ===")
    print("Geocodifica da OpenStreetMap/Nominatim. Percorsi auto da OSRM.")
    print("ATTENZIONE: le coordinate vanno controllate nel file risultante.\n")
    punti = carica_punti()
    DATA.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    geo = []
    last_request = 0.0
    for p in punti:
        position, last_request = ricerca_geografica(p, cache, last_request)
        geo.append(position)

    url_routing, risposta = calcola_osrm(geo)
    distanze = risposta["distances"]
    tempi = risposta["durations"]
    # La matrice e' DIREZIONALE: D->C1 puo' essere diverso da C1->D.
    salva_csv(OUTPUT / "matrice_distanze_km.csv", ["da_a"] + CODES,
              [[code] + [f"{distanze[i][j]/1000:.3f}" for j in range(6)] for i, code in enumerate(CODES)])
    salva_csv(OUTPUT / "matrice_tempi_min.csv", ["da_a"] + CODES,
              [[code] + [f"{tempi[i][j]/60:.2f}" for j in range(6)] for i, code in enumerate(CODES)])
    salva_csv(DATA / "coordinate_geocodificate.csv",
              ["id", "latitudine", "longitudine", "nome_risultato", "qualita", "fonte"],
              [[p["id"], f'{g["lat"]:.7f}', f'{g["lon"]:.7f}', g["display_name"], g["qualita"], "Nominatim / OpenStreetMap"] for p, g in zip(punti, geo)])
    warnings = []
    for p, g in zip(punti, geo):
        if g["qualita"] != "numero_civico_trovato":
            warnings.append(f'{p["id"]}: geocodifica a livello di via/piazza, non accesso civico certificato, geocodifica individuata: {g["display_name"]}')
    for i, w in enumerate(risposta.get("sources", [])):
        if w and (w.get("distance") or 0) > 200:
            warnings.append(f'{CODES[i]}: punto stradale OSRM a {w["distance"]:.1f} m dal punto geografico.')
    time_utc = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    metadati = {
        "date_utc": time_utc,
        "note": "Distanza del percorso PIU RAPIDO in automobile stimato da OSRM, non necessariamente il piu CORTO; nessun dato di traffico live.",
        "unit_distance": "metri nella risposta originale; chilometri nel CSV", "unit_time": "secondi nella risposta originale; minuti nel CSV",
        "punto_origine": "Sede aziendale pubblica impiegata come deposito IPOTETICO",
        "clienti": "Cinque consegne SIMULATE presso indirizzi geografici reali (sedi comunali).",
        "routing_service": "OSRM demo server", "routing_url": url_routing,
        "geocoding_service": "Nominatim - OpenStreetMap",
        "osm_attribution": "(c) OpenStreetMap contributors, ODbL 1.0 - https://www.openstreetmap.org/copyright",
        "warnings": warnings,
        "geocoding": [{"id": p["id"], **g} for p, g in zip(punti, geo)],
    }
    (OUTPUT / "tracciabilita_distanze.json").write_text(json.dumps(metadati, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUTPUT / "controlli_geografici.txt").write_text("\n".join(warnings) if warnings else "Nessun avviso automatico: verificare comunque la mappa per tutti i punti.", encoding="utf-8")
    print("\nCREATI:")
    print("- dati/coordinate_geocodificate.csv")
    print("- risultati/matrice_distanze_km.csv")
    print("- risultati/matrice_tempi_min.csv")
    print("- risultati/tracciabilita_distanze.json")
    print("- risultati/controlli_geografici.txt")
    if warnings:
        print("\nATTENZIONE: %d possibili discrepanze geografiche: vedere risultati/controlli_geografici.txt" % len(warnings))
    print("\nPrima di usare la matrice nella relazione, controllare i punti sulle mappe.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, RuntimeError, urllib.error.URLError) as exc:
        print("\nERRORE: " + str(exc))
        print("Nessuna distanza viene inventata. Controlla connessione, indirizzi, servizi Nominatim/OSRM.")
        sys.exit(1)
