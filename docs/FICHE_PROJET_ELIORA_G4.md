# FICHE DE PROJET — ÉLIORA / G4

**Projet :** Vocabulaires et ontologies FAIR sur la base de ProGRES  
**Établissement :** Université Joseph Ki-Zerbo — Master 2, S3, ILSII  
**Périmètre :** Groupe G4 — Sciences exactes et ingénierie  
**Responsable opérationnel :** porteur du projet, travail individuel  
**Version de la fiche :** 1.0 — 11 novembre 2026  
**Usage :** document de passation à fournir à un agent de code avec les livrables du projet.

> **Règle de lecture :** cette fiche sépare les travaux confirmés, les livrables amorcés et les éléments encore à produire. Un fichier existant n'est pas considéré comme validé simplement parce qu'il porte un nom proche du projet.

## 1. Résumé exécutif

ÉLIORA vise à améliorer l'interopérabilité et la découvrabilité des publications du dépôt institutionnel ProGRES de l'Université Joseph Ki-Zerbo. Le projet consiste à analyser un corpus bibliographique, identifier les vocabulaires et ontologies scientifiques existants qui décrivent ses disciplines et mots-clés, construire une ontologie applicative et un thésaurus SKOS, aligner les termes locaux sur des références externes, puis transformer les métadonnées en graphe RDF interrogeable et contrôlé.

Le travail confié au groupe G4 porte sur les **sciences exactes et l'ingénierie** : mathématiques, informatique, physique, chimie, sciences de la Terre, génie civil et génie électrique/électronique. Une tâche transversale supplémentaire concerne la restructuration des **45 thématiques ProGRES** en correspondance avec la classification OECD Fields of Research and Development (FORD).

La question scientifique directrice est : **dans quelle mesure les vocabulaires et ontologies internationaux couvrent-ils la production scientifique d'une université sahélienne, et comment cette couverture varie-t-elle selon les domaines et les langues ?**

Le résultat attendu n'est pas seulement un fichier RDF. Il faut une chaîne reproductible et documentée : données nettoyées → inventaire des ressources → ontologie OWL et thésaurus SKOS → alignements sémantiques → graphe RDF → requêtes SPARQL → validations SHACL/FAIR → publication du vocabulaire et documentation → article scientifique et démonstration.

## 2. Contexte, périmètre et contraintes

### 2.1 Périmètre G4

Les sept libellés de discipline effectivement observés dans le corpus sont :

- Sciences physiques ;
- Mathématiques ;
- Informatique et sciences de l'information ;
- Chimie ;
- Sciences de la Terre ;
- Génie civil ;
- Génie électrique, électroniques.

Les libellés sources doivent être conservés. Leur normalisation vers les concepts OECD FORD doit se faire dans une table de correspondance séparée, avec code, libellé français et anglais, URI, relation, justification et statut de validation. Ne pas remplacer silencieusement « Sciences physiques » par « Physique », ni fusionner des libellés proches sans décision documentée.

### 2.2 Mission transversale des 45 thématiques

Le fichier `data/discipline_mapping/progres_thematiques_home_2026-11-09(1).csv` du dépôt de passation contient 45 lignes. Les données ont été extraites les 9 et 10 novembre 2026 depuis la rubrique thématique de ProGRES. C'est la version de travail la plus récente fournie ; elle remplace l'extraction antérieure à 43 lignes.

Les affectations G4 de ce fichier restent **provisoires** : six thématiques sont confirmées par les libellés du corpus fourni ; « Sciences physiques » est à confirmer dans le mapping ; « Science des matériaux » et « Statistiques et Probabilités » sont candidates G4 à confirmer avec l'enseignant ; « Materials Science » doit être examiné comme doublon ou traduction possible de « Science des matériaux » ; « Autres » et « Biomécanique du geste » sont à examiner. Les 33 autres entrées sont provisoirement considérées hors périmètre G4. Ces statuts ne constituent pas encore le mapping OECD FORD.

