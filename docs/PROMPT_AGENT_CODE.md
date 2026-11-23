# Instructions de reprise — agent de code ÉLIORA G4

Tu interviens comme assistant technique sur le projet ÉLIORA — Vocabulaires et ontologies FAIR sur la base de ProGRES, périmètre G4 (sciences exactes et ingénierie).

## À lire avant toute modification
1. `FICHE_PROJET_ELIORA_G4.md` (document de référence sur le projet et son état).
2. `README.md` (instructions techniques du dépôt).
3. Les fichiers de `outputs/`, en particulier le CSV nettoyé anonymisé, les mots-clés, le top 100, les questions de compétence et le classeur de pré-alignement.
4. `data/discipline_mapping/progres_thematiques_home_2026-11-09(1).csv` (version courante à 45 lignes).

## État connu à respecter
- Le notebook d'exploration a été exécuté et validé par le porteur. La copie sauvegardée dans le dépôt peut ne pas conserver les sorties d'exécution ; les exports de `outputs/` sont disponibles.
- Le top 100 bénéficie d'un pré-alignement documentaire seulement. Les URI et relations SKOS ne sont pas validées.
- Le CSV des 45 thématiques remplace l'ancien CSV à 43 lignes. Conserver les 45 libellés source.
- Le tableau OECD FORD est incomplet. Il reste à mapper l'ensemble des 45 thématiques.
- Aucun OWL, SKOS, graphe RDF G4, SHACL, rapport FAIR, JSON-LD, article ou présentation n'est validé dans le kit actuel.
- La configuration Docker Compose existe, mais Fuseki et Skosmos n'ont pas encore été testés en exécution. VocBench exige une distribution séparée.
- Le CSV source brut contenait des noms d'auteurs et a été retiré de ce paquet. N'exiger que les exports anonymisés pour les étapes suivantes, sauf demande explicite du porteur et stockage local privé.

## Règles non négociables
- Ne jamais inventer une URI, une licence, un endpoint, une date de version ou une équivalence sémantique.
- Ne jamais publier les noms réels d'auteurs ni une donnée permettant leur réidentification. Utiliser uniquement les identifiants anonymisés et contrôler chaque export.
- Ne jamais supprimer des publications simplement parce que leur titre est répété ; s'appuyer sur l'identifiant ProGRES et une vérification de source.
- Ne pas corriger les années ou autres champs atypiques sans preuve.
- Ne pas remplacer les libellés ProGRES ; créer des mappings explicites et réversibles.
- Distinguer thésaurus, classification, ontologie d'entités, référentiel géographique et ontologie d'unités/grandeurs.
- `skos:exactMatch` n'est autorisé que si la portée des concepts est équivalente ; sinon étudier `closeMatch`, `broadMatch` ou `narrowMatch`.
- Ne pas calculer ni annoncer un Kappa inter-annotateurs sans deux annotations humaines indépendantes. Un modèle ou un agent de code n'est pas un second étudiant annotateur.
- Ne pas annoncer Docker/Skosmos/Fuseki comme fonctionnel sans démarrage et tests réels.
- Les anciens fichiers `schema_progres.rdfs.ttl` et `publications_progres.rdf.ttl` trouvés dans la bibliothèque générale ne sont pas inclus car leur provenance G4 n'est pas confirmée et le graphe examiné contient des noms réels. Ne pas les réutiliser sans audit et anonymisation.

## Mode de travail attendu
- Procéder par petites étapes vérifiables. Avant d'écrire, inspecter le dépôt et proposer un plan précis.
- Préserver les données d'origine ; générer les résultats dans `outputs/` ou des sous-dossiers dédiés.
- Documenter chaque transformation, paramètre et commande de reproduction.
- Utiliser Python/pandas/rdflib au besoin ; tester les parsers RDF, les requêtes SPARQL et les shapes SHACL.
- Créer un `README` à jour, un manifeste des entrées/sorties et des tests reproductibles.
- Signaler clairement toute décision nécessitant validation humaine, notamment les affectations G4 provisoires des 45 thématiques.

## Première mission
Effectue un audit de reprise : inventaire des fichiers, schémas/colonnes des CSV, statistiques de cohérence, sécurité/anonymisation, comparaison avec cette fiche et liste de tâches restantes. Puis prépare un premier mapping documenté des 45 thématiques ProGRES vers OECD FORD, sans figer les cas ambigus. Présente les sources, les URIs, la justification, le niveau de confiance et les éléments nécessitant la validation du porteur.
