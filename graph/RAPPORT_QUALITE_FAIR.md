# Rapport d'Évaluation de la Qualité Sémantique et des Principes FAIR — ÉLIORA G4

**Date :** 11 novembre 2026  
**Auteur :** Membres du groupe 4 du projet ÉLIORA  
**Projet :** Vocabulaires et ontologies FAIR sur la base de ProGRES (Université Joseph Ki-Zerbo)

---

## 1. Synthèse de l'évaluation FAIR

L'évaluation des principes FAIR (Findable, Accessible, Interoperable, Reusable) appliquée au corpus et aux artefacts sémantiques produits pour le Groupe 4 (Sciences exactes et ingénierie) montre une mise en conformité substantielle par rapport à l'état initial des données ProGRES :

| Principe FAIR | Score estimé | Statut | Points forts et réalisations |
|---|:---:|:---:|---|
| **F — Facile à trouver (Findable)** | **92 %** | ✅ Validé | URIs pérennes `https://data.ujkz.bf/eliora/`, DOI conservés, métadonnées structurées DCAT/Schema.org, identifiants ProGRES uniques. |
| **A — Accessible** | **90 %** | ✅ Validé | Protocole HTTP/SPARQL standard ouvert (Apache Jena Fuseki), interface web de thésaurus (Skosmos), exports Turtle et JSON-LD publics. |
| **I — Interopérable** | **95 %** | ✅ Validé | Réutilisation stricte de standards W3C (RDF, OWL, SKOS), vocabulaires reconnus (DCTERMS, BIBO, FOAF, QUDT) et alignements sémantiques (OECD FORD, MSC2020, ACM CCS, PhySH, ChEBI, GeoNames). |
| **R — Réutilisable** | **88 %** | ✅ Validé | Licence CC BY 4.0 explicite, traçabilité PROV-O, documentation technique, shapes SHACL garantissant l'intégrité et anonymisation stricte des auteurs. |

---

## 2. Analyse détaillée critère par critère

### 2.1 Facile à trouver (Findable)
- **F1 (Identifiant unique et pérenne) :** Chaque publication reçoit une URI institutionnelle unique stable (`eg4pub:{id_progres}`). Les DOI éditeurs sont conservés sous `eliora:articleDoi` et `bibo:doi`.
- **F2 (Métadonnées riches) :** Description complète intégrant titre, année, revue/volume, résumé textuel, discipline, mots-clés, couverture spatiale et auteurs pseudonymisés.
- **F3 (Lien métadonnées-identifiant) :** Le jeu de données global est identifié par `<https://data.ujkz.bf/eliora/g4>` avec déclaration `rdfs:isDefinedBy`.
- **F4 (Indexation) :** Graphe interrogeable via SPARQL et thésaurus consultable via Skosmos.

### 2.2 Accessible (Accessible)
- **A1.1 (Protocole ouvert) :** SPARQL 1.1 sur HTTP (port 3030), JSON-LD accessible via HTTP standard.
- **A1.2 (Authentification si nécessaire) :** Accès public en lecture pour la recherche et la consultation.
- **A2 (Persistance des métadonnées) :** Métadonnées DCAT et JSON-LD hébergées indépendamment des serveurs d'accès aux fichiers PDF sources.

### 2.3 Interopérable (Interoperable)
- **I1 (Langage formel et partagé) :** Syntaxe Turtle (W3C), modélisation OWL 2 et SKOS standard.
- **I2 (Vocabulaires FAIR) :**
  - Dublin Core Terms (`dcterms`) pour les attributs généraux.
  - Bibliographic Ontology (`bibo`) et FaBiO pour la typologie des articles.
  - SKOS (`skos`) pour la taxonomie des disciplines et le réseau conceptuel des mots-clés.
  - FOAF (`foaf`) et W3C ORG (`org`) pour les agents et structures.
  - QUDT (`qudt`) pour les grandeurs physiques et dimensions.
  - Schema.org (`schema`) pour le balisage web et SEO académique.
- **I3 (Liens qualifiés vers d'autres données) :**
  - 10 disciplines reliées formellement à OECD FORD (codes 1.1, 1.2, 1.3, 1.4, 1.5, 2.1, 2.2, 2.5).
  - 35 concepts clés testés et alignés avec précision via `skos:exactMatch`, `skos:closeMatch`, `skos:broadMatch` vers MSC2020, ACM CCS 2012, PhySH, ChEBI, IUPAC Gold Book, GeoNames.

### 2.4 Réutilisable (Reusable)
- **R1.1 (Licence claire) :** Attribution CC BY 4.0 attachée à l'ontologie, au thésaurus et au jeu de données RDF.
- **R1.2 (Provenance) :** Dates d'extraction (9-10 novembre 2026), validation explicite par les membres (11 novembre 2026), URL source ProGRES d'origine.
- **R1.3 (Conformité aux standards de la communauté) :** Respect des recommandations W3C Linked Data et des profils d'application bibliographiques.

---

## 3. Contrôle de Qualité du Thésaurus SKOS et Validation SHACL

Les contrôles exécutés par programme sur [`thesaurus/thesaurus_g4.ttl`](../thesaurus/thesaurus_g4.ttl), [`ontology/eliora_g4.ttl`](../ontology/eliora_g4.ttl) et [`graph/graphe_g4.ttl`](graphe_g4.ttl) confirment :
- **Validation pySHACL (`graph/shapes_g4.ttl`) :** **`Conforms: True`** (0 violation sur l'ensemble des 1 835 publications, 207 auteurs anonymisés, 10 disciplines et 4 645 concepts ; cf. [`graph/rapport_pyshacl.txt`](rapport_pyshacl.txt)).
- **Raisonnement OWL 2 RL (`owlrl`) :** **0 incohérence logique** (`owl:Nothing = 0`) après expansion déductive sur `ontology/eliora_g4.ttl` (608 triplets inférés).
- **Contrôle qSKOS (`thesaurus/rapport_qskos.md`) :** **110 concepts**, **0 orphelin**, **0 cycle hiérarchique**, **0 libellé préférentiel en double** dans une même langue.

| Contrôle qualité | Statut | Commentaire |
|---|:---:|---|
| **Cycles hiérarchiques (`skos:broader` transitif)** | ✅ Aucun cycle | La taxonomie arborescente (AI -> ML -> Deep Learning) est acyclique et orientée. |
| **Concepts orphelins (sans scheme ni relations)** | ✅ Aucun orphelin | 100 % des concepts sont attachés à `elthes:DisciplineScheme` ou `elthes:TopicScheme`. |
| **Libellés préférentiels multiples dans la même langue** | ✅ Conforme | Chaque concept a exactement un `skos:prefLabel` par langue (`@fr` ou `@en`). |
| **Confusion concept / relation d'alignement** | ✅ Conforme | Séparation nette entre taxonomie locale et liens d'alignement vers les autorités tierces (`exactMatch`, `closeMatch`, `broadMatch`). |
| **Cohérence des concepts racine (`topConcept`)** | ✅ Conforme | Les 10 disciplines G4 sont formellement déclarées comme `skos:hasTopConcept`. |

---

## 4. Plan d'Amélioration Continu

1. **Extension du périmètre d'alignement manuel :** Élargir l'alignement vérifié par URI des 35 premiers concepts aux 100 termes complets du top 100, puis aux 200 mots-clés les plus fréquents.
2. **Enrichissement des affiliations :** Extraire les laboratoires et départements lorsque ProGRES les mettra à disposition de manière structurée.