**Ne pas supposer que les 45 lignes sont déjà alignées à OECD FORD.** La liste de 45 est disponible ; le tableau de correspondance OECD FORD complet reste à construire et justifier.

### 2.3 Organisation individuelle

Le projet était initialement organisé en plusieurs semaines et en groupe. Le porteur doit désormais réaliser l'ensemble du travail seul, avec l'appui d'un agent de code. Les répartitions de rôles entre quatre étudiants ne s'appliquent donc plus. L'agent peut assister la recherche, l'implémentation, les tests et la documentation, mais ne doit pas être présenté comme un second annotateur humain pour calculer un accord inter-annotateurs.

Le calendrier accéléré de deux jours évoqué précédemment est une contrainte de travail, pas une garantie que chaque exigence scientifique pourra être satisfaite avec le même niveau de preuve. En particulier, l'annotation indépendante de 200 mots-clés par deux étudiants et le calcul du Kappa de Cohen exigent un second évaluateur humain. Si ce second évaluateur n'est pas disponible, documenter explicitement l'écart méthodologique et ne pas prétendre avoir calculé un Kappa inter-annotateurs valide.

## 3. Données disponibles et état du corpus

### 3.1 Corpus G4

L'inspection initiale du CSV source `publications_groupe4.csv` a relevé :

| Indicateur | Valeur constatée |
|---|---:|
| Publications | 1 835 |
| Colonnes source | 15 |
| Identifiants ProGRES distincts | 1 835 |
| Libellés de discipline distincts | 7 |
| Associations publication–mot-clé après nettoyage | 7 380 |
| Mots-clés distincts après normalisation | 4 645 |

Répartition des publications par libellé source :

| Discipline ProGRES | Publications | Part |
|---|---:|---:|
| Sciences physiques | 538 | 29,32 % |
| Mathématiques | 480 | 26,16 % |
| Informatique et sciences de l'information | 284 | 15,48 % |
| Chimie | 262 | 14,28 % |
| Sciences de la Terre | 218 | 11,88 % |
| Génie civil | 41 | 2,23 % |
| Génie électrique, électroniques | 12 | 0,65 % |

### 3.2 Anomalies et précautions de qualité

Les contrôles initiaux ont signalé 768 DOI manquants, 495 liens d'article manquants, 162 publications sans identifiant auteur anonymisé et 194 publications sans mot-clé exploitable après élimination des marqueurs de navigation ou chaînes de remplacement. En outre, 150 lignes participent à des groupes de titres répétés et une année atypique (`2045`) a été repérée.

Ces signaux doivent être conservés dans le bilan qualité. Ne pas supprimer automatiquement les doublons de titre ; comparer les identifiants ProGRES et les fiches sources. Ne pas corriger une année sans preuve. Ne pas inventer DOI, auteurs, mots-clés ou URL manquants.

### 3.3 Top 100 et pré-alignement

Le porteur a exécuté et validé le notebook d'exploration et a transmis un top 100 des mots-clés avec fréquence et nombre de publications. Le classeur `outputs/ELIORA_G4_pre_alignement_top100_vocabularies.xlsx` conserve les 100 termes, des familles thématiques, des vocabulaires candidats, des réserves et des sources. C'est un **pré-alignement documentaire**, pas une table de correspondances URI certifiées.

Les mots-clés dominants comprennent notamment `Burkina faso` (72), `entropy solution` (40), `temperature` (31), `weak solution` (26), `variable exponent` (22), `adsorption` (19), `deep learning` (19), `conversion efficiency` (18), `stability` (18), `simulation` (18), `machine learning` (17) et `numerical simulations` (17). La liste complète est fournie dans `outputs/top_100_mots_cles_g4.csv` et dans le classeur de pré-alignement.

Un mot-clé peut désigner un sujet, une entité géographique, une grandeur physique, une méthode ou une substance. Il ne faut donc pas traiter tous les termes comme des concepts de thésaurus de même nature. Par exemple, GeoNames convient à un nom de lieu, QUDT à une grandeur ou une unité, ChEBI à des entités chimiques, et une classification comme MSC2020 à un domaine mathématique.

