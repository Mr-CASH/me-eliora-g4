#!/usr/bin/env python3
"""
Contrôle qualité qSKOS / Skosify sur thesaurus/thesaurus_g4.ttl
et génération des tables d'alignement et de couverture (Livrables 5 et 7).
"""

import csv
from collections import Counter, defaultdict
import rdflib
from rdflib.namespace import SKOS, RDF

def identify_resource(uri):
    u = str(uri)
    if "mathscinet.ams.org" in u or "zbmath.org" in u:
        return "MSC2020"
    if "dl.acm.org" in u:
        return "ACM CCS 2012"
    if "physh.aps.org" in u:
        return "PhySH"
    if "purl.obolibrary.org/obo/CHEBI_" in u:
        return "ChEBI"
    if "goldbook" in u:
        return "IUPAC Gold Book"
    if "qudt.org" in u:
        return "QUDT"
    if "geonames.org" in u:
        return "GeoNames"
    if "geosciml.org" in u:
        return "CGI / GeoSciML"
    if "unesco.org" in u:
        return "UNESCO Thesaurus"
    if "technav.ieee.org" in u:
        return "IEEE Thesaurus"
    if "oecd.org" in u:
        return "OECD FORD"
    return "Autre"

def detect_cycles(broader_map):
    visited = {}
    cycles = []
    def dfs(node, path):
        visited[node] = 1
        for parent in broader_map.get(node, []):
            if visited.get(parent) == 1:
                cycles.append((node, parent, path + [parent]))
            elif visited.get(parent, 0) == 0:
                dfs(parent, path + [parent])
        visited[node] = 2

    for n in list(broader_map.keys()):
        if visited.get(n, 0) == 0:
            dfs(n, [n])
    return cycles

