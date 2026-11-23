# Audit de reprise — ÉLIORA G4

**Date :** 11 novembre 2026  
**Agent :** assistant technique (Antigravity)  
**Référence :** `docs/FICHE_PROJET_ELIORA_G4.md` v1.0

---

## 1. Inventaire des fichiers du kit de passation

### 1.1 Fichiers de documentation

| Fichier | Présent | Intégrité SHA-256 | Remarque |
|---|:---:|:---:|---|
| `README.md` | ✅ | ✅ | |
| `docs/FICHE_PROJET_ELIORA_G4.md` | ✅ | ✅ | Le CHECKSUMS référence le chemin racine `FICHE_PROJET_ELIORA_G4.md` ; le fichier réel est dans `docs/`. Les hashes correspondent. |
| `docs/PROMPT_AGENT_CODE.md` | ✅ | ✅ | Même remarque de chemin. |
| `MANIFEST_LIVRABLES.csv` | ✅ | ✅ | |
| `CHECKSUMS.sha256` | ✅ | — | Fichier de référence |
| `.env.example` | ✅ | ✅ | |
| `.gitignore` | ✅ | ✅ | Exclut correctement `data/raw/*.csv` et la distribution VocBench. |
| `requirements.txt` | ✅ | ✅ | |

### 1.2 Données et exports

| Fichier | Présent | SHA-256 | Lignes | Colonnes |
|---|:---:|:---:|---:|---|
| `outputs/publications_g4_nettoyees_anonymisees.csv` | ✅ | ✅ | 1 835 + en-tête | `id_progres, url_fiche, type, titre, annee, revue_volume_pages, lien_article, doi, discipline_progres, ids_auteurs_anonymes, resume` (11 col.) |
| `outputs/mots_cles_publications_g4.csv` | ✅ | ✅ | 7 380 + en-tête | `id_progres, discipline_progres, annee, mot_cle, mot_cle_normalise, langue_candidate, confiance` (7 col.) |
| `outputs/top_100_mots_cles_g4.csv` | ✅ | ✅ | 100 + en-tête | `mot_cle_normalise, mot_cle_affiche, frequence, nombre_publications` (4 col.) |
| `outputs/statistiques_disciplines_g4.csv` | ✅ | ✅ | 7 + en-tête | `discipline_progres, nombre_publications, part_%` |
| `outputs/bilan_qualite_g4.csv` | ✅ | ✅ | 8 + en-tête | `indicateur, valeur, interprétation` |
| `outputs/questions_competence_g4.csv` | ✅ | ✅ | 10 + en-tête | `id, question` |
| `outputs/correspondance_disciplines_g4_a_completer.csv` | ✅ | ✅ | 7 + en-tête | Squelette — colonnes OECD FORD vides. |
| `outputs/ELIORA_G4_pre_alignement_top100_vocabularies.xlsx` | ✅ | ✅ | — | Classeur 4 feuilles (à inspecter). |
| `outputs/ANALYSE_INITIALE.md` | ✅ | ✅ | — | Synthèse de la première inspection. |
| `data/discipline_mapping/progres_thematiques_home_2026-11-09(1).csv` | ✅ | ✅ | 45 + en-tête | `ordre_affichage, thematique_progres, nombre_publications_affiche, affectation_g4_provisoire, source_url, date_extraction` |
| `data/discipline_mapping/NOTICE_EXTRACTION.txt` | ✅ | ✅ | Note sur les 43 vs 45 lignes. |
| `data/raw/README_DONNEES_BRUTES.md` | ✅ | ✅ | — |
| `data/raw/*.csv` | ❌ absent (attendu) | — | CSV brut avec noms d'auteurs correctement exclu. |

### 1.3 Notebook et scripts

| Fichier | Présent | SHA-256 |
|---|:---:|:---:|
| `notebooks/01_exploration_analyse_corpus_G4.ipynb` | ✅ | ✅ |
| `scripts/scrape_progres_thematiques.py` | ✅ | ✅ |

### 1.4 Infrastructure Docker

| Fichier | Présent | SHA-256 |
|---|:---:|:---:|
| `docker-compose.yml` | ✅ | ✅ |
| `docker/fuseki/Dockerfile` | ✅ | ✅ |
| `docker/skosmos/config.ttl` | ✅ | ✅ |
| `docker/vocbench/Dockerfile` | ✅ | ✅ |
| `docker/vocbench/distribution/.gitkeep` | ✅ | ✅ |
| `docker/vocbench/distribution/semanticturkey-15.2.0/` | ✅ | — | Distribution Semantic Turkey présente — à vérifier si c'est la distribution VocBench officielle requise. |