## 4. Livrables déjà disponibles

Les fichiers ci-dessous sont inclus dans le kit de passation. Les chemins sont relatifs à la racine du dépôt.

| Livrable / fichier | État | Utilisation et réserve |
|---|---|---|
| `notebooks/01_exploration_analyse_corpus_G4.ipynb` | Exécuté et validé par le porteur ; copie disponible à contrôler | Le notebook sauvegardé dans la bibliothèque est la version source et ne conserve pas les sorties d'exécution. Joindre la copie exécutée du porteur si une preuve d'exécution doit être archivée. |
| `outputs/publications_g4_nettoyees_anonymisees.csv` | Disponible | Export nettoyé et anonymisé ; base de travail des étapes suivantes. |
| `outputs/mots_cles_publications_g4.csv` | Disponible | Associations publication–mot-clé issues du nettoyage. |
| `outputs/top_100_mots_cles_g4.csv` | Disponible | Top 100 calculé à partir du corpus. |
| `outputs/statistiques_disciplines_g4.csv` | Disponible | Statistiques initiales par discipline du corpus G4. |
| `outputs/bilan_qualite_g4.csv` | Disponible | Indicateurs et anomalies du corpus. |
| `outputs/questions_competence_g4.csv` | Disponible | Dix questions de compétence initiales, à réviser après modélisation. |
| `outputs/correspondance_disciplines_g4_a_completer.csv` | Squelette disponible | Ne contient que les sept libellés du corpus ; cellules OECD FORD encore vides. |
| `data/discipline_mapping/progres_thematiques_home_2026-11-09(1).csv` | Disponible, version 45 lignes | Fichier à utiliser comme référence de travail ; remplace l'ancien extrait à 43 lignes. |
| `outputs/ELIORA_G4_pre_alignement_top100_vocabularies.xlsx` | Disponible | Quatre feuilles : synthèse, 100 mots-clés, ressources candidates, 45 thématiques. Pré-alignement à vérifier et compléter par URI. |
| `docker-compose.yml` et `docker/` | Configuration préparée, non validée à l'exécution | Fuseki et Skosmos configurés ; VocBench optionnel et paquet logiciel non inclus. Tester sur le poste local. |
| `scripts/scrape_progres_thematiques.py` | Disponible | Script d'extraction initial ; ne pas écraser le CSV de 45 lignes sans comparer les résultats. |
| `README.md`, `requirements.txt`, `.env.example` | Disponibles | Documentation et environnement de départ à actualiser au fil des travaux. |

### 4.1 Fichiers à ne pas prendre pour des livrables G4 validés

Des fichiers nommés `schema_progres.rdfs.ttl` et `publications_progres.rdf.ttl` existent dans la bibliothèque générale, mais leur provenance et leur périmètre G4 ne sont pas établis. Le graphe consulté contient des noms d'auteurs réels et des publications d'autres disciplines. Ils sont volontairement exclus du kit de passation. Ne pas les réutiliser ni les publier sans audit complet, anonymisation, vérification du corpus et validation de leur provenance.

### 4.2 Confidentialité

Le CSV source brut comporte des colonnes de noms d'auteurs. Il n'est pas inclus dans le kit de passation distribué. Les données destinées au graphe, au dépôt Git et à la publication doivent utiliser uniquement les identifiants anonymisés disponibles, sans noms réels ni table de correspondance permettant de réidentifier les personnes. Les identifiants anonymisés ne doivent pas être enrichis avec des données personnelles externes.

## 5. Référentiels candidats identifiés

La sélection finale de 2 à 4 ressources reste à effectuer. La shortlist la plus utile pour lancer les tests est :

