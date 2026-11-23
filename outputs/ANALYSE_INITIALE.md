# Résultats de la première inspection du CSV G4

Fichier : `publications_groupe4.csv`  
Date de l'inspection : 9 novembre 2026

## Structure

- 1 835 publications ; 15 colonnes.
- 1 835 identifiants ProGRES uniques.
- 7 valeurs distinctes dans `discipline_progres`.
- 7 380 associations publication–mot-clé après retrait des chaînes de remplacement et des marqueurs de navigation.
- 4 645 mots-clés distincts après normalisation en minuscules et espaces.

## Répartition des publications selon le libellé source

| Discipline ProGRES | Publications | Part |
|---|---:|---:|
| Sciences physiques | 538 | 29,32 % |
| Mathématiques | 480 | 26,16 % |
| Informatique et sciences de l'information | 284 | 15,48 % |
| Chimie | 262 | 14,28 % |
| Sciences de la Terre | 218 | 11,88 % |
| Génie civil | 41 | 2,23 % |
| Génie électrique, électroniques | 12 | 0,65 % |

## Dix mots-clés les plus fréquents après nettoyage

| Mot-clé | Fréquence |
|---|---:|
| Burkina faso | 72 |
| entropy solution | 40 |
| temperature | 31 |
| weak solution | 26 |
| variable exponent | 22 |
| adsorption | 19 |
| deep learning | 19 |
| conversion efficiency | 18 |
| stability | 18 |
| simulation | 18 |

## Contrôles qualité à poursuivre

- 768 DOI manquants.
- 495 liens d'article manquants.
- 162 publications sans identifiant auteur anonymisé.
- 194 publications sans mot-clé exploitable après nettoyage des marqueurs de scraping.
- 150 lignes participent à des groupes de titres répétés ; elles doivent être comparées, mais ne sont pas automatiquement supprimées.
- Une année de publication atypique (`2045`) doit être vérifiée à partir de la fiche source.

## Précautions

Les noms d'auteurs sont présents dans les colonnes brutes du CSV alors que les règles du projet demandent des identifiants anonymisés dans le graphe final. Les exports nettoyés du notebook excluent les colonnes `auteurs_brut` et `auteurs_tagues_brut` et conservent uniquement `ids_auteurs_internes` lorsqu'il existe.

La détection automatique de langue des mots-clés doit rester provisoire jusqu'à validation humaine. Les correspondances OECD FORD ne sont pas préremplies : elles doivent être choisies et justifiées.
