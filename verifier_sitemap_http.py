#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contrôle HTTP et casse des URL du sitemap du dépôt réel.

Dépôt : https://github.com/hadrim-Dnl/mathematiques-espagnol
Site  : https://hadrim-dnl.github.io/mathematiques-espagnol/

Usage :
    python verifier_sitemap_http.py
    python verifier_sitemap_http.py sitemap.xml

Sortie : rapport_sitemap_http.csv
Aucune bibliothèque externe requise.
"""

import csv
import json
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

SITEMAP_PAR_DEFAUT = "sitemap.xml"
DEPOT_GITHUB = "hadrim-Dnl/mathematiques-espagnol"
BRANCHE = "main"
PREFIXE_PAGES = "/mathematiques-espagnol/"
RAPPORT = "rapport_sitemap_http.csv"
TIMEOUT = 20
PAUSE = 0.15
USER_AGENT = "SitemapVerifier/2.0 (+https://hadrim-dnl.github.io/mathematiques-espagnol/)"


def requete(url, accept="*/*"):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": accept})
    return urllib.request.urlopen(req, timeout=TIMEOUT, context=ssl.create_default_context())


def lire_sitemap(source):
    if source.startswith(("http://", "https://")):
        with requete(source, "application/xml,text/xml;q=0.9,*/*;q=0.8") as rep:
            contenu = rep.read()
    else:
        contenu = Path(source).read_bytes()
    racine = ET.fromstring(contenu)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [e.text.strip() for e in racine.findall("sm:url/sm:loc", ns) if e.text and e.text.strip()]


def fichiers_github():
    api = f"https://api.github.com/repos/{DEPOT_GITHUB}/git/trees/{BRANCHE}?recursive=1"
    req = urllib.request.Request(api, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    with urllib.request.urlopen(req, timeout=TIMEOUT) as rep:
        data = json.loads(rep.read().decode("utf-8"))
    if data.get("truncated"):
        print("AVERTISSEMENT : arbre GitHub tronqué par l’API.")
    return [x["path"] for x in data.get("tree", []) if x.get("type") == "blob"]


def verifier_http(url):
    debut = time.time()
    try:
        with requete(url, "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8") as rep:
            code = rep.getcode()
            finale = rep.geturl()
            rep.read(256)
        return code, finale, round((time.time() - debut) * 1000), ""
    except urllib.error.HTTPError as err:
        return err.code, err.geturl(), round((time.time() - debut) * 1000), str(err)
    except Exception as err:
        return "ERREUR", "", round((time.time() - debut) * 1000), str(err)


def chemin_depot(url):
    path = urllib.parse.unquote(urllib.parse.urlparse(url).path)
    if not path.startswith(PREFIXE_PAGES):
        return None
    relatif = path[len(PREFIXE_PAGES):]
    return "index.html" if not relatif else relatif


def main():
    source = sys.argv[1] if len(sys.argv) > 1 else SITEMAP_PAR_DEFAUT
    try:
        urls = lire_sitemap(source)
    except Exception as err:
        print("Impossible de lire le sitemap :", err)
        return 2

    try:
        fichiers = fichiers_github()
        par_minuscule = {}
        for fichier in fichiers:
            par_minuscule.setdefault(fichier.lower(), []).append(fichier)
        casse_disponible = True
    except Exception as err:
        print("Contrôle de casse GitHub indisponible :", err)
        fichiers, par_minuscule, casse_disponible = [], {}, False

    lignes, anomalies = [], 0
    for n, url in enumerate(urls, 1):
        code, finale, duree, detail = verifier_http(url)
        chemin = chemin_depot(url)
        if not casse_disponible:
            casse, nom_reel = "NON_TESTEE", ""
        elif chemin is None:
            casse, nom_reel = "HORS_DEPOT", ""
        elif chemin in fichiers:
            casse, nom_reel = "OK", chemin
        elif chemin.lower() in par_minuscule:
            casse, nom_reel = "CASSE_INCORRECTE", " | ".join(par_minuscule[chemin.lower()])
        else:
            casse, nom_reel = "ABSENT_DU_DEPOT", ""

        http_ok = isinstance(code, int) and 200 <= code < 300
        redirection = "OUI" if finale and finale != url else "NON"
        if not http_ok or casse not in ("OK", "NON_TESTEE"):
            anomalies += 1
        lignes.append({
            "numero": n, "code_http": code, "http_ok": "OUI" if http_ok else "NON",
            "redirection": redirection, "duree_ms": duree, "casse": casse,
            "nom_reel_github": nom_reel, "url_finale": finale, "url": url, "detail": detail
        })
        print(f"[{n:02d}/{len(urls):02d}] HTTP {code} | casse {casse} | {url}")
        time.sleep(PAUSE)

    champs = ["numero", "code_http", "http_ok", "redirection", "duree_ms", "casse",
              "nom_reel_github", "url_finale", "url", "detail"]
    with open(RAPPORT, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=champs, delimiter=";")
        writer.writeheader()
        writer.writerows(lignes)

    print(f"\nURLs contrôlées : {len(urls)}")
    print(f"Anomalies : {anomalies}")
    print(f"Rapport : {Path(RAPPORT).resolve()}")
    return 0 if anomalies == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