| Ressource | Domaine principal | Traitement attendu |
|---|---|---|
| MSC2020 | Mathématiques | Classification hiérarchique ; choisir la branche la plus précise, pas d'équivalence lexicale automatique. |
| ACM CCS 2012 | Informatique | Classification hiérarchique de l'informatique, IA, sécurité, réseaux, systèmes et logiciels. |
| PhySH | Physique | Classification de sujets de physique et facettes disciplinaires. |
| IEEE Thesaurus / Taxonomy | Génie électrique, électronique, télécommunications | Vérifier l'accès, l'export, les licences et les URI disponibles avant sélection. |

Ressources spécialisées à tester en fonction des termes : CGI/GeoSciML (géosciences), IUPAC Gold Book (terminologie chimique), ChEBI (entités chimiques), MatOnto (matériaux), GCMD Science Keywords (domaines scientifiques et observation de la Terre), ENVO (environnement), AGROVOC (agriculture et biomasse), QUDT (grandeurs et unités), GeoNames et UN M49 (lieux/régions), STATO (méthodes statistiques), UNESCO Thesaurus (repli multilingue), IEC Electropedia (électrotechnique) et CSO (domaines de recherche informatique). DOID/CIDO sont hors cœur G4 et ne doivent être utilisés que pour des termes biomédicaux effectivement présents dans le corpus.

Pour chaque ressource finalement retenue, documenter : portée, éditeur, version/date de mise à jour, langues, licence, format (SKOS, OWL, autre), URL officielle, URI de concept, endpoint SPARQL ou API, mécanisme de téléchargement et restrictions d'utilisation. La présence d'un libellé identique n'est pas une preuve d'équivalence.

## 6. Attentes et livrables finaux

| N° | Attente | Livrables attendus |
|---|---|---|
| 1 | Explorer, nettoyer et décrire le corpus | CSV nettoyé ; table publication–mot-clé ; statistiques ; top 100 ; bilan qualité ; 8 à 10 questions de compétence. |
| 2 | Comparer et sélectionner les ressources externes | Tableau comparatif (portée, langues, licence, format, mise à jour, API/URI) ; test de couverture sur au moins 30 termes ; justification de 2 à 4 ressources principales. |
| 3 | Concevoir l'ontologie applicative | Fichier OWL ; diagramme de classes ; liste des vocabulaires réutilisés et des éventuelles extensions `progres:` ; résultats du raisonneur Protégé (HermiT ou Pellet). |
| 4 | Construire le thésaurus et la structure des disciplines | Thésaurus SKOS Turtle ; libellés préférés et alternatifs français/anglais lorsque disponibles ; hiérarchie `skos:broader`/`skos:narrower` ; table des 45 thématiques vers OECD FORD, justifiée et validée. |
| 5 | Aligner les mots-clés aux ressources | Table des alignements avec URI et relation SKOS ; échantillon d'au moins 200 mots-clés annotés indépendamment par deux humains si possible ; Kappa de Cohen ; couverture par ressource, langue et type de relation ; analyse des termes non couverts. |
| 6 | Générer et interroger le graphe | Données RDF (Turtle ou autre syntaxe documentée) ; chargement Fuseki/GraphDB ; requêtes SPARQL et résultats ; au moins deux requêtes exploitant la hiérarchie externe. |
| 7 | Contrôler la qualité et les principes FAIR | Shapes SHACL ; rapports pySHACL ; contrôles qSKOS/Skosify ; rapport FOOPS!/F-UJI ou outil retenu ; score/diagnostic FAIR et plan d'amélioration. |
| 8 | Publier et documenter | Métadonnées DCAT, licence, version, créateurs et `dcterms:conformsTo` ; thésaurus consultable dans Skosmos ; documentation WIDOCO ou pyLODE ; JSON-LD de cinq publications avec schema.org. |
| 9 | Communiquer les résultats | Article scientifique de 6 à 8 pages au format LNCS/CEUR ; dépôt Git versionné ; présentation et démonstration de 15 minutes (Skosmos + SPARQL). |

## 7. Récapitulatif des neuf étapes : réalisé / restant