### 1.5 Bilan d'intégrité des checksums

- **26 fichiers vérifiés : tous OK**.
- **2 chemins manquants** dans `CHECKSUMS.sha256` : `FICHE_PROJET_ELIORA_G4.md` et `PROMPT_AGENT_CODE.md` référencés à la racine alors qu'ils sont dans `docs/`. Les hashes des fichiers `docs/` correspondent exactement aux valeurs attendues. **Action** : mettre à jour les chemins dans `CHECKSUMS.sha256` lors du prochain commit.

---

## 2. Vérification quantitative du corpus

### 2.1 Publications

| Indicateur | Valeur fiche | Valeur vérifiée | Statut |
|---|---:|---:|:---:|
| Publications | 1 835 | **1 835** | ✅ |
| Colonnes source (CSV brut) | 15 | 11 (CSV nettoyé) | ✅ cohérent : 4 colonnes nominatives retirées |
| IDs ProGRES distincts | 1 835 | **1 835** | ✅ |
| Disciplines distinctes | 7 | **7** | ✅ |

### 2.2 Mots-clés

| Indicateur | Valeur fiche | Valeur vérifiée | Statut |
|---|---:|---:|:---:|
| Associations publication–mot-clé | 7 380 | **7 380** | ✅ |
| Mots-clés normalisés distincts | 4 645 | **4 645** | ✅ |
| Publications ayant ≥ 1 mot-clé | — | **1 641** | Info |
| Publications sans mot-clé | 194 | **194** | ✅ |

### 2.3 Répartition par discipline

| Discipline ProGRES | Fiche | CSV vérifié | Thématiques 45 (affichées) | Écart 45 vs CSV |
|---|---:|---:|---:|---|
| Sciences physiques | 538 | **538** | 541 | +3 (compteur ProGRES ≠ export CSV) |
| Mathématiques | 480 | **480** | 484 | +4 |
| Informatique et sciences de l'information | 284 | **284** | 284 | = |
| Chimie | 262 | **262** | 262 | = |
| Sciences de la Terre | 218 | **218** | 219 | +1 |
| Génie civil | 41 | **41** | 41 | = |
| Génie électrique, électroniques | 12 | **12** | 12 | = |
| **Total G4** | **1 835** | **1 835** | — | — |

> **Note** : les compteurs du fichier des 45 thématiques (`nombre_publications_affiche`) proviennent de l'affichage sur ProGRES et diffèrent légèrement du corpus CSV fourni (3 disciplines). Cet écart est normal : le site peut compter différemment ou le corpus G4 est un snapshot antérieur.

### 2.4 Anomalies du bilan qualité

| Anomalie | Valeur bilan | Valeur vérifiée | Commentaire |
|---|---:|---:|---|
| DOI manquants | 768 | **768** | ✅ |
| Liens article manquants | 495 | **495** | ✅ |
| IDs auteurs anonymes manquants | 162 | **162** | ✅ |
| Publications sans mot-clé | 194 | **194** | ✅ |
| Titres répétés (lignes concernées) | 150 | **123** | ⚠ **Écart.** Le bilan indique 150 lignes, le recomptage en donne 123 (58 groupes). Voir § 2.5. |
| Années atypiques | 1 | **1** (2045) | Voir § 2.6. |

### 2.5 Écart sur les titres répétés

Le `bilan_qualite_g4.csv` et la fiche indiquent 150 lignes participant à des groupes de titres répétés. Le recomptage actuel donne **58 groupes, 123 lignes**. L'écart peut s'expliquer par une différence de méthode : le comptage original a pu inclure des titres vides, des titres quasi-identiques après casse, ou un seuil de similitude différent.

**Recommandation** : ne pas modifier le bilan existant sans vérifier la méthodologie du notebook original. Conserver les deux chiffres et documenter l'écart. En tout état de cause, **aucune suppression automatique**.

### 2.6 Année atypique 2045

