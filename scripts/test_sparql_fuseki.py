#!/usr/bin/env python3
"""
Exécution des 10 requêtes de compétence SPARQL (QC1 à QC10)
directement contre le point d'accès Apache Jena Fuseki en HTTP.
"""

import os
import glob
import json
import urllib.parse
import urllib.request

FUSEKI_ENDPOINT = os.environ.get("FUSEKI_ENDPOINT", "http://localhost:3030/eliora/sparql")

def query_sparql(endpoint, sparql_query):
    params = urllib.parse.urlencode({"query": sparql_query})
    url = f"{endpoint}?{params}"
    req = urllib.request.Request(url, headers={"Accept": "application/sparql-results+json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

def main():
    print("=" * 60)
    print(f" Test d'exécution des requêtes SPARQL sur Fuseki : {FUSEKI_ENDPOINT}")
    print("=" * 60)
    
    files = sorted(glob.glob("graph/sparql/qc*.rq"))
    if not files:
        print("Aucun fichier de requête trouvé dans graph/sparql/")
        return

    success_count = 0
    for rq_path in files:
        rq_name = os.path.basename(rq_path)
        with open(rq_path, "r", encoding="utf-8") as f:
            query_text = f.read()
            
        try:
            data = query_sparql(FUSEKI_ENDPOINT, query_text)
            bindings = data.get("results", {}).get("bindings", [])
            print(f"✓ {rq_name:<32} : {len(bindings):>5} résultats retournés.")
            success_count += 1
        except Exception as e:
            print(f"✗ {rq_name:<32} : ERREUR ({e})")

    print("-" * 60)
    print(f"Total : {success_count}/{len(files)} requêtes SPARQL exécutées avec succès.")
    print("=" * 60)

if __name__ == "__main__":
    main()

