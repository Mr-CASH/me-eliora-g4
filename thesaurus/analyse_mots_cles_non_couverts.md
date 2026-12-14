# Analyse des Alignements et des Mots-Clés Non Couverts — ÉLIORA-G4

**Livrable 5 :** Analyse quantitative de la couverture des vocabulaires internationaux sur le Top 100 du Groupe 4 et étude qualitative des termes non couverts (*« Que manque-t-il aux référentiels internationaux ? »*).

---

## 1. Synthèse Quantitative de la Couverture (Top 100 G4)

Sur les **100 concepts thématiques les plus fréquents** du corpus ProGRES G4 (`thesaurus/thesaurus_g4.ttl`), **35 concepts (35,0 %)** disposent d'un alignement formel vérifié par URI vers des référentiels internationaux, tandis que **65 concepts (65,0 %)** restent à ce stade sans URI externe validée (cf. [`thesaurus/alignements_g4.csv`](alignements_g4.csv) et [`thesaurus/tableau_couverture_g4.csv`](tableau_couverture_g4.csv)).

### Répartition par ressource internationale mobilisée
| Ressource | Concepts alignés | Part du Top 100 |
|---|---:|---:|
| **MSC2020** (Mathématiques) | 10 | 10,0 % |
| **ACM CCS 2012** (Informatique) | 5 | 5,0 % |
| **PhySH** (Physique) | 5 | 5,0 % |
| **QUDT** (Grandeurs physiques) | 3 | 3,0 % |
| **UNESCO Thesaurus** (Transversal FR/EN) | 3 | 3,0 % |
| **IEEE Thesaurus** (Génie électrique / Télécoms) | 3 | 3,0 % |
| **IUPAC Gold Book** (Terminologie chimique) | 2 | 2,0 % |
| **ChEBI** (Entités chimiques) | 2 | 2,0 % |
| **GeoNames** (Lieux) | 1 | 1,0 % |
| **CGI / GeoSciML** (Géosciences) | 1 | 1,0 % |

### Répartition par type de relation SKOS (sur les 35 alignés)
- **`skos:exactMatch`** : 25 concepts (**71,4 %** des alignés)
- **`skos:closeMatch`** : 6 concepts (**17,1 %** des alignés)
- **`skos:broadMatch`** : 4 concepts (**11,4 %** des alignés)

### Répartition linguistique et méthode d'annotation
- Tous les libellés du Top 100 (`TopicScheme`) sont rédigés en anglais (`@en`, 100 %), reflétant l'usage des revues internationales indexées en sciences exactes et ingénierie, tandis que le schéma des disciplines (`DisciplineScheme`) est intégralement bilingue (`@fr` et `@en`, 10/10 disciplines).
- **Note méthodologique sur l'accord inter-annotateurs (Kappa de Cohen) :** Le pré-alignement des 35 termes vérifiés a été validé manuellement par un annotateur unique appuyé par des requêtes sur les API/portails officiels. Une campagne de double annotation indépendante sur un échantillon de 200 mots-clés est planifiée pour calculer un Kappa de Cohen formel (cf. plan d'amélioration du rapport FAIR).

---

## 2. Que Manque-t-il aux Référentiels Internationaux ? (Analyse des 65 Termes Non Alignés)

L'examen des 65 termes restants de `thesaurus/alignements_g4.csv` met en évidence **quatre catégories d'écarts structurels** :

1. **Matériaux locaux et technologies adaptées au contexte sahélien :**
   Des termes très fréquents dans le corpus UJKZ tels que *local materials* (9), *solar cooker* (7), *jatropha oil* (6), *vegetable oil* (7) ou *clay* (7) reflètent une recherche appliquée orientée vers la valorisation des ressources locales et les énergies renouvelables domestiques. Les grandes ontologies disciplinaires occidentales (PhySH, IEEE) modélisent les dispositifs industriels standardisés mais couvrent peu les technologies frugales ou les agro-carburants locaux comme l'huile de *Jatropha curcas* (qui nécessite un croisement avec AGROVOC / NCBI Taxonomy).

2. **Méthodes numériques et opérateurs mathématiques spécifiques :**
   Le corpus mathématiques de l'UJKZ est fortement spécialisé en analyse non-linéaire (EDP, équations intégro-différentielles). Des termes précis comme *sba method* (9 — méthode SBA développée et très utilisée en Afrique de l'Ouest pour les EDP), *adomian decomposition method* (6), *leray-lions operator* (9), *generalized lebesgue-sobolev spaces* (9) ou *gerber-shiu functions* (8) sont trop granulaires pour posséder un identifiant propre dans MSC2020 (qui s'arrête au niveau de la branche, ex. `35J60` ou `65Mxx`), imposant le recours à `skos:broadMatch` plutôt qu'à `skos:exactMatch`.

3. **Termes méthodologiques génériques et bruit de mots-clés d'auteurs :**
   Les mots-clés libres saisis dans ProGRES incluent des descripteurs génériques non discriminants (*modeling* 16, *modelling* 10, *characterization* 14, *performance* 13, *optimization* 12, *experimental study* 7, *design* 6), ainsi que des variantes orthographiques (*modeling* vs *modelling*, *adomian method* vs *adomian decomposition method*). Ces termes nécessitent une fusion par `skos:altLabel` plutôt qu'un alignement externe direct.

4. **Asymétrie linguistique Français / Anglais :**
   Bien que le Top 100 soit majoritairement anglophone, de nombreuses notices ProGRES (notamment en génie civil et géosciences) comportent des mots-clés ou résumés en français absents des référentiels MSC2020, PhySH ou ACM CCS (exclusivement anglophones). L'ajout d'étiquettes bilingues et le recours à l'UNESCO Thesaurus ou Wikidata restent indispensables pour assurer la découvrabilité francophone.
