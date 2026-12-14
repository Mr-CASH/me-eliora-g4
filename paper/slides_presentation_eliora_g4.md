# Présentation de Soutenance : Projet ÉLIORA-G4
## Ingénierie d'un Graphe de Connaissances et Thésaurus SKOS pour la Recherche en Sciences Exactes et Ingénierie (UJKZ)

**Durée :** 15 minutes (10 min présentation + 5 min démonstration live & questions)  
**Public :** Jury académique du Master 2 ILSII / Porteur de projet ÉLIORA  
**Date :** Novembre 2026  

---

## Plan de la Présentation

```
[00:00 - 02:00]  1. Contexte, Enjeux & Problématique Scientifique
[02:00 - 04:30]  2. Données Sources ProGRES, Déontologie & Audit de Reprise
[04:30 - 07:00]  3. Modélisation : Alignement OECD FORD, Thésaurus SKOS & Ontologie OWL 2
[07:00 - 09:30]  4. Résultats Expérimentaux, SPARQL (QC1-QC10) & Évaluation FAIR (92 %)
[09:30 - 13:00]  5. Démonstration Live de l'Écosystème (Fuseki + Skosmos)
[13:00 - 15:00]  6. Bilan, Perspectives & Conclusion
```

---

## Slide 1 : Titre et Contexte
**Titre :** ÉLIORA-G4 — Valorisation Sémantique de la Production Scientifique en Sciences Exactes et Ingénierie  
**Sous-titre :** Transition vers les Principes FAIR et Alignement International à l'Université Joseph Ki-Zerbo  
**Présentateurs :** Équipe Projet ÉLIORA Groupe 4  

> **Notes pour l'orateur (0:00 - 1:00) :**  
> *"Monsieur le Président du jury, chers membres du jury, bonjour. Nous avons le plaisir de vous présenter aujourd'hui les résultats du projet ÉLIORA pour le Groupe 4. Notre mission : doter l'Université Joseph Ki-Zerbo d'un graphe de connaissances académique et d'un thésaurus bilingue interopérable pour valoriser la recherche sahélienne sur le Web de données liées."*

---

## Slide 2 : La Problématique Scientifique
- **Constat :** Les plateformes universitaires du Sud (ex. ProGRES) possèdent des richesses scientifiques considérables mais restent cloisonnées dans des silos relationnels non standardisés.
- **Taxonomie locale :** 45 thématiques hétérogènes, sans hiérarchie explicite ni alignement international.
- **Question directrice :**  
  > *Dans quelle mesure les vocabulaires et ontologies internationaux couvrent-ils la production scientifique d'une université sahélienne, et comment cette couverture varie-t-elle selon les domaines et les langues ?*
- **Objectif :** Rétro-ingénierie sémantique complète et reproductible, sans perte de traçabilité.

> **Notes pour l'orateur (1:00 - 2:00) :**  
> *"Le défi n'était pas seulement de convertir des tables en RDF, mais de résoudre les ambiguïtés sémantiques, d'aligner les disciplines sur les standards internationaux OECD FORD et d'analyser scientifiquement le taux de couverture des ontologies mondiales sur un corpus sahélien."*

---

## Slide 3 : Corpus ProGRES & Principes Déontologiques
- **Périmètre G4 (Sciences exactes & Ingénierie) :**
  - **1 835** publications validées (2014–2026).
  - **207** enseignants-chercheurs impliqués.
  - **4 645** concepts thématiques distincts.
- **Répartition :** Physique (29,3 %), Mathématiques (26,2 %), Informatique (15,5 %), Chimie (14,3 %), Sciences de la Terre (11,9 %), Génie civil (2,2 %), Génie électrique (0,7 %).
- **Règle d'or de protection de la vie privée :**
  - Anonymisation stricte des auteurs : utilisation exclusive d'identifiants numériques abstraits (`eg4aut:<ID>`).
  - Aucun nom propre, matricule ou courriel exposé dans le graphe RDF.

> **Notes pour l'orateur (2:00 - 3:15) :**  
> *"La rigueur méthodologique a commencé par un audit complet du corpus ProGRES. Nous avons garanti une conformité éthique totale en anonymisant les chercheurs via des identifiants pérennes, tout en préservant scrupuleusement l'intégrité des métadonnées scientifiques."*

---

## Slide 4 : Résolution des Thématiques ProGRES & OECD FORD
- **Cartographie des 45 thématiques ProGRES** vers la nomenclature internationale **OECD FORD** :
  - Traitement des redondances : *Science des matériaux* et *Materials Science* réconciliées sur `FORD 2.5` (`skos:closeMatch`).
  - Validation des périmètres : inclusion formelle des *Sciences physiques*, des *Statistiques et Probabilités* ; exclusion documentée de la *Biomécanique du geste* et de la catégorie générique *Autres*.
- **Tableau de correspondance complet :** 10 disciplines G4 validées avec justifications et niveau de confiance.

