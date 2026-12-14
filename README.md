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
| **VocBench 3** | Édition collaborative du vocabulaire | `http://localhost:1979/vocbench3` | Semantic Turkey 15.2.0 |

### Espaces de Noms (Namespaces) Durables

| Préfixe | URI Namespace | Description |
|---|---|---|
| `:  elthes:` | `https://data.ujkz.bf/eliora/thesaurus/` | Schéma du thésaurus SKOS institutionnel |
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
Le serveur Semantic Turkey est accessible sur `http://localhost:1979/vocbench3`.

---

## 5. Guide d'Utilisation Avancée

### Exécution d'une Requête SPARQL Manuelle

Vous pouvez interroger l'endpoint Fuseki soit via l'interface web `http://localhost:3030/#/dataset/eliora/query`, soit via `curl` en ligne de commande :

```bash
# Exemple : Lancer la requête QC07 (inférence transitive sur les sous-concepts de l'IA)
curl -s -G "http://localhost:3030/eliora/sparql" \
     --data-urlencode "query=$(cat graph/sparql/qc07_hierarchie_concepts.rq)" \
     -H "Accept: application/sparql-results+json" | jq '.results.bindings[0..3]'
```

### Régénération Complète du Graphe RDF

Pour régénérer `graph/graphe_g4.ttl` depuis les fichiers tabulaires nettoyés :
```bash
python3 scripts/generate_rdf_graph.py
```

### Validation des Contraintes SHACL, Raisonnement OWL et Qualité qSKOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 1. Validation SHACL (pySHACL -> graph/rapport_pyshacl.txt)
pyshacl -s graph/shapes_g4.ttl -e ontology/eliora_g4.ttl -m -i rdfs graph/graphe_g4.ttl

# 2. Contrôle qSKOS, alignements et couverture -> thesaurus/rapport_qskos.md
python3 scripts/analyze_thesaurus_qskos.py

# 3. Génération de la documentation HTML de l'ontologie (pyLODE -> ontology/doc/index.html)
pylode ontology/eliora_g4.ttl -o ontology/doc/index.html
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

L'organisation du dépôt est strictement conforme au cahier des charges (`docs/SUJET_Mini-projet_M2-ILSII.pdf`) :

```text
eliora_project_g4/
├── CHECKSUMS.sha256                 # Empreintes SHA256 de l'ensemble des livrables
├── MANIFEST_LIVRABLES.csv           # Matrice d'avancement et traçabilité des livrables
├── README.md                        # Mode d'emploi, licence, ressources réutilisées
├── docker-compose.yml               # Définition des services Fuseki, Skosmos et VocBench
├── requirements.txt                 # Dépendances Python (rdflib, pyshacl, pylode, owlrl, etc.)
│
├── data/                            # Corpus nettoyé (anonymisé) & tables de correspondance
│   ├── publications_g4_nettoyees_anonymisees.csv # 1 835 notices (auteurs pseudonymisés)
│   ├── mots_cles_publications_g4.csv             # 7 380 associations publication-mot-clé
│   ├── top_100_mots_cles_g4.csv                  # 100 concepts scientifiques les plus fréquents
│   ├── statistiques_disciplines_g4.csv           # Répartition par discipline du corpus G4
│   ├── bilan_qualite_g4.csv                      # Bilan qualité et anomalies sources
│   ├── questions_competence_g4.csv               # Liste des 10 questions de compétence
│   ├── correspondance_disciplines_g4_validee.csv # 10 disciplines G4 validées
│   ├── discipline_progres_to_oecd_ford.csv       # Mapping complet 45 thématiques -> OECD FORD
│   ├── comparaison_vocabulaires_g4.csv           # Tableau comparatif de 10 vocabulaires
│   ├── ANALYSE_INITIALE.md & AUDIT_REPRISE_G4.md # Rapports d'exploration et d'audit
│   ├── discipline_mapping/                       # Extraction source ProGRES des 45 thématiques
│   └── raw/                                      # Emplacement local réservé au CSV brut privé
│
├── ontology/                        # Ontologie OWL, modules extraits & documentation
│   ├── eliora_g4.ttl                # Ontologie applicative OWL 2 (owl:imports + ajouts)
│   ├── DIAGRAMME_ONTOLOGIE.md       # Diagramme Mermaid et dictionnaire des propriétés
│   ├── README_REUTILISATIONS_ET_AJOUTS.md # Justification ressources (L2) & réutilisations (L3)
│   ├── modules/chebi_qudt_g4_module.ttl   # Module extrait ChEBI & QUDT (méthode MIREOT)
│   └── doc/index.html               # Documentation HTML générée via pyLODE
│
├── thesaurus/                       # Export SKOS, alignements & rapport qSKOS
│   ├── thesaurus_g4.ttl             # Thésaurus SKOS bilingue + métadonnées DCAT
│   ├── alignements_g4.csv           # Alignements du Top 100 (URIs et relations SKOS)
│   ├── tableau_couverture_g4.csv    # Taux de couverture par ressource, langue et relation
│   ├── test_couverture_35_termes.csv # Test empirique sur 35 termes pivots
│   ├── analyse_mots_cles_non_couverts.md # Analyse des 65 termes non couverts
│   └── rapport_qskos.md             # Rapport de contrôle qualité SKOS (qSKOS)
│
├── graph/                           # Données RDF, requêtes SPARQL, résultats & SHACL
│   ├── graphe_g4.ttl                # Graphe de connaissances unifié (57k+ triplets RDF)
│   ├── sparql/qc01_*.rq .. qc10_*.rq # 10 requêtes SPARQL (dont 2 hiérarchiques)
│   ├── resultats_sparql/            # Résultats CSV/JSON des 10 questions de compétence
│   ├── shapes_g4.ttl                # Contraintes structurelles SHACL
│   ├── rapport_pyshacl.txt          # Rapport d'exécution pySHACL (Conforms: True)
│   ├── RAPPORT_QUALITE_FAIR.md      # Évaluation FAIR (92 %) et qualité globale
│   └── jsonld/                      # 5 notices exemplaires en JSON-LD (Schema.org)
│
├── paper/                           # Article et support de soutenance
│   ├── article_scientifique_eliora_g4.md # Article académique format LNCS/CEUR (6-8 pages)
│   └── slides_presentation_eliora_g4.md  # Support de soutenance 15 min & script de démo
│
├── docker/                          # Dockerfiles Fuseki, Skosmos, VocBench
├── docs/                            # Cahier des charges PDF & consignes
├── notebooks/                       # Notebook Python d'exploration du corpus (validé)
└── scripts/                         # Scripts Python/Bash reproductibles
```

