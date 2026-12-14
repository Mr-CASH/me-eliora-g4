# Choix des Ressources, Réutilisations Ontologiques et Ajouts Justifiés — ÉLIORA-G4

**Livrables couverts :** Livrable 2 (Tableau comparatif et justification des ressources) & Livrable 3 (Liste des réutilisations, modules extraits et ajouts dans `ontology/eliora_g4.ttl`).

---

## Partie 1 — Justification du Choix des Ressources Internationales (Livrable 2)

L'inventaire détaillé de 10 vocabulaires et ontologies candidats est consigné dans [`data/comparaison_vocabulaires_g4.csv`](../data/comparaison_vocabulaires_g4.csv), accompagné d'un test empirique sur 35 termes pivots du Top 100 dans [`thesaurus/test_couverture_35_termes.csv`](../thesaurus/test_couverture_35_termes.csv).

### Critères de sélection
Conformément au cahier des charges, chaque ressource a été évaluée selon : (1) la couverture du domaine G4 (Sciences exactes et ingénierie), (2) la disponibilité linguistique (anglais et français), (3) le caractère ouvert de la licence (CC BY, CC0, usage académique ouvert), (4) le format sémantique exploitable (SKOS/OWL/RDF) et (5) la fraîcheur de maintenance et la disponibilité d'API/SPARQL.

### Ressources principales retenues
1. **OECD Fields of Research and Development (FORD) :** Retenue comme pivot transversal pour aligner les 45 thématiques ProGRES. Couverture complète des branches *1. Natural Sciences* et *2. Engineering and Technology*, structure hiérarchique stable et standard statistique international.
2. **MSC 2020 (Mathematics Subject Classification — AMS / zbMATH Open) :** Retenue pour les mathématiques et statistiques (26,16 % du corpus G4). Licence CC BY-NC-SA 4.0, couverture extrêmement fine des équations aux dérivées partielles (`35D30`, `35L65`), espaces de Sobolev (`46E35`) et théorie de Lyapunov (`34D20`). Limite : couverture quasi exclusivement anglophone.
3. **ACM Computing Classification System 2012 (ACM CCS) :** Retenue pour l'informatique (15,48 % du corpus). Format SKOS/RDF officiel, hiérarchie sur 6 niveaux couvrant l'IA, le *deep learning* (`10010257`) et la cybersécurité (`10002978`).
4. **PhySH (Physics Subject Headings — APS) :** Retenue pour la physique (29,32 % du corpus). Licence CC0 1.0 (domaine public), mise à jour continue, API REST publique et modèle à facettes (*Plasma physics*, *Natural convection*, *Solar cells*).
5. **ChEBI & IUPAC Gold Book :** Retenus pour la chimie (14,28 % du corpus). ChEBI (CC BY 4.0, OBO Foundry) modélise les entités chimiques (`CHEBI:47916` flavonoïdes, `CHEBI:24513` métaux lourds) tandis que l'IUPAC Gold Book (CC BY-SA 4.0) couvre la terminologie des procédés (*adsorption*, *crystal structure*).
6. **Ressources transversales (QUDT, GeoNames, UNESCO Thesaurus, CGI GeoSciML) :**
   - **QUDT (CC BY 4.0)** pour distinguer les grandeurs physiques (*Temperature*, *Energy*, *Efficiency*) des concepts thématiques ;
   - **GeoNames (CC BY 4.0)** pour les entités géographiques sahéliennes (*Burkina Faso* `2361809`) ;
   - **CGI / GeoSciML (CC BY 4.0)** pour les géomatériaux locaux (*laterite*) ;
   - **UNESCO Thesaurus (CC BY-SA 3.0 IGO)** en ressource de repli bilingue FR/EN (*solar energy*, *groundwater*, *pollution*).