| Étape | Objet | État actuel | Travail restant prioritaire |
|---|---|---|---|
| 1 | Exploration et nettoyage du corpus | **Réalisée et validée par le porteur** ; exports présents. | Archiver la copie réellement exécutée du notebook si elle diffère de la source incluse ; figer les versions des CSV. |
| 2 | Inventaire des vocabulaires | **Amorcée** ; classeur de 20 ressources candidates et pré-alignement des 100 termes. | Vérifier les métadonnées/licences ; tester 30 termes par ressource ; choisir 2–4 ressources principales et justifier. |
| 3 | Ontologie applicative OWL | **À réaliser** ; aucun OWL G4 validé dans le kit. | Modéliser publication, auteur pseudonymisé, laboratoire, discipline, sujet, lieu et langue ; réutiliser les vocabulaires standards ; raisonner et documenter. |
| 4 | Thésaurus SKOS et disciplines | **Amorcée côté données** ; liste de 45 thématiques disponible, mais ni schéma SKOS final ni mapping FORD validé. | Construire le schéma complet 45→OECD FORD ; traiter les doublons/ambiguïtés ; produire le SKOS Turtle et les labels. |
| 5 | Alignement des mots-clés | **Pré-alignement seulement** ; 100 mots-clés associés à des ressources candidates. | Résoudre les URI officielles ; vérifier les définitions et hiérarchies ; valider humainement ; calculer couverture et éventuellement Kappa. |
| 6 | Graphe RDF et SPARQL | **À réaliser pour G4**. Les TTL non confirmés de la bibliothèque sont exclus. | Générer le graphe depuis les CSV anonymisés et alignements validés ; charger Fuseki ; tester les 8–10 questions. |
| 7 | SHACL et évaluation FAIR | **À réaliser**. | Définir contraintes, lancer pySHACL/qSKOS/FOOPS ou F-UJI et produire rapports. |
| 8 | Publication et documentation | **Infrastructure amorcée uniquement** ; Docker Compose préparé mais non lancé ; VocBench absent. | Tester les conteneurs ; choisir le namespace durable ; configurer Skosmos ; publier vocabulaire, docs et cinq JSON-LD. |
| 9 | Article, présentation et dépôt | **À réaliser**. | Rédiger les résultats mesurés, produire slides/démo, finaliser Git et README. |

## 8. Plan de reprise conseillé pour l'agent de code

### Phase A — Audit et verrouillage des données

1. Lire cette fiche et le `README.md` du dépôt.
2. Inspecter les fichiers et confirmer les colonnes, encodages, séparateurs, nombre de lignes et valeurs distinctes.
3. Confirmer que le CSV nettoyé contient 1 835 publications, 7 380 associations publication–mot-clé et 4 645 mots-clés distincts, ou expliquer tout écart.
4. Comparer le fichier des 45 thématiques avec l'ancienne extraction et utiliser uniquement le fichier de 45 lignes comme version courante.
5. Contrôler qu'aucun nom d'auteur réel ne se trouve dans les exports distribués.
6. Produire un manifeste des fichiers, versions, sommes de contrôle et commandes de reproduction.

### Phase B — Mapping des 45 disciplines et sélection des ressources

1. Créer `discipline_progres_to_oecd_ford.csv` pour les 45 lignes, avec au minimum : `thematique_progres`, `nombre_publications_affiche`, `oecd_ford_code`, `oecd_ford_label_fr`, `oecd_ford_label_en`, `oecd_ford_uri`, `relation`, `justification`, `source`, `statut_validation`, `validateur`.
2. Conserver les 45 libellés sources ; identifier séparément les doublons possibles et les lignes à examiner.
3. Consulter la classification OECD FORD officielle et documenter la version / date de consultation.
4. Construire la matrice de comparaison des ressources candidates ; effectuer le test de couverture demandé sur un échantillon de mots-clés ; décider et justifier les 2–4 ressources principales.
5. Ne pas forcer un mapping direct quand une ressource ne propose qu'un concept plus général ou un domaine plus large.

### Phase C — Ontologie OWL et thésaurus SKOS

