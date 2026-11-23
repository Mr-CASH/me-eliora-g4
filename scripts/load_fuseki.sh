#!/bin/bash
set -e

# Script de chargement des données ÉLIORA-G4 dans Apache Jena Fuseki
# Usage: ./scripts/load_fuseki.sh [FUSEKI_URL] [DATASET]

FUSEKI_URL="${1:-http://localhost:3030}"
DATASET="${2:-eliora}"
ENDPOINT="${FUSEKI_URL}/${DATASET}/data"
SPARQL_ENDPOINT="${FUSEKI_URL}/${DATASET}/sparql"

echo "=========================================================="
echo " Chargement des données ÉLIORA-G4 dans Apache Jena Fuseki "
echo " Endpoint: ${ENDPOINT}"
echo "=========================================================="

# 1. Vérification de la disponibilité de Fuseki
echo "[1/5] Vérification de la disponibilité de Fuseki..."
if ! curl -fsS "${FUSEKI_URL}/" >/dev/null 2>&1; then
    echo "ERREUR : Apache Jena Fuseki n'est pas accessible sur ${FUSEKI_URL}"
    echo "Assurez-vous que le conteneur est démarré avec : docker compose up -d fuseki"
    exit 1
fi
echo "✓ Fuseki est opérationnel."

# 2. Chargement du thésaurus SKOS dans le graphe nommé pour Skosmos (écrasement idempotent)
echo "[2/5] Chargement du Thésaurus SKOS dans le graphe nommé <https://data.ujkz.bf/eliora/thesaurus>..."
curl -s -X PUT -H 'Content-Type: text/turtle' \
     -T thesaurus/thesaurus_g4.ttl \
     "${ENDPOINT}?graph=https://data.ujkz.bf/eliora/thesaurus" > /dev/null
echo "✓ Thésaurus chargé dans le graphe nommé."

# 3. Chargement de l'ontologie OWL dans le graphe par défaut (réinitialisation du graphe par défaut)
echo "[3/5] Chargement de l'Ontologie OWL (eliora_g4.ttl) dans le graphe par défaut..."
curl -s -X PUT -H 'Content-Type: text/turtle' \
     -T ontology/eliora_g4.ttl \
     "${ENDPOINT}?default" > /dev/null
echo "✓ Ontologie chargée."

# 4. Chargement du thésaurus SKOS dans le graphe par défaut
echo "[4/5] Chargement du Thésaurus SKOS dans le graphe par défaut..."
curl -s -X POST -H 'Content-Type: text/turtle' \
     -T thesaurus/thesaurus_g4.ttl \
     "${ENDPOINT}?default" > /dev/null
echo "✓ Thésaurus chargé dans le graphe par défaut."

# 5. Chargement du graphe de publications RDF
echo "[5/5] Chargement du Graphe RDF ÉLIORA (graphe_g4.ttl - 48k+ triplets)..."
curl -s -X POST -H 'Content-Type: text/turtle' \
     -T graph/graphe_g4.ttl \
     "${ENDPOINT}?default" > /dev/null
echo "✓ Graphe de données chargé."

echo "----------------------------------------------------------"
# Vérification du nombre de triplets via SPARQL
TOTAL=$(curl -s -G "${SPARQL_ENDPOINT}" \
  --data-urlencode "query=SELECT (COUNT(*) AS ?n) WHERE { ?s ?p ?o }" \
  -H "Accept: application/sparql-results+json" | \
  python3 -c "import sys, json; data=json.load(sys.stdin); print(data['results']['bindings'][0]['n']['value'])" 2>/dev/null || echo "inconnu")

echo "Succès ! Total de triplets dans le graphe par défaut : ${TOTAL}"
echo "Skosmos est accessible sur : http://localhost:9090/"
echo "Fuseki SPARQL UI : http://localhost:3030/#/dataset/${DATASET}/query"
echo "=========================================================="