### Ressources écartées ou cantonnées à un rôle secondaire
- **IEEE Thesaurus :** Pertinent pour le génie électrique (0,65 % du corpus), mais soumis à une licence propriétaire restreignant la redistribution complète sans accréditation ; utilisé uniquement pour des alignements ponctuels documentés (*OFDM*, *5G-NR*, *circuit breaker*).

---

## Partie 2 — Ontologie d'Application : Réutilisations, Modules et Ajouts (Livrable 3)

L'ontologie [`ontology/eliora_g4.ttl`](eliora_g4.ttl) adopte le principe de réutilisation maximale via `owl:imports` et sous-typage (`rdfs:subClassOf`, `rdfs:subPropertyOf`).

### 2.1 Ontologies légères importées (`owl:imports`)
- **SKOS (`http://www.w3.org/2004/02/skos/core`)** : structuration des schémas de concepts, hiérarchies et alignements.
- **Dublin Core Terms (`http://purl.org/dc/terms/`)** : titre, date, créateur, sujet, couverture spatiale, langue.
- **FOAF (`http://xmlns.com/foaf/0.1/`)** : modélisation des personnes (auteurs pseudonymisés) et organisations.
- **W3C ORG (`http://www.w3.org/ns/org#`)** : structures académiques (institutions, laboratoires, unités).
- **PROV-O (`http://www.w3.org/ns/prov-o#`)** : traçabilité des agents et des opérations d'extraction.
- **FaBiO (`http://purl.org/spar/fabio`)** & **BIBO (`http://purl.org/ontology/bibo/`)** : typologie des articles scientifiques et identifiants bibliographiques (DOI, revue).

### 2.2 Modules extraits (`ontology/modules/`)
Plutôt que d'importer intégralement ChEBI (> 180 000 classes) ou l'ensemble des schémas QUDT, un module ciblé selon l'approche MIREOT / ROBOT (`ontology/modules/chebi_qudt_g4_module.ttl`) a été extrait pour ne conserver que les classes et grandeurs effectivement mobilisées par le corpus G4.

### 2.3 Classes et propriétés propres ajoutées (`eliora:`) et justifications

| Terme créé (`eliora:`) | Type | Classe / Propriété parente | Justification de l'ajout |
|---|---|---|---|
| `eliora:Publication` | Class | `bibo:AcademicArticle`, `fabio:ResearchPaper`, `schema:ScholarlyArticle` | Représente spécifiquement une notice validée du dépôt institutionnel ProGRES UJKZ. |
| `eliora:Author` | Class | `foaf:Person`, `prov:Agent` | Matérialise la contrainte déontologique stricte d'auteur **pseudonymisé** (aucune donnée nominative). |
| `eliora:Institution`, `eliora:Laboratory` | Class | `org:FormalOrganization`, `org:OrganizationalUnit` | Modélise la hiérarchie UFR / laboratoires de recherche de l'UJKZ. |
| `eliora:Discipline`, `eliora:Topic` | Class | `skos:Concept` | Distingue explicitement les 10 disciplines institutionnelles (OECD FORD) des 4 645 mots-clés scientifiques. |
| `eliora:SpatialEntity`, `eliora:PhysicalQuantity`, `eliora:Language` | Class | `dcterms:Location`, `qudt:QuantityKind`, `dcterms:LinguisticSystem` | Permet de typer les terrains d'étude, grandeurs physiques et langues (français/anglais) demandés par le cahier des charges. |
| `eliora:progresId`, `eliora:anonymizedId`, `eliora:progresRecordUrl` | DatatypeProperty | `dcterms:identifier` | Propriétés fonctionnelles propres à l'architecture interne du portail ProGRES (absentes des vocabulaires externes). |
| `eliora:hasDiscipline`, `eliora:hasKeyword`, `eliora:mappedToFord` | ObjectProperty | `dcterms:subject`, `skos:mappingRelation` | Spécialisent `dcterms:subject` pour distinguer dans les requêtes SPARQL la discipline ProGRES des mots-clés libres/normalisés. |