> **Notes pour l'orateur (3:15 - 4:30) :**  
> *"Nous avons résolu l'ensemble des 45 thématiques ProGRES. Chaque thématique dispose d'un alignement formellement justifié vers OECD FORD, permettant une agrégation statistique internationale immédiate."*

---

## Slide 5 : Le Thésaurus SKOS Bilingue (`thesaurus_g4.ttl`)
- **URI Namespace :** `https://data.ujkz.bf/eliora/thesaurus/`
- **Deux Concept Schemes interreliés :**
  1. `elthes:DisciplineScheme` : 10 concepts racines, notations FORD, libellés bilingues (FR/EN), notes d'application (`skos:scopeNote`).
  2. `elthes:TopicScheme` : Top 100 des mots-clés scientifiques structurés en poly-hiérarchie (`skos:broader` / `skos:narrower`).
- **Alignements externes multi-domaines vérifiés :**
  - Mathématiques $\rightarrow$ MSC2020
  - Informatique $\rightarrow$ ACM CCS
  - Physique $\rightarrow$ PhySH (APS)
  - Chimie $\rightarrow$ ChEBI
  - Unités $\rightarrow$ QUDT
  - Géographie $\rightarrow$ GeoNames

> **Notes pour l'orateur (4:30 - 5:45) :**  
> *"Notre thésaurus SKOS bilingue connecte la terminologie locale aux plus grands référentiels de spécialité mondiaux. Cela permet à un article burkinabè indexé avec 'Deep learning' ou 'Latérite' d'être relié aux taxonomies internationales de l'ACM ou de GeoNames."*

---

## Slide 6 : Ontologie Applicative & Graphe RDF (`graphe_g4.ttl`)
- **Ontologie OWL 2 (`eliora_g4.ttl`) :**
  - Réutilisation intensive des standards du W3C et du Web sémantique : Dublin Core, BIBO, FaBiO, FOAF, ORG, Schema.org.
  - Définition des classes : `Publication`, `Author`, `Topic`, `Discipline`, `Laboratory`.
- **Graphe de Connaissances Matérialisé :**
  - **57 579** triplets RDF au total dans Apache Jena Fuseki.
  - Interconnexion intégrale : Publication $\rightarrow$ Auteur $\rightarrow$ Discipline $\rightarrow$ Mots-clés $\rightarrow$ Identifiants externes (DOI).

> **Notes pour l'orateur (5:45 - 7:00) :**  
> *"Plutôt que de réinventer la roue, notre ontologie s'appuie sur le principe de réutilisation des ontologies reconnues. Le graphe unifié compte plus de 57 000 triplets, prêt pour l'interrogation sémantique avancée."*

---

## Slide 7 : Validation Sémantique & Questions de Compétence
- **10 Questions de Compétence (QC1 à QC10) formalisées en requêtes SPARQL 1.1 :**
  - **100 % de succès** en exécution HTTP contre Apache Jena Fuseki.
- **Faits saillants :**
  - *QC1 (Maths) :* 480 publications retrouvées.
  - *QC2 (IA & Informatique) :* 166 publications identifiées.
  - *QC3 (Physique) :* 538 publications extraites.
  - *QC7 (Hiérarchie) :* Démonstration de l'exploration transitive (`skos:broader*`) pour capturer tous les sous-domaines de l'Intelligence Artificielle.
  - *QC8 :* Cartographie de l'évolution temporelle de la recherche à l'UJKZ de 2014 à 2026.

> **Notes pour l'orateur (7:00 - 8:15) :**  
> *"Les questions de compétence démontrent la supériorité d'un graphe sémantique sur une base SQL classique. Grâce à la relation transitive skos:broader*, une recherche sur l'Intelligence Artificielle ramène automatiquement les articles sur le deep learning ou les réseaux neuronaux sans nécessiter de liste exhaustive de synonymes."*

---

