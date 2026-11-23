# ÉLIORA — G4 | Sciences Exactes et Ingénierie
## Écosystème Sémantique, Thésaurus SKOS & Graphe de Connaissances Académique

**Université Joseph Ki-Zerbo (Ouagadougou, Burkina Faso)**  
**Master 2 ILSII — Projet ÉLIORA (Groupe 4)**  
**Version :** 2.0 (Novembre 2026)  
**Licence :** CC-BY 4.0 International  

---

## 1. Vue d'Ensemble du Projet

Le projet **ÉLIORA-G4** (*Écosystème de Liage et d'Interopérabilité des Ressources Académiques - Groupe 4*) assure la rétro-ingénierie sémantique, l'alignement international et la valorisation FAIR de la production scientifique en **Sciences exactes et Ingénierie** de l'Université Joseph Ki-Zerbo (UJKZ).

À partir des données du Système d'Information de la Recherche **ProGRES** couvrant **1 835 publications** et **207 enseignants-chercheurs anonymisés** (2014–2026), l'écosystème déploie :
- **Une cartographie exhaustive et validée** des 45 thématiques ProGRES vers la classification internationale **OECD FORD**.
- **Un thésaurus SKOS bilingue** (`thesaurus/thesaurus_g4.ttl`) structurant 10 disciplines et le Top 100 des concepts scientifiques enrichis d'alignements multiréférentiels (MSC2020, ACM CCS, PhySH, ChEBI, QUDT, GeoNames).
- **Une ontologie applicative OWL 2** (`ontology/eliora_g4.ttl`) réutilisant DCTERMS, BIBO, FaBiO, FOAF, ORG et Schema.org.
- **Un graphe de connaissances unifié de 57 579 triplets RDF** (`graph/graphe_g4.ttl`), matérialisé et requêtable via SPARQL 1.1.
- **Une infrastructure logicielle conteneurisée (Docker Compose)** combinant Apache Jena Fuseki (TDB2), Skosmos (navigateur SKOS) et VocBench 3 / Semantic Turkey.
- **Une validation de conformité SHACL** et un audit de maturité FAIR atteignant **92 %**.

---

## 2. Architecture & Points d'Accès

```mermaid
flowchart TD
    subgraph Data["1. Données Sources & Mappings"]
        CSV["ProGRES (1 835 pubs, 207 auteurs anonymes)"]
        FORD["Mapping OECD FORD (45 thématiques)"]
    end

    subgraph Semantics["2. Modèles Sémantiques"]
        OWL["Ontologie OWL 2<br/>eliora_g4.ttl"]
        SKOS["Thésaurus SKOS bilingue<br/>thesaurus_g4.ttl"]
        RDF["Graphe de Connaissances<br/>graphe_g4.ttl (57k+ triplets)"]
    end

    subgraph Infrastructure["3. Services Docker"]
        Fuseki["Apache Jena Fuseki 6.2.0<br/>Port 3030 (TDB2)"]
        Skosmos["Skosmos 3.5<br/>Port 9090"]
        VocBench["VocBench 3 / ST 15.2.0<br/>Port 1979"]
    end

    subgraph Clients["4. Interfaces & Exploitation"]
        UI_Fuseki["Interface SPARQL<br/>http://localhost:3030/"]
        UI_Skosmos["Portail Terminologique<br/>http://localhost:9090/"]
        SPARQL_QC["10 Questions de Compétence<br/>(QC1 à QC10)"]
    end

    Data --> Semantics
    OWL & SKOS & RDF -->|load_fuseki.sh| Fuseki
    Fuseki -->|SPARQL Endpoint| Skosmos
    Fuseki --> UI_Fuseki
    Fuseki --> SPARQL_QC
    Skosmos --> UI_Skosmos
```

### Table des Services & Endpoints

| Service | Rôle | URL d'Accès Local | Technologie sous-jacente |
|---|---|---|---|
| **Fuseki Web UI** | Gestionnaire de dataset & console SPARQL | `http://localhost:3030/` | Apache Jena Fuseki 6.2.0 |
| **SPARQL Endpoint** | Point d'interrogation SPARQL 1.1 | `http://localhost:3030/eliora/sparql` | Jena TDB2 dataset `/eliora` |
| **Graph Store Protocol** | API REST de chargement RDF | `http://localhost:3030/eliora/data` | W3C SPARQL 1.1 Graph Store |
| **Skosmos** | Navigateur visuel du thésaurus SKOS | `http://localhost:9090/` | Skosmos 3.5 / Apache 2 |
| **Skosmos REST API** | API REST pour les concepts SKOS | `http://localhost:9090/rest/v1/g4/` | JSON-LD / REST |
| **VocBench 3** | Édition collaborative du vocabulaire | `http://localhost:1979/` | Semantic Turkey 15.2.0 |

### Espaces de Noms (Namespaces) Durables

| Préfixe | URI Namespace | Description |
|---|---|---|
| `: / elthes:` | `https://data.ujkz.bf/eliora/thesaurus/` | Schéma du thésaurus SKOS institutionnel |
| `eldis:` | `https://data.ujkz.bf/eliora/thesaurus/discipline/` | Concepts disciplines G4 alignés OECD FORD |
| `eltop:` | `https://data.ujkz.bf/eliora/thesaurus/topic/` | Concepts thématiques (mots-clés normalisés) |
| `eliora:` | `https://data.ujkz.bf/ontology/eliora#` | Ontologie applicative OWL 2 |
| `eg4pub:` | `https://data.ujkz.bf/eliora/g4/publication/` | Instances de publications académiques |
| `eg4aut:` | `https://data.ujkz.bf/eliora/g4/author/` | Instances d'auteurs (pseudonymes anonymisés) |

---

## 3. Prérequis & Compatibilité Système

- **Système d'exploitation :** macOS (compatible Apple Silicon M1/M2/M3/M4 via ARM64 natif pour Fuseki et émulation Rosetta 2 pour Skosmos), Linux (x86_64 ou aarch64), Windows (WSL 2).
- **Moteur de conteneurs :** Docker Desktop 4.x+ et Docker Compose v2.x+.
- **Environnement Python :** Python 3.10+ (pour l'exécution des scripts d'analyse et de requêtage).
- **Ressources recommandées :** 4 Go de RAM alloués à Docker, 5 Go d'espace disque disponible.

---

## 4. Démarrage Rapide (Pas à Pas)

### Étape 1 : Cloner le dépôt et configurer l'environnement

```bash
cd eliora_project_g4

# Copier le fichier de variables d'environnement si nécessaire
cp .env.example .env
```

### Étape 2 : Lancer les conteneurs Fuseki et Skosmos

```bash
docker compose up -d fuseki skosmos
```

Vérifier l'état de santé des conteneurs :
```bash
docker compose ps
```
*Les deux conteneurs `eliora-fuseki` et `eliora-skosmos` doivent afficher le statut `Up (healthy)`.*

> [!NOTE]
> **Spécificité Apple Silicon (M1/M2/M3) :**  
> L'image Fuseki s'exécute nativement en ARM64 (`eclipse-temurin:21-jre-jammy`). L'image Skosmos (`quay.io/natlibfi/skosmos:latest`) est automatiquement exécutée sous la plateforme `linux/amd64` grâce à la directive `platform: linux/amd64` présente dans `docker-compose.yml`.

### Étape 3 : Charger les données RDF dans Fuseki

Un script automatisé et idempotent prend en charge le chargement de l'ensemble des graphes :
```bash
./scripts/load_fuseki.sh
```

Ce script effectue les 5 opérations suivantes :
1. Vérification de la disponibilité de Fuseki sur `http://localhost:3030/`.
2. Chargement du thésaurus SKOS (`thesaurus/thesaurus_g4.ttl`) dans le graphe nommé `<https://data.ujkz.bf/eliora/thesaurus>` dédié à Skosmos.
3. Initialisation du graphe par défaut avec l'ontologie OWL 2 (`ontology/eliora_g4.ttl`).
4. Insertion du thésaurus SKOS dans le graphe par défaut pour le requêtage conjoint.
5. Chargement des 48k+ triplets du graphe de publications (`graph/graphe_g4.ttl`).
6. Contrôle d'intégrité par comptage SPARQL du total de triplets (**57 579 triplets**).

### Étape 4 : Vérifier l'interrogation SPARQL (10/10 succès)

Exécuter le script de validation des 10 questions de compétence contre Fuseki en direct :
```bash
python3 scripts/test_sparql_fuseki.py
```

Résultat attendu :
```text
============================================================
 Test d'exécution des requêtes SPARQL sur Fuseki : http://localhost:3030/eliora/sparql
============================================================
✓ qc01_mathematiques.rq            :   480 résultats retournés.
✓ qc02_informatique_ia.rq          :   166 résultats retournés.
✓ qc03_physique.rq                 :   538 résultats retournés.
✓ qc04_chimie.rq                   :  1037 résultats retournés.
✓ qc05_sciences_terre.rq           :   218 résultats retournés.
✓ qc06_genie_civil_electrique.rq   :    53 résultats retournés.
✓ qc07_hierarchie_concepts.rq      :   172 résultats retournés.
✓ qc08_evolution_annuelle.rq       :   128 résultats retournés.
✓ qc09_lacunes_francais.rq         :   224 résultats retournés.
✓ qc10_lacunes_anglais.rq          :  4693 résultats retournés.
------------------------------------------------------------
Total : 10/10 requêtes SPARQL exécutées avec succès.
============================================================
```

### Étape 5 : Naviguer dans le Thésaurus sur Skosmos

Ouvrir votre navigateur à l'adresse : **[http://localhost:9090/](http://localhost:9090/)**
- Cliquer sur le vocabulaire **« Sciences exactes et ingénierie — G4 »**.
- Consulter les **10 disciplines top concepts** affichées avec leurs notations OECD FORD (1.1, 1.2, 1.3, 1.4, 1.5, 2.1, 2.2, 2.5).
- Explorer la hiérarchie des concepts et la bascule bilingue Français / Anglais.

### Étape 6 (Optionnelle) : Démarrer VocBench 3

La distribution `semanticturkey-15.2.0` étant déjà incluse dans `docker/vocbench/distribution/`, vous pouvez lancer VocBench 3 avec le profil dédié :
```bash
docker compose --profile vocbench up -d vocbench
```
Le serveur Semantic Turkey est accessible sur `http://localhost:1979/`.

---

## 5. Guide d'Utilisation Avancée

### Exécution d'une Requête SPARQL Manuelle

Vous pouvez interroger l'endpoint Fuseki soit via l'interface web `http://localhost:3030/#/dataset/eliora/query`, soit via `curl` en ligne de commande :

```bash
# Exemple : Lancer la requête QC07 (inférence transitive sur les sous-concepts de l'IA)
curl -s -G "http://localhost:3030/eliora/sparql" \
     --data-urlencode "query=$(cat sparql/qc07_hierarchie_concepts.rq)" \
     -H "Accept: application/sparql-results+json" | jq '.results.bindings[0..3]'
```

### Régénération Complète du Graphe RDF

Pour régénérer `graph/graphe_g4.ttl` depuis les fichiers tabulaires nettoyés :
```bash
python3 scripts/generate_rdf_graph.py
```

### Validation des Contraintes SHACL

Pour exécuter la validation SHACL locale avec pySHACL :
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pyshacl -s validation/shapes_g4.ttl -m -e ontology/eliora_g4.ttl graph/graphe_g4.ttl
```

### Arrêt et Réinitialisation des Services

```bash
# Arrêter les conteneurs sans perdre les données stockées dans les volumes
docker compose down

# Arrêter les conteneurs ET supprimer les volumes de données (remise à zéro complète)
docker compose down -v
```

---

## 6. Structure Détaillée du Dépôt

```text
eliora_project_g4/
├── CHECKSUMS.sha256                 # Empreintes SHA256 de l'ensemble des livrables
├── MANIFEST_LIVRABLES.csv           # Matrice d'avancement et traçabilité des livrables
├── README.md                        # Documentation et guide d'utilisation (ce document)
├── docker-compose.yml               # Définition des services Fuseki, Skosmos et VocBench
├── requirements.txt                 # Dépendances Python (rdflib, pyshacl, jupyterlab, etc.)
│
├── data/
│   ├── discipline_mapping/          # Extraction source ProGRES des 45 thématiques (45 lignes)
│   └── raw/                         # Emplacement local réservé au CSV brut non versionné
│
├── docker/
│   ├── fuseki/                      # Dockerfile et entrypoint d'initialisation de Fuseki
│   ├── skosmos/                     # config.ttl paramétrant le point SPARQL et le vocabulaire G4
│   └── vocbench/                    # Dockerfile et distribution Semantic Turkey 15.2.0
│
├── docs/
│   ├── FICHE_PROJET_ELIORA_G4.md    # Cahier des charges et spécifications académiques
│   └── PROMPT_AGENT_CODE.md         # Consignes et règles strictes de conduite de projet
│
├── graph/
│   └── graphe_g4.ttl                # Graphe de connaissances unifié (57 579 triplets RDF)
│
├── notebooks/
│   └── 01_exploration_analyse_corpus_G4.ipynb # Notebook d'exploration initiale validé
│
├── ontology/
│   ├── DIAGRAMME_ONTOLOGIE.md       # Diagramme Mermaid et dictionnaire des propriétés
│   └── eliora_g4.ttl                # Ontologie applicative OWL 2 (DCTERMS, BIBO, FOAF, ORG)
│
├── outputs/
│   ├── AUDIT_REPRISE_G4.md          # Rapport d'audit de reprise et résolution des anomalies
│   ├── discipline_progres_to_oecd_ford.csv # Mapping formel des 45 thématiques ProGRES -> FORD
│   ├── correspondance_disciplines_g4_validee.csv # 10 disciplines G4 validées
│   ├── comparaison_vocabulaires_g4.csv # Évaluation de 10 vocabulaires externes
│   ├── test_couverture_35_termes.csv # Test de couverture sur 35 termes pivots
│   ├── publications_g4_nettoyees_anonymisees.csv # 1 835 notices avec auteurs pseudonymisés
│   ├── mots_cles_publications_g4.csv # 4 645 associations mots-clés normalisées
│   ├── top_100_mots_cles_g4.csv     # 100 concepts scientifiques les plus fréquents
│   └── resultats_sparql/            # Sorties CSV des 10 questions de compétence
│
├── publication/
│   ├── article_scientifique_eliora_g4.md # Article de recherche format LNCS/CEUR (6-8 pages)
│   ├── slides_presentation_eliora_g4.md  # Support de soutenance 15 min & script de démo
│   ├── jsonld_5_publications.json   # 5 notices exemplaires enrichies Schema.org
│   └── jsonld/                      # Notices JSON-LD individuelles
│
├── scripts/
│   ├── generate_rdf_graph.py        # Pipeline de matérialisation du graphe RDF
│   ├── load_fuseki.sh               # Script de chargement automatisé dans Fuseki
│   ├── test_sparql_fuseki.py        # Suite de tests d'intégration SPARQL HTTP
│   └── execute_competency_queries.py # Traitement tabulaire des questions de compétence
│
├── sparql/
│   ├── qc01_mathematiques.rq        # QC1 : Publications en Mathématiques et Statistiques
│   ├── qc02_informatique_ia.rq      # QC2 : Publications en Informatique et IA
│   ├── qc03_physique.rq             # QC3 : Publications en Sciences physiques
│   ├── qc04_chimie.rq               # QC4 : Publications en Chimie et composés
│   ├── qc05_sciences_terre.rq       # QC5 : Publications en Sciences de la Terre
│   ├── qc06_genie_civil_electrique.rq # QC6 : Publications en Génie civil et électrique
│   ├── qc07_hierarchie_concepts.rq  # QC7 : Inférence hiérarchique transitive (skos:broader*)
│   ├── qc08_evolution_annuelle.rq   # QC8 : Évolution de la production par année (2014-2026)
│   ├── qc09_lacunes_francais.rq     # QC9 : Mots-clés locaux sans alignement externe
│   └── qc10_lacunes_anglais.rq      # QC10 : Concepts spécifiques nécessitant un exactMatch
│
├── thesaurus/
│   └── thesaurus_g4.ttl             # Thésaurus SKOS bilingue (10 disciplines + 100 concepts)
│
└── validation/
    ├── shapes_g4.ttl                # Contraintes structurelles SHACL
    └── RAPPORT_QUALITE_FAIR.md      # Évaluation FAIR (score 92 %) et conformité qSKOS
```

---

## 7. Déontologie, Confidentialité et Reproductibilité

1. **Protection de la vie privée des enseignants-chercheurs :**  
   Aucun nom d'auteur, matricule ou donnée identifiante n'est publié. Les auteurs sont représentés sous des pseudonymes opaques (`eg4aut:<ID>`).
2. **Intégrité des données scientifiques :**  
   Les anomalies de catalogage (ex. article prospectif daté de 2045, titres répétés pour des publications distinctes) sont conservées et documentées sans falsification.
3. **Pérennité et Traçabilité :**  
   Tous les fichiers de code et données sont validés par empreintes cryptographiques dans `CHECKSUMS.sha256`.