---

## 7. Licence, Ressources Réutilisées et Déontologie

### Licence du projet
Les livrables produits par le groupe ÉLIORA-G4 (ontologie `eliora_g4.ttl`, thésaurus `thesaurus_g4.ttl`, graphe RDF, scripts et documentation) sont publiés sous licence **Creative Commons Attribution 4.0 International (CC BY 4.0)** (`https://creativecommons.org/licenses/by/4.0/`).

### Liste des ressources externes réutilisées et leurs licences

| Ressource / Vocabulaire | Rôle dans ÉLIORA-G4 | Licence |
|---|---|---|
| **W3C RDF / RDFS / OWL 2 / SKOS / SHACL / DCAT** | Langages de modélisation, thésaurus, validation et catalogue | W3C Software and Document License |
| **Dublin Core Terms (`dcterms`)** | Métadonnées bibliographiques générales (titre, date, sujet, langue) | CC BY 4.0 |
| **FOAF (`foaf`)** & **W3C ORG (`org`)** | Modélisation des personnes (pseudonymisées) et organisations/laboratoires | W3C / CC BY 1.0 |
| **PROV-O (`prov`)** | Traçabilité de provenance et d'extraction | W3C Software and Document License |
| **BIBO** & **FaBiO (SPAR)** | Typologie des articles scientifiques et identifiants bibliographiques | CC BY 4.0 / CC0 |
| **Schema.org** | Balisage JSON-LD des 5 publications pour l'indexation web | CC BY-SA 3.0 |
| **OECD FORD** | Classification internationale pivot des 45 thématiques ProGRES | Usage libre OCDE (citation requise) |
| **MSC 2020** (AMS / zbMATH Open) | Alignement des concepts mathématiques | CC BY-NC-SA 4.0 |
| **ACM CCS 2012** | Alignement des concepts informatiques et IA | Usage académique ouvert ACM |
| **PhySH** (APS) | Alignement des concepts de physique | CC0 1.0 Universal (Domaine public) |
| **ChEBI** (EMBL-EBI) | Alignement des entités chimiques (module extrait) | CC BY 4.0 |
| **IUPAC Gold Book** | Alignement terminologique en chimie | CC BY-SA 4.0 |
| **QUDT** | Alignement des grandeurs physiques (module extrait) | CC BY 4.0 |
| **GeoNames** | Alignement des entités spatiales (Burkina Faso) | CC BY 4.0 |
| **CGI / GeoSciML** | Alignement géoscientifique (*laterite*) | CC BY 4.0 (IUGS) |
| **UNESCO Thesaurus** | Repli multilingue français/anglais | CC BY-SA 3.0 IGO |
| **IEEE Thesaurus** | Alignements ponctuels en génie électrique / télécoms | Propriétaire IEEE (citation sans redistribution complète) |

### Déontologie et reproductibilité
1. **Protection de la vie privée des enseignants-chercheurs :**  
   Aucun nom d'auteur, matricule ou donnée identifiante n'est publié. Les auteurs sont représentés sous des pseudonymes opaques (`eg4aut:<ID>`).
2. **Intégrité des données scientifiques :**  
   Les anomalies de catalogage (ex. article prospectif daté de 2045, titres répétés pour des publications distinctes) sont conservées et documentées sans falsification.