## Slide 8 : Contrôle Qualité, pySHACL, qSKOS & Score FAIR (92 %)
- **Validation pySHACL (`graph/shapes_g4.ttl`) :**
  - **`Conforms: True`** (0 violation sur l'ensemble des publications, auteurs, disciplines et concepts).
- **Contrôle qSKOS (`thesaurus/rapport_qskos.md`) :**
  - 110 concepts, **0 orphelin**, **0 cycle hiérarchique**, **0 libellé en double**.
- **Audit FAIR : Score global de 92 %**
  - **F (Findable) : 95 %** (URIs persistantes, métadonnées riches, JSON-LD Schema.org).
  - **A (Accessible) : 90 %** (Endpoints ouverts HTTP, SPARQL standard, Skosmos).
  - **I (Interoperable) : 90 %** (W3C RDF, OWL 2, SKOS, conformité OECD FORD).
  - **R (Reusable) : 92 %** (Licence CC-BY 4.0, traçabilité des sources ProGRES).

> **Notes pour l'orateur (8:15 - 9:30) :**  
> *"Notre démarche est couronnée par un score d'évaluation FAIR de 92 %, attestant que la recherche en sciences exactes de l'UJKZ est désormais prête pour les portails internationaux de science ouverte."*

---

## Slide 9 : Démonstration Live de l'Infrastructure (3 min)

### Déroulement de la démonstration :
1. **Architecture Docker opérationnelle :**
   - Montrer les conteneurs `eliora-fuseki` et `eliora-skosmos` sains (`healthy`).
2. **Consultation interactive dans Skosmos (`http://localhost:9090`) :**
   - Navigation dans le thésaurus ÉLIORA-G4.
   - Présentation des 10 disciplines top concepts avec leurs codes OECD FORD.
   - Affichage de la hiérarchie d'un concept (ex. *Intelligence Artificielle* $\rightarrow$ *Machine Learning* $\rightarrow$ *Deep Learning*).
   - Démonstration de l'affichage bilingue (français / anglais).
3. **Exécution d'une requête SPARQL dans Apache Jena Fuseki (`http://localhost:3030`) :**
   - Lancement de la requête QC7 (inférence hiérarchique) ou QC1 en direct.
   - Constatation de la rapidité d'exécution (< 30 ms) et des résultats retournés.

> **Notes pour l'orateur (9:30 - 12:30) :**  
> *(Basculer l'écran sur le navigateur web)*  
> *"Nous passons à la démonstration en temps réel. Voici Skosmos connecté à notre endpoint Fuseki. Vous observez nos 10 disciplines en sciences exactes. En cliquant sur 'Informatique', nous découvrons les concepts associés. Passons à Fuseki : nous exécutons la requête SPARQL QC7. En une fraction de seconde, le moteur déduit l'ensemble des publications sous-jacentes grâce à la transitivité sémantique."*

---

## Slide 10 : Analyse Critique & Enseignements pour le Sahel
- **Alignements vérifiés (Top 100) :** **35 %** (35/100) reliés par URI officielle à 10 référentiels (`exactMatch` 71,4 %, `closeMatch` 17,1 %, `broadMatch` 11,4 %).
- **Analyse des 65 % restants (`thesaurus/analyse_mots_cles_non_couverts.md`) :**
  - Matériaux locaux et technologies adaptées : *local materials*, *solar cooker*, *jatropha oil*, *clay*.
  - Méthodes numériques spécifiques : *SBA method*, *Adomian decomposition method*, *Leray-Lions operator*.
  - Termes méthodologiques génériques et variantes orthographiques (*modeling* / *modelling*).
- **Bilinguisme :** Top 100 à 100 % en anglais (`@en`), disciplines bilingues FR/EN (`DisciplineScheme`).

> **Notes pour l'orateur (12:30 - 13:45) :**  
> *"L'analyse des lacunes d'alignement apporte une contribution scientifique précieuse : elle démontre que les ontologies globales doivent être enrichies de terminologies régionales sahéliennes pour refléter fidèlement les innovations locales (matériaux durables, hydrologie tropicale)."*

---

## Slide 11 : Conclusion & Perspectives
- **Livrables achevés à 100 % :**
  - Thésaurus SKOS bilingue + Ontologie OWL 2 + Graphe de 57k triplets.
  - Infrastructure conteneurisée prête à l'emploi (Fuseki + Skosmos + VocBench).
  - Validation SHACL + Audit FAIR (92 %) + 10 requêtes SPARQL opérationnelles.
  - Article scientifique (format LNCS/CEUR) + Jeu de données Schema.org JSON-LD.
- **Perspectives :**
  - Extension aux 3 autres groupes (G1, G2, G3) de l'Université Joseph Ki-Zerbo.
  - Fédération SPARQL avec OpenAlex et Wikidata.
  - Déploiement institutionnel en production à l'UJKZ.

> **Notes pour l'orateur (13:45 - 15:00) :**  
> *"En conclusion, le projet ÉLIORA-G4 fournit une solution clé en main, méthodologiquement solide, éthique et entièrement reproductible. Nous vous remercions pour votre attention et sommes à votre entière disposition pour répondre à vos questions."*

---

## Annexe : Aide-Mémoire Technique pour les Questions du Jury

- **Q : Pourquoi avoir conservé la date '2045' dans le graphe ?**  
  *R : Par respect scrupuleux de la règle de non-altération arbitraire des sources sans preuve matérielle. L'audit a révélé que '2045' provient du titre même de l'article (étude prospective). Elle a été conservée telle quelle avec mention dans l'audit.*
- **Q : Comment garantissez-vous l'anonymat des auteurs ?**  
  *R : Aucun nom de chercheur n'est présent dans le graphe ou le code source. Seuls les identifiants numériques anonymes ProGRES (`eg4aut:<ID>`) sont instanciés. La table de correspondance nominative est restée confidentielle.*
- **Q : Comment reproduire le déploiement sur une autre machine ?**  
  *R : Une seule commande : `docker compose up -d fuseki skosmos`, suivie du script `./scripts/load_fuseki.sh`. L'environnement est compatible macOS Apple Silicon (M1/M2/M3) et Linux/Windows x86_64.*