1. Fixer un namespace institutionnel durable avant de créer les URI locales ; ne pas conserver `example.org` dans les livrables finaux.
2. Réutiliser en priorité DCTERMS, FaBiO/BIBO, FOAF, W3C ORG, SKOS, PROV-O, DCAT et les modèles pertinents ; créer des termes `progres:` seulement si aucun terme existant ne convient.
3. Définir les classes et propriétés minimales ; documenter domaines/ranges et cardinalités utiles.
4. Créer le schéma de concepts SKOS des disciplines et mots-clés, les libellés disponibles et la hiérarchie.
5. Distinguer concepts thématiques, personnes anonymisées, lieux, substances, grandeurs/unités et méthodes.
6. Valider OWL avec HermiT/Pellet et SKOS avec contrôles de cohérence.

### Phase D — Alignement, génération RDF et requêtes

1. Structurer l'alignement dans un CSV versionné ; chaque candidat doit inclure URI, libellé, langue, définition/extrait de source, version/date, licence, relation proposée, méthode et statut.
2. Utiliser `skos:exactMatch`, `skos:closeMatch`, `skos:broadMatch` et `skos:narrowMatch` uniquement après comparaison de portée sémantique.
3. Ne pas traiter les classifications disciplinaires, ontologies d'entités et vocabulaires d'unités comme s'ils avaient le même rôle.
4. Générer RDF de façon reproductible avec rdflib, RML ou OpenRefine ; conserver une URI stable par publication et par concept local.
5. N'exposer que les identifiants anonymisés d'auteurs ; ne jamais sérialiser les noms issus du CSV brut.
6. Écrire les requêtes SPARQL correspondant aux questions de compétence et fournir des résultats vérifiables.

### Phase E — Validation, publication et rédaction

1. Implémenter les SHACL shapes et exécuter pySHACL ; conserver les rapports de validation.
2. Exécuter qSKOS/Skosify sur les libellés, cycles, concepts orphelins et incohérences.
3. Évaluer les métadonnées et la FAIRness avec un outil adapté ; distinguer score automatique et interprétation.
4. Tester localement `docker compose up --build -d fuseki skosmos`, puis vérifier l'endpoint SPARQL et l'affichage Skosmos. Ne déclarer le déploiement fonctionnel qu'après test réel.
5. VocBench est optionnel tant que sa distribution officielle n'est pas installée dans `docker/vocbench/distribution/`.
6. Générer WIDOCO/pyLODE, les cinq JSON-LD, l'article et la présentation à partir des résultats effectivement obtenus.

## 9. Modèle de données cible et règles techniques

Le graphe doit au minimum relier chaque publication à son identifiant ProGRES, titre, année, type, DOI et/ou URL de fiche lorsqu'ils existent, discipline locale, concepts sujets et identifiants anonymisés d'auteurs lorsqu'ils sont disponibles. L'ontologie applicative doit prévoir les entités demandées par le sujet (publication, auteur, laboratoire, discipline, sujet, lieu, langue), même si certaines propriétés ne peuvent pas être renseignées pour tous les enregistrements faute de données sources.

Principes de conception :

- privilégier les vocabulaires standard avant toute extension locale ;
- conserver la provenance des données et des alignements avec PROV-O ;
- documenter version, licence, créateurs et conformité des jeux de données/vocabulaires avec DCAT et Dublin Core ;
- utiliser `schema.org` pour les sorties JSON-LD publiques demandées ;
- ne pas transformer automatiquement chaque mot-clé en classe OWL ; les sujets doivent généralement être représentés comme concepts SKOS ;
- garder les labels originaux, les formes normalisées et les traductions dans des champs séparés ;
- stocker les relations d'alignement avec la ressource externe et l'URI exacte ;
- ne jamais affirmer une couverture sur le seul rapprochement textuel des libellés.

### Questions de compétence initiales