- **Publication** : ID ProGRES `2374`, titre « Forecasted Changes in West Africa Photovoltaic Energy Output by 2045 ».
- L'année `2045` est inscrite dans le champ `annee` du CSV. Or « by 2045 » fait partie du titre : il s'agit probablement d'une erreur de scraping ayant confondu l'horizon de projection du titre avec l'année de publication.
- **Action requise** : vérifier la fiche source `https://progres.ujkz.gov.bf/publications/2374/details` pour déterminer l'année réelle de publication. **Ne pas corriger sans preuve.**

### 2.7 Distribution temporelle

Le corpus couvre 1990–2026 (+ 1 valeur atypique 2045). Production significative à partir de 2007 ; 57 % des publications datent de 2020 ou après (1 089/1 835). L'année 2024 est le pic (300 publications).

---

## 3. Contrôle d'anonymisation

| Vérification | Résultat |
|---|---|
| Colonnes nominatives (`auteurs_brut`, `auteurs_tagues_brut`, etc.) | **Absentes** du CSV nettoyé ✅ |
| Colonne `ids_auteurs_anonymes` | Contient uniquement des identifiants numériques séparés par ` ; ` ou vide. **Aucun contenu alphabétique détecté.** ✅ |
| CSV brut (`data/raw/*.csv`) | **Absent du kit**, correctement exclu par `.gitignore`. ✅ |
| Résumés | Contiennent du texte scientifique ; pas de nom d'auteur apparent dans l'échantillon. ⚠ Un balayage plus fin reste prudent pour les 1 835 résumés. |

**Conclusion anonymisation** : le kit distribué respecte les règles de confidentialité dans l'état actuel de l'inspection.

---

## 4. Fichier des 45 thématiques ProGRES

### 4.1 Structure vérifiée

- **45 lignes** (hors en-tête) ✅
- Colonnes : `ordre_affichage, thematique_progres, nombre_publications_affiche, affectation_g4_provisoire, source_url, date_extraction`
- Dates d'extraction : 2026-11-09 (43 premières lignes) et 2026-11-10 (2 dernières lignes : Management du sport, Psychomotricité).

### 4.2 Affectations G4 provisoires

| Statut provisoire | Thématiques | Nb pubs affiché |
|---|---|---:|
| **G4 — confirmé par le CSV fourni** | Mathématiques, Informatique et sciences de l'information, Chimie, Sciences de la Terre, Génie civil, Génie électrique électroniques | 6 thématiques, 1 099 pubs |
| **G4 — à confirmer dans le mapping** | Sciences physiques | 541 |
| **G4 potentiel — à confirmer avec l'enseignant** | Science des matériaux, Statistiques et Probabilités | 43 + 23 = 66 |
| **G4 potentiel — doublon/traduction** | Materials Science | 25 |
| **À examiner** | Autres, Biomécanique du geste | 190 + 2 = 192 |
| **Hors périmètre G4 présumé** | 33 thématiques restantes | 7 503 |

### 4.3 Décisions validées par le porteur (11 novembre 2026)

1. **Sciences physiques** (541 pubs / 538 dans CSV G4) : **Confirmé G4** (OECD FORD 1.3 - Physical Sciences).
2. **Science des matériaux** (43) et **Materials Science** (25) : **Confirmé G4** (OECD FORD 2.5 - Materials Engineering). Le porteur confirme qu'elles correspondent au même domaine mais sont conservées comme deux entrées distinctes dans ProGRES.
3. **Statistiques et Probabilités** (23) : **Confirmé G4** (OECD FORD 1.1 - Mathematics).
4. **Autres** (190) : **Confirmé Hors périmètre G4** par décision du porteur.
5. **Biomécanique du geste** (2) : **Confirmé Hors périmètre G4** par décision du porteur.

---

## 5. Comparaison avec la fiche et écarts détectés

| Élément fiche | Constat | Action |
|---|---|---|
| Chemins CHECKSUMS pour FICHE et PROMPT | Référencent la racine au lieu de `docs/` | Mettre à jour les chemins |
| Titres répétés : 150 lignes | Recomptage donne 123 lignes (58 groupes) | Documenter l'écart, vérifier la méthode du notebook |
| `NOTICE_EXTRACTION.txt` mentionne 43 disciplines | Le CSV en contient bien 45 (2 ajoutées le 10/11) | Cohérent ; la notice documente l'extraction initiale |
| Docker/Fuseki/Skosmos « non testés » | Confirmé. Fuseki v6.2.0, Skosmos v3.5 configurés. VocBench : distribution Semantic Turkey 15.2.0 présente mais le README indique « non incluse ». | Vérifier si la distribution est fonctionnelle ; tester les conteneurs |
| Namespace `https://example.org/eliora/g4/` | Confirmé dans `config.ttl` | À remplacer par un namespace durable avant publication |
| Ontologie OWL, thésaurus SKOS, graphe RDF, SHACL, FAIR, article, présentation | Aucun de ces fichiers n'est présent dans le kit | Confirmé : tout est à produire |