def main():
    g = rdflib.Graph()
    g.parse("thesaurus/thesaurus_g4.ttl", format="turtle")

    concepts = list(g.subjects(RDF.type, SKOS.Concept))
    schemes = list(g.subjects(RDF.type, SKOS.ConceptScheme))

    # 1. qSKOS checks
    orphans = []
    no_pref_label = []
    dup_pref_labels = []
    missing_lang_tags = []
    broader_map = defaultdict(list)

    pref_label_index = defaultdict(list)  # (scheme, lang, label) -> [concepts]

    for c in concepts:
        in_schemes = list(g.objects(c, SKOS.inScheme))
        top_of = list(g.objects(c, SKOS.topConceptOf))
        broaders = list(g.objects(c, SKOS.broader))
        narrowers = list(g.objects(c, SKOS.narrower))

        if not in_schemes and not top_of:
            orphans.append(str(c))

        for b in broaders:
            broader_map[str(c)].append(str(b))

        prefs = list(g.objects(c, SKOS.prefLabel))
        if not prefs:
            no_pref_label.append(str(c))

        langs_seen = Counter()
        for lbl in prefs:
            if isinstance(lbl, rdflib.Literal):
                if not lbl.language:
                    missing_lang_tags.append((str(c), str(lbl)))
                else:
                    langs_seen[lbl.language] += 1
                    for s in in_schemes:
                        pref_label_index[(str(s), lbl.language, str(lbl).lower())].append(str(c))
        for lang, cnt in langs_seen.items():
            if cnt > 1:
                dup_pref_labels.append((str(c), lang, cnt))

    ambiguous_labels = {k: v for k, v in pref_label_index.items() if len(set(v)) > 1}
    cycles = detect_cycles(broader_map)

    # Write rapport_qskos.md
    with open("thesaurus/rapport_qskos.md", "w", encoding="utf-8") as f:
        f.write("# Rapport de Contrôle Qualité SKOS (qSKOS / Skosify) — ÉLIORA-G4\n\n")
        f.write(f"- **Fichier analysé :** `thesaurus/thesaurus_g4.ttl`\n")
        f.write(f"- **Triplets RDF :** {len(g)}\n")
        f.write(f"- **Schémas de concepts (`skos:ConceptScheme`) :** {len(schemes)}\n")
        f.write(f"- **Concepts totaux (`skos:Concept`) :** {len(concepts)}\n\n")
        f.write("## Résultats des vérifications structurelles\n\n")
        f.write("| Critère qSKOS / Skosify | Résultat mesuré | Statut |\n")
        f.write("|---|---:|:---:|\n")
        f.write(f"| Concepts orphelins (sans `skos:inScheme` ni `skos:topConceptOf`) | {len(orphans)} | {'✅ Conforme' if len(orphans)==0 else '⚠️ À corriger'} |\n")
        f.write(f"| Concepts sans `skos:prefLabel` | {len(no_pref_label)} | {'✅ Conforme' if len(no_pref_label)==0 else '⚠️ À corriger'} |\n")
        f.write(f"| `skos:prefLabel` multiples dans une même langue sur un concept | {len(dup_pref_labels)} | {'✅ Conforme' if len(dup_pref_labels)==0 else '⚠️ À corriger'} |\n")
        f.write(f"| Libellés sans balise de langue (`@fr`/`@en`) | {len(missing_lang_tags)} | {'✅ Conforme' if len(missing_lang_tags)==0 else '⚠️ À corriger'} |\n")
        f.write(f"| Cycles hiérarchiques (`skos:broader` transitif) | {len(cycles)} | {'✅ Conforme' if len(cycles)==0 else '⚠️ À corriger'} |\n")
        f.write(f"| Collisions de `skos:prefLabel` entre concepts distincts d'un même schéma | {len(ambiguous_labels)} | {'✅ Conforme' if len(ambiguous_labels)==0 else 'ℹ️ Homonymie documentée'} |\n")

    # 2. Alignments and Coverage tables
    # Load frequencies & language from data/top_100_mots_cles_g4.csv
    top100_meta = {}
    with open("data/top_100_mots_cles_g4.csv", "r", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            kw = r["mot_cle_normalise"].strip().lower()
            top100_meta[kw] = r

    # Load all keyword languages from data/mots_cles_publications_g4.csv
    kw_langs = defaultdict(Counter)
    with open("data/mots_cles_publications_g4.csv", "r", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            kw = r["mot_cle_normalise"].strip().lower()
            lang = r.get("langue_auto", "").strip() or "inconnu"
            kw_langs[kw][lang] += 1

    match_preds = [
        ("exactMatch", SKOS.exactMatch),
        ("closeMatch", SKOS.closeMatch),
        ("broadMatch", SKOS.broadMatch),
        ("narrowMatch", SKOS.narrowMatch),
    ]

    topic_scheme = rdflib.URIRef("https://data.ujkz.bf/eliora/thesaurus/TopicScheme")
    topic_concepts = [c for c in concepts if (c, SKOS.inScheme, topic_scheme) in g]

    alignments_rows = []
    res_counter = Counter()
    rel_counter = Counter()
    lang_aligned = Counter()
    lang_total = Counter()

    for c in topic_concepts:
        pref_literals = list(g.objects(c, SKOS.prefLabel))
        label = str(pref_literals[0]) if pref_literals else str(c).split("/")[-1]
        lang_mode = pref_literals[0].language if (pref_literals and pref_literals[0].language) else "en"
        kw_key = label.lower().strip()
        meta = top100_meta.get(kw_key, {})
        freq = meta.get("frequence", "")
        lang_total[lang_mode] += 1

        matches_found = []
        for rel_name, pred in match_preds:
            for target in g.objects(c, pred):
                res = identify_resource(target)
                matches_found.append((rel_name, str(target), res))
                res_counter[res] += 1
                rel_counter[rel_name] += 1

        if matches_found:
            lang_aligned[lang_mode] += 1
            for rel_name, target, res in matches_found:
                alignments_rows.append({
                    "concept_uri": str(c),
                    "mot_cle": label,
                    "langue": lang_mode,
                    "frequence": freq,
                    "relation_skos": f"skos:{rel_name}",
                    "ressource_cible": res,
                    "uri_cible": target,
                    "statut": "aligné"
                })
        else:
            alignments_rows.append({
                "concept_uri": str(c),
                "mot_cle": label,
                "langue": lang_mode,
                "frequence": freq,
                "relation_skos": "",
                "ressource_cible": "",
                "uri_cible": "",
                "statut": "non_aligné"
            })

    with open("thesaurus/alignements_g4.csv", "w", encoding="utf-8", newline="") as f:
        fieldnames = ["concept_uri", "mot_cle", "langue", "frequence", "relation_skos", "ressource_cible", "uri_cible", "statut"]
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(alignments_rows)

    total_topics = len(topic_concepts)
    aligned_topics = sum(1 for r in set(x["concept_uri"] for x in alignments_rows if x["statut"] == "aligné"))
    pct_aligned = round(100 * aligned_topics / total_topics, 2) if total_topics else 0

    with open("thesaurus/tableau_couverture_g4.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["dimension", "categorie", "nombre_concepts", "total_base", "taux_couverture_%"])
        w.writerow(["Global Top 100", "Concepts alignés (toutes relations)", aligned_topics, total_topics, pct_aligned])
        w.writerow(["Global Top 100", "Concepts non alignés", total_topics - aligned_topics, total_topics, round(100 - pct_aligned, 2)])
        for res, cnt in res_counter.most_common():
            w.writerow(["Par ressource", res, cnt, total_topics, round(100 * cnt / total_topics, 2)])
        for rel, cnt in rel_counter.most_common():
            w.writerow(["Par relation SKOS", f"skos:{rel}", cnt, aligned_topics, round(100 * cnt / aligned_topics, 2) if aligned_topics else 0])
        for lg, tot in lang_total.most_common():
            al = lang_aligned[lg]
            w.writerow(["Par langue (auto)", lg, al, tot, round(100 * al / tot, 2) if tot else 0])

    print(f"qSKOS OK: {len(concepts)} concepts, {len(orphans)} orphelins, {len(cycles)} cycles.")
    print(f"Alignements Top 100: {aligned_topics}/{total_topics} ({pct_aligned}%)")
    print("Ressources:", dict(res_counter))
    print("Relations:", dict(rel_counter))
    print("Langues:", {k: f"{lang_aligned[k]}/{v}" for k, v in lang_total.items()})

if __name__ == "__main__":
    main()