Les dix questions de départ sont conservées dans `outputs/questions_competence_g4.csv`. Elles couvrent : les sous-domaines des mathématiques ; l'informatique, le génie logiciel et l'IA ; la physique ; la chimie et les entités chimiques ; les sciences de la Terre ; le génie civil et électrique ; la navigation par concept et concepts plus spécifiques ; l'évolution annuelle de la production par discipline ; et les lacunes de couverture en français et en anglais. Elles doivent être ajustées si le graphe final ne permet pas d'y répondre.

## 10. Architecture et environnement de départ

Le kit propose une architecture locale : **Jupyter/Python/pandas** pour l'analyse ; **Protégé + HermiT/Pellet** pour l'ontologie ; **VocBench 3** pour l'édition SKOS si installé ; **Apache Jena Fuseki** pour le stockage et SPARQL ; **Skosmos** pour la navigation ; **rdflib/RML/OpenRefine** pour la transformation ; **pySHACL**, qSKOS/Skosify et FOOPS!/F-UJI pour les contrôles ; **WIDOCO/pyLODE** pour la documentation ; Git pour le versionnement.

La configuration Docker actuelle prévoit Fuseki sur `http://localhost:3030` (dataset `eliora`, SPARQL `http://localhost:3030/eliora/sparql`) et Skosmos sur `http://localhost:9090`. Le profil VocBench prévoit `http://localhost:1979/vocbench3`, mais nécessite le téléchargement séparé de la distribution officielle. Le paramétrage Skosmos utilise actuellement un namespace d'exemple `https://example.org/eliora/g4/` : il doit être remplacé avant publication.

Le fichier Compose et les configurations ont fait l'objet d'un contrôle syntaxique dans le kit initial, mais **les conteneurs n'ont pas été démarrés et testés**. L'agent doit vérifier versions de Docker/Compose, construire, démarrer, consulter les logs et tester les endpoints avant de conclure.

L'environnement déclaré par le porteur est macOS sur MacBook Pro M1 Pro avec 32 Go de mémoire. Adapter les commandes au poste réellement utilisé et éviter de supposer que les conteneurs ou dépendances sont déjà installés.

## 11. Conditions de validation finale

Le projet pourra être considéré comme terminé lorsque :

- les 45 thématiques ProGRES sont reliées à OECD FORD avec URI/code, justification et statut de validation ;
- les ressources externes sélectionnées sont documentées et leurs licences/accès sont vérifiés ;
- l'ontologie OWL est cohérente et son diagramme est fourni ;
- le thésaurus SKOS est exportable et contrôlé ;
- les alignements sont traçables et les mesures de couverture sont calculées à partir d'URI vérifiées ;
- le graphe RDF est chargé dans Fuseki et répond aux questions de compétence ;
- les validations SHACL et qualité SKOS sont exécutées avec rapports ;
- les métadonnées FAIR, la documentation et les cinq exemples JSON-LD sont disponibles ;
- Skosmos est effectivement accessible pour la démonstration (ou toute limitation est clairement justifiée) ;
- l'article de 6–8 pages, la présentation de 15 minutes et le dépôt Git sont livrés ;
- aucune donnée personnelle d'auteur n'est exposée.

## 12. Première tâche à demander à l'agent

Commencer par un **audit de reprise**, pas par la génération immédiate d'une nouvelle ontologie. L'agent doit lire tous les fichiers du dépôt, dresser l'inventaire et les statuts, vérifier le CSV nettoyé, confirmer les 45 thématiques et identifier précisément les fichiers obsolètes ou à remplacer. Il doit ensuite produire une proposition de mapping des 45 thématiques vers OECD FORD avec sources et niveaux de confiance, sans écraser les libellés originaux, puis attendre la validation du porteur avant de figer le mapping.

**Livrables disponibles dans ce kit :** consulter `README.md`, `outputs/`, `data/discipline_mapping/`, `notebooks/` et `docker/`. Les consignes de démarrage destinées à un agent sont dans `PROMPT_AGENT_CODE.md`.

---

**Document de référence — version 1.0, 11 novembre 2026.** Toute modification substantielle doit être versionnée dans Git et reflétée dans le journal de projet.