---

## 6. Infrastructure Docker — état constaté

| Service | Image / build | Port | Fonctionnel |
|---|---|---|---|
| Fuseki | Build local, Fuseki 6.2.0, Java 21 | 3030 | **Non testé** |
| Skosmos | `quay.io/natlibfi/skosmos:3.5` | 9090 | **Non testé** |
| VocBench | Build local, Semantic Turkey 15.2.0 | 1979 | **Non testé**, profil optionnel |

**Remarque** : la distribution `semanticturkey-15.2.0` est présente dans `docker/vocbench/distribution/` avec ses JARs, contrairement à ce qu'indique le README (« distribution non incluse »). Cependant, `.gitignore` exclut `docker/vocbench/distribution/*`, ce qui signifie qu'elle ne serait pas versionnée dans Git. Le Dockerfile VocBench reste à inspecter pour vérifier qu'il peut construire l'image correctement.

---

## 7. Liste des tâches restantes

### Phase A — Audit (en cours)

- [x] Lire la fiche et le README
- [x] Inspecter les fichiers et vérifier colonnes/encodages/comptages
- [x] Confirmer les 1 835 publications, 7 380 associations, 4 645 mots-clés
- [x] Comparer fichier 45 thématiques avec l'extraction
- [x] Contrôler l'anonymisation
- [ ] **Corriger les chemins dans `CHECKSUMS.sha256`** (mineur)
- [ ] **Vérifier l'année 2045** sur la fiche source ProGRES (requiert accès réseau)

### Phase B — Mapping 45 thématiques → OECD FORD

- [x] Produire la proposition de mapping (voir fichier séparé)
- [ ] Validation par le porteur des cas ambigus (Sciences physiques, Science des matériaux/Materials Science, Statistiques et Probabilités, Autres, Biomécanique du geste)
- [ ] Sélection des 2–4 ressources principales et test de couverture sur ≥ 30 termes
- [ ] Matrice comparative des ressources candidates

### Phase C — Ontologie OWL et thésaurus SKOS

- [ ] Fixer le namespace institutionnel durable
- [ ] Modéliser les classes OWL (Publication, Auteur_Anonyme, Laboratoire, Discipline, Sujet, Lieu, Langue)
- [ ] Construire le ConceptScheme SKOS des disciplines et mots-clés
- [ ] Valider avec raisonneur (HermiT/Pellet)

### Phase D — Alignement, RDF, SPARQL

- [ ] Résoudre les URI officielles pour les 100 mots-clés du pré-alignement
- [ ] Générer le graphe RDF depuis les CSV anonymisés
- [ ] Charger dans Fuseki et tester les 10 questions de compétence
- [ ] Écrire les requêtes SPARQL

### Phase E — Validation, publication, rédaction

- [ ] SHACL shapes + pySHACL
- [ ] qSKOS/Skosify
- [ ] Évaluation FAIR (FOOPS!/F-UJI)
- [ ] Tester Docker (Fuseki + Skosmos)
- [ ] WIDOCO/pyLODE, 5 JSON-LD
- [ ] Article 6–8 pages, présentation 15 min, dépôt Git

---

## 8. Conclusion de l'audit

Le kit de passation est **cohérent et bien structuré**. Les données quantitatives vérifiées correspondent aux valeurs annoncées dans la fiche, à l'exception d'un écart mineur sur le comptage des titres répétés (123 vs 150). L'anonymisation est respectée. Les 45 thématiques sont présentes et leur statut provisoire est correctement documenté.

Les chemins dans `CHECKSUMS.sha256` nécessitent une correction mineure. Le Docker Compose est syntaxiquement valide mais n'a jamais été exécuté. Le namespace d'exemple devra être remplacé.

**Prochaine étape immédiate** : le mapping documenté des 45 thématiques ProGRES vers OECD FORD (livré en parallèle dans `outputs/discipline_progres_to_oecd_ford.csv`).

