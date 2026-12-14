# Rapport de Contrôle Qualité SKOS (qSKOS / Skosify) — ÉLIORA-G4

- **Fichier analysé :** `thesaurus/thesaurus_g4.ttl`
- **Triplets RDF :** 877
- **Schémas de concepts (`skos:ConceptScheme`) :** 3
- **Concepts totaux (`skos:Concept`) :** 110

## Résultats des vérifications structurelles

| Critère qSKOS / Skosify | Résultat mesuré | Statut |
|---|---:|:---:|
| Concepts orphelins (sans `skos:inScheme` ni `skos:topConceptOf`) | 0 | ✅ Conforme |
| Concepts sans `skos:prefLabel` | 0 | ✅ Conforme |
| `skos:prefLabel` multiples dans une même langue sur un concept | 0 | ✅ Conforme |
| Libellés sans balise de langue (`@fr`/`@en`) | 0 | ✅ Conforme |
| Cycles hiérarchiques (`skos:broader` transitif) | 0 | ✅ Conforme |
| Collisions de `skos:prefLabel` entre concepts distincts d'un même schéma | 4 | ℹ️ Homonymie documentée |
