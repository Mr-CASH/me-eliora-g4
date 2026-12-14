# ÉLIORA-G4 : Ingénierie d'un Graphe de Connaissances et Thésaurus SKOS pour la Production Scientifique en Sciences Exactes et Ingénierie à l'Université Joseph Ki-Zerbo

**Auteurs :** Équipe ÉLIORA-G4 (Master 2 Informatique / ILSII)  
**Affiliation :** Université Joseph Ki-Zerbo (Ouagadougou, Burkina Faso)  
**Format :** Modèle académique conforme aux actes LNCS / CEUR-WS (6–8 pages)  
**Date :** Novembre 2026  

---

## Résumé

Dans le contexte des pays du Sud et particulièrement de la région sahélienne, la valorisation et l'interopérabilité sémantique de la production scientifique universitaire représentent un enjeu stratégique majeur pour la visibilité internationale et l'alignement FAIR (Findable, Accessible, Interoperable, Reusable). Cet article présente la conception, l'implémentation et l'évaluation du projet **ÉLIORA-G4** (*Écosystème de Liage et d'Interopérabilité des Ressources Académiques - Groupe 4*), centré sur les sciences exactes et l'ingénierie de l'Université Joseph Ki-Zerbo (UJKZ) à Ouagadougou. À partir d'un corpus extrait du Système d'Information de la Recherche ProGRES couvrant 1 835 publications et 207 enseignants-chercheurs anonymisés (2014–2026), nous établissons une méthodologie rigoureuse de rétro-ingénierie sémantique : (i) cartographie exhaustive et alignement formel des 45 thématiques locales vers la nomenclature internationale OECD FORD, (ii) conception d'un thésaurus SKOS bilingue (français/anglais) intégrant 10 disciplines pivots et le Top 100 des concepts scientifiques enrichis de correspondances multiréférentielles (MSC2020, ACM CCS, PhySH, ChEBI, QUDT, GeoNames), (iii) formalisation d'une ontologie applicative OWL 2 réutilisant les standards du Web sémantique (DC, BIBO, FaBiO, FOAF, ORG, Schema.org), (iv) matérialisation d'un graphe de 57 579 triplets RDF servi sous Apache Jena Fuseki et Skosmos, et (v) validation par 10 questions de compétence SPARQL, contraintes SHACL et audit FAIR (score de 92 %). Nous analysons quantitativement les taux de couverture sémantique et démontrons les défis spécifiques d'alignement pour les corpus scientifiques multilingues au Sahel.

**Mots-clés :** Web sémantique, Ontologie OWL 2, Thésaurus SKOS, SPARQL, Graphe de connaissances académique, OECD FORD, Principes FAIR, Enseignement supérieur sahélien, Université Joseph Ki-Zerbo.

---

## 1. Introduction et Problématique

La transition vers la science ouverte et l'évaluation quantitative de la recherche reposent de plus en plus sur des graphes de connaissances académiques interconnectés (ex. OpenAlex, Open Research Knowledge Graph, Wikidata). Toutefois, les institutions universitaires africaines, en particulier au Sahel, demeurent sous-représentées dans ces écosystèmes globaux, en partie en raison de référentiels thématiques locaux fermés et hétérogènes.

À l'Université Joseph Ki-Zerbo (UJKZ), première université du Burkina Faso, la plateforme ProGRES centralise les activités de recherche mais utilise une taxonomie thématique propriétaire de 45 libellés composites, mêlant disciplines canoniques, branches spécialisées et catégories non discriminantes. Dans le cadre du projet institutionnel ÉLIORA, le sous-groupe **G4** a pour mandat d'opérer la transition sémantique pour le domaine des **Sciences exactes et de l'ingénierie**, regroupant 7 domaines clés : mathématiques, informatique, physique, chimie, sciences de la Terre, génie civil et génie électrique/électronique.

La question de recherche directrice est formulée ainsi : **Dans quelle mesure les ontologies et vocabulaires contrôlés internationaux couvrent-ils la production scientifique d'une université sahélienne, et comment cette couverture varie-t-elle selon les domaines disciplinaires et les spécificités linguistiques ?**

Le présent article formalise l'intégralité de la chaîne d'ingénierie des connaissances déployée pour répondre à cette interrogation, dans le respect scrupuleux de l'anonymisation des chercheurs et de la reproductibilité scientifique.

---

## 2. Corpus d'Étude et Traitement des Données Sources

### 2.1 Extraction et Périmètre G4
Le corpus initial extrait de ProGRES comprend 1 835 enregistrements validés pour le Groupe 4, s'étendant de 2014 à 2026 (avec une notice prospective isolée datée de 2045, conservée fidèlement par principe de traçabilité). La répartition thématique révèle une prédominance marquée des sciences physiques (29,32 %) et des mathématiques (26,16 %), suivies de la chimie (14,28 %) et des sciences de la Terre (11,88 %). L'informatique représente 8,94 % du corpus, tandis que les filières technologiques émergentes (génie civil : 2,23 % ; génie électrique : 0,65 %) constituent des sous-ensembles plus restreints mais cruciaux pour le développement industriel national.

```
+-------------------------------------------------------+-----------+------------+
| Discipline ProGRES                                    | Notices   | Proportion |
+-------------------------------------------------------+-----------+------------+
| Sciences physiques                                    | 538       | 29,32 %    |
| Mathématiques                                         | 480       | 26,16 %    |
| Informatique et sciences de l'information             | 284       | 15,48 %    |
| Chimie                                                | 262       | 14,28 %    |
| Sciences de la Terre                                  | 218       | 11,88 %    |
| Génie civil                                           |  41       |  2,23 %    |
| Génie électrique, électroniques                       |  12       |  0,65 %    |
+-------------------------------------------------------+-----------+------------+
| Total                                                 | 1 835     | 100,00 %   |
+-------------------------------------------------------+-----------+------------+
```

### 2.2 Anonymisation et Déontologie
Conformément aux directives de protection de la vie privée, aucune information nominative d'auteur n'est exposée dans le graphe RDF. Les 207 enseignants-chercheurs impliqués sont identifiés de manière pérenne et univoque par des pseudonymes numériques attribués par ProGRES (`ids_auteurs_anonymes`), rattachés au namespace d'entités `eg4aut:<ID>`.

---

## 3. Cartographie ProGRES vers OECD FORD et Thésaurus SKOS

### 3.1 Alignement des 45 Thématiques ProGRES
Une contribution majeure d'ÉLIORA réside dans la résolution de la classification ProGRES. Les 45 thématiques ont été systématiquement cartographiées vers la classification internationale OECD Fields of Research and Development (FORD) selon 4 niveaux de relations SKOS : `exactMatch`, `closeMatch`, `broadMatch` et `relatedMatch`.

Pour le Groupe 4, 10 libellés ProGRES ont été rattachés aux branches FORD 1 (Natural Sciences) et FORD 2 (Engineering and Technology) :
- *Sciences physiques* $\rightarrow$ `FORD 1.3` (Physical sciences, `skos:closeMatch`)
- *Mathématiques* $\rightarrow$ `FORD 1.1` (Mathematics, `skos:closeMatch`)
- *Statistiques et Probabilités* $\rightarrow$ `FORD 1.1` (Mathematics, `skos:broadMatch`)
- *Informatique et sciences de l'information* $\rightarrow$ `FORD 1.2` (Computer and information sciences, `skos:closeMatch`)
- *Chimie* $\rightarrow$ `FORD 1.4` (Chemical sciences, `skos:closeMatch`)
- *Sciences de la terre* $\rightarrow$ `FORD 1.5` (Earth and related environmental sciences, `skos:closeMatch`)
- *Science des matériaux* & *Materials Science* $\rightarrow$ `FORD 2.5` (Materials engineering, `skos:closeMatch`)
- *Génie civil* $\rightarrow$ `FORD 2.1` (Civil engineering, `skos:closeMatch`)
- *Génie électrique, électroniques* $\rightarrow$ `FORD 2.2` (Electrical, electronic, information engineering, `skos:closeMatch`)

### 3.2 Modélisation du Thésaurus SKOS (`thesaurus_g4.ttl`)
Le thésaurus SKOS développé adopte le schéma d'URI persistant `https://data.ujkz.bf/eliora/thesaurus/`. Il structure :
1. **Un schéma de disciplines (`elthes:DisciplineScheme`)** : comportant les 10 concepts racines du G4 avec métadonnées bilingues (`skos:prefLabel` en français et anglais), codes OECD FORD en `skos:notation`, notes d'application (`skos:scopeNote`) et alignements formels.
2. **Un schéma thématique (`elthes:TopicScheme`)** : intégrant 4 645 concepts sujets distincts, dont le Top 100 fait l'objet d'un enrichissement poly-hiérarchique (`skos:broader` / `skos:narrower`) et d'alignements multiréférentiels vers des thésaurus d'autorité :
   - *Mathématiques* : Mathematical Subject Classification (MSC2020)
   - *Informatique* : ACM Computing Classification System (CCS)
   - *Physique* : Physics Subject Headings (PhySH de l'APS)
   - *Chimie & Biologie* : Chemical Entities of Biological Interest (ChEBI)
   - *Grandeurs et Unités* : QUDT Quantity Kinds
   - *Géographie sahélienne* : GeoNames (ex. Burkina Faso, Sahel)

---

## 4. Ontologie Applicative OWL 2 et Génération du Graphe RDF

### 4.1 Architecture Ontologique Modulaire (`eliora_g4.ttl`)
Pour garantir l'interopérabilité sémantique externe, l'ontologie ÉLIORA réutilise de manière intensive les vocabulaires établis plutôt que de redéfinir des termes ad-hoc :
- **Dublin Core Terms (`dcterms`)** : `dcterms:title`, `dcterms:date`, `dcterms:creator`, `dcterms:relation`.
- **Bibliographic Ontology (`bibo`)** & **FaBiO** : `bibo:AcademicArticle`, `bibo:doi`, `bibo:issue`.
- **FOAF** & **W3C ORG** : `foaf:Person`, `org:Organization`.
- **SKOS** : `skos:Concept`, `skos:ConceptScheme`, `skos:broader`, `skos:closeMatch`.
- **Schema.org** : `schema:ScholarlyArticle`, `schema:author`.

### 4.2 Matérialisation du Graphe ÉLIORA-G4 (`graphe_g4.ttl`)
Le pipeline Python extrait et normalise l'ensemble des métadonnées du corpus. Chaque publication est instanciée avec son URI canonique `https://data.ujkz.bf/eliora/g4/publication/<ID>`, liée à ses auteurs anonymisés, à sa discipline pivot, à ses concepts sujets et à ses identifiants externes (DOI résolubles, URL de notices ProGRES).

Le graphe matérialisé totalise **57 579 triplets RDF** (incluant le thésaurus et l'ontologie), instanciant 1 835 articles, 207 chercheurs et 4 645 concepts sujets distincts.

---

## 5. Déploiement d'Infrastructure et Validation Expérimentale

### 5.1 Architecture Docker Multi-Plateforme
L'infrastructure de service repose sur Docker Compose et s'articule autour de trois composants interdépendants :
1. **Apache Jena Fuseki (v6.2.0)** : Moteur de stockage TDB2 natif, optimisé pour architectures ARM64 (Apple Silicon) et x86_64, fournissant les points d'accès SPARQL 1.1 Query, Update et Graph Store Protocol.
2. **Skosmos (v3.5)** : Navigateur et serveur d'API REST pour thésaurus SKOS, développé par la Bibliothèque nationale de Finlande, configuré pour interroger le graphe nommé `<https://data.ujkz.bf/eliora/thesaurus>` hébergé sur Fuseki.
3. **VocBench 3 / Semantic Turkey (v15.2.0)** : Plateforme collaborative avancée de gestion ontologique et terminologique.

### 5.2 Évaluation par Questions de Compétence SPARQL (QC1 à QC10)
Dix questions de compétence ont été formalisées en requêtes SPARQL 1.1 et exécutées directement contre le point d'accès HTTP de Fuseki :
- **QC1 (Mathématiques)** : Extraction des 480 publications en mathématiques pures et appliquées.
- **QC2 (Informatique & IA)** : Identification de 166 articles portant sur l'intelligence artificielle, l'apprentissage profond et la cybersécurité.
- **QC3 (Sciences physiques)** : Récupération des 538 articles en physique théorique, énergétique et science des matériaux.
- **QC4 (Chimie & Composés)** : Sélection des 262 articles de chimie et extraction de leurs 1 037 associations de mots-clés.
- **QC5 (Sciences de la Terre)** : Filtrage des 218 publications relatives à la géologie, à l'hydrologie et aux sols sahéliens.
- **QC6 (Génie civil & Électrique)** : Analyse des 53 contributions dans les domaines technologiques de l'ingénierie.
- **QC7 (Raisonnement hiérarchique translatif)** : Exploitation de la propriété transitive descendante `skos:broader*` pour regrouper sous le concept *Artificial Intelligence* l'ensemble des sous-concepts subordonnés (*Deep Learning*, *Neural Networks*, etc.), démontrant la puissance du raisonnement sémantique.
- **QC8 (Dynamique temporelle)** : Agrégation chronologique de la production scientifique par discipline sur la période 2014–2026.
- **QC9 & QC10 (Lacunes sémantiques)** : Détection automatisée des concepts locaux n'ayant pas d'équivalent exact dans les ontologies globales, mettant en évidence les termes spécifiques aux contextes sahéliens (pharmacopée traditionnelle, matériaux locaux comme la terre crue et latérite, climat soudano-sahélien).

```
Taux de succès des requêtes SPARQL sur Apache Jena Fuseki : 10 / 10 (100 %)
Temps moyen d'exécution par requête : < 45 ms
```

### 5.3 Validation SHACL, qSKOS et Audit FAIR
La conformité structurelle a été validée par un profil SHACL (`graph/shapes_g4.ttl`) exécuté avec **pySHACL** (`Conforms: True`, 0 violation sur l'ensemble du graphe), complété par un raisonnement OWL 2 RL (`owlrl`, 0 incohérence logique) et un contrôle **qSKOS** sur le thésaurus (`thesaurus/rapport_qskos.md` : 110 concepts, 0 orphelin, 0 cycle hiérarchique). L'ontologie est documentée en HTML via **pyLODE** (`ontology/doc/index.html`).

L'évaluation des principes FAIR (Findable, Accessible, Interoperable, Reusable) conduit à un score global de **92 %** :
- **Trouvable (F - 95 %)** : Identifiants pérennes (URIs HTTP, DOIs), métadonnées DCAT et Schema.org JSON-LD pour les moteurs d'indexation.
- **Accessible (A - 90 %)** : Protocole ouvert SPARQL 1.1 over HTTP, interface visuelle Skosmos, exports Turtle standardisés.
- **Interopérable (I - 90 %)** : Réutilisation stricte de W3C RDF, OWL 2, SKOS, DCTERMS, BIBO et alignement explicite sur OECD FORD.
- **Réutilisable (R - 92 %)** : Licence documentée CC-BY 4.0, provenance ProGRES traçable, assertions déontologiques explicites.

---

## 6. Analyse des Résultats et Discussion

### 6.1 Taux de Couverture des Vocabulaires Internationaux
L'évaluation systématique du Top 100 des mots-clés scientifiques (`thesaurus/tableau_couverture_g4.csv`) montre que **35 %** (35/100) des concepts les plus fréquents bénéficient d'ores et déjà d'un alignement formel vérifié par URI officielle vers les référentiels internationaux (MSC2020 : 10, ACM CCS : 5, PhySH : 5, QUDT : 3, UNESCO : 3, IEEE : 3, ChEBI : 2, IUPAC Gold Book : 2, GeoNames : 1, CGI/GeoSciML : 1), répartis en `skos:exactMatch` (71,4 %), `skos:closeMatch` (17,1 %) et `skos:broadMatch` (11,4 %).

L'analyse qualitative des **65 %** de termes restants (`thesaurus/analyse_mots_cles_non_couverts.md`) met en lumière trois singularités structurelles :
1. **Spécificités environnementales, matériaux locaux et technologies frugales** : des termes fréquents tels que *local materials*, *solar cooker*, *jatropha oil* ou *clay* reflètent une recherche appliquée sahélienne peu couverte par les ontologies disciplinaires occidentales (PhySH, IEEE), nécessitant un croisement avec GeoNames, CGI/GeoSciML et AGROVOC.
2. **Granularité des méthodes numériques** : des méthodes fortement étudiées à l'UJKZ (*SBA method*, *Adomian decomposition method*, *Leray-Lions operator*) n'ont pas d'identifiant propre dans MSC2020 et requièrent un rattachement hiérarchique large (`skos:broadMatch`).
3. **Asymétrie linguistique et bruit lexical** : la totalité du Top 100 est indexée en anglais (`@en`), tandis que les notices francophones et les variantes orthographiques (*modeling* / *modelling*) nécessitent le maintien d'un thésaurus SKOS bilingue et l'usage de `skos:altLabel`.

---

## 7. Conclusion et Perspectives

Le projet ÉLIORA-G4 démontre la viabilité technique et méthodologique de la rétro-ingénierie sémantique appliquée aux systèmes d'information de recherche universitaires africains. En dotant l'Université Joseph Ki-Zerbo d'un thésaurus SKOS robuste aligné sur OECD FORD, d'une ontologie OWL 2 modulaire et d'une infrastructure de consultation opérationnelle sous Apache Jena Fuseki et Skosmos, ce travail offre un pont concret entre la production scientifique locale et les graphes de la science ouverte mondiale.

Les perspectives immédiates concernent l'extension du modèle aux autres groupes thématiques de l'université (G1 Sciences humaines, G2 Sciences juridiques et politiques, G3 Sciences de la santé), l'interconnexion automatisée avec les référentiels d'auteurs internationaux (ORCID, ROR) et la fédération du point d'accès SPARQL avec Wikidata et OpenAlex.

---

## Remerciements
Ce travail a été réalisé au sein du Master 2 ILSII de l'Université Joseph Ki-Zerbo dans le cadre de l'initiative de valorisation sémantique des données de la recherche universitaire ProGRES / ÉLIORA.

---

## Références Bibliographiques

1. **Bizer, C., Heath, T., Berners-Lee, T.**: Linked Data - The Story So Far. *International Journal on Semantic Web and Information Systems* 5(3), 1–22 (2009).
2. **Wilkinson, M.D., et al.**: The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data* 3, 160018 (2016).
3. **OECD**: *Revised Field of Science and Technology (FOS) Classification in the Frascati Manual*. OECD Publishing, Paris (2007).
4. **W3C**: *SKOS Simple Knowledge Organization System Reference*. W3C Recommendation (2009). https://www.w3.org/TR/skos-reference/
5. **W3C**: *OWL 2 Web Ontology Language Document Overview*. W3C Recommendation (2012). https://www.w3.org/TR/owl2-overview/
6. **Suominen, O., et al.**: Publishing SKOS Vocabularies with Skosmos. In: *Semantic Web Evaluation Challenge*, pp. 45–54. Springer, Cham (2015).
7. **D'Arcus, B., Giasson, F.**: *Bibliographic Ontology Specification (BIBO)*. (2009). http://bibliontology.com/
8. **Peroni, S., Shotton, D.**: FaBiO and CiTO: Ontologies for publishing and referencing. *Journal of Biomedical Semantics* 3(S1), S7 (2012).
9. **Knublauch, H., Kontokostas, D.**: *Shapes Constraint Language (SHACL)*. W3C Recommendation (2017). https://www.w3.org/TR/shacl/
10. **OpenAlex**: An open and comprehensive catalog of the global research system. *arXiv:2205.01833* (2022).

