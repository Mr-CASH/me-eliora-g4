#!/usr/bin/env python3
"""
Génération reproductible du graphe RDF ÉLIORA G4
À partir des exports nettoyés et anonymisés :
  - outputs/publications_g4_nettoyees_anonymisees.csv
  - outputs/mots_cles_publications_g4.csv
  - outputs/discipline_progres_to_oecd_ford.csv

Sortie : graph/graphe_g4.ttl
"""

import csv
import re
import html
import unicodedata

def slugify(text):
    text = unicodedata.normalize('NFKD', text).encode('ASCII', 'ignore').decode('utf-8')
    text = text.lower().strip()
    text = re.sub(r'[^a-z0-9]+', '_', text).strip('_')
    return text if text else 'term'

def escape_ttl_string(val):
    if not val:
        return ''
    # Escape backslashes first, then quotes
    val = val.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\r', '')
    return val

def main():
    print("Chargement des données sources...")
    
    # 1. Charger les disciplines G4
    with open('outputs/discipline_progres_to_oecd_ford.csv', 'r', encoding='utf-8-sig') as f:
        ford_all = list(csv.DictReader(f))
        disc_map = {r['thematique_progres']: r for r in ford_all}

    # 2. Charger les mots-clés par publication
    kw_by_pub = {}
    distinct_keywords = {}
    with open('outputs/mots_cles_publications_g4.csv', 'r', encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            pid = r['id_progres']
            kw_norm = r['mot_cle_normalise'].strip()
            kw_raw = r['mot_cle'].strip()
            if pid not in kw_by_pub:
                kw_by_pub[pid] = []
            kw_by_pub[pid].append((kw_norm, kw_raw))
            if kw_norm not in distinct_keywords:
                distinct_keywords[kw_norm] = kw_raw

    print(f"Associations mots-clés chargées pour {len(kw_by_pub)} publications.")

    # 3. Charger les publications
    with open('outputs/publications_g4_nettoyees_anonymisees.csv', 'r', encoding='utf-8-sig') as f:
        publications = list(csv.DictReader(f))

    print(f"Publications chargées : {len(publications)}")

    # 4. Écrire le graphe RDF en Turtle
    output_path = 'graph/graphe_g4.ttl'
    authors_emitted = set()

    with open(output_path, 'w', encoding='utf-8') as out:
        # En-têtes et préfixes
        out.write("""@prefix : <https://data.ujkz.bf/eliora/g4/> .
@prefix eg4: <https://data.ujkz.bf/eliora/g4/> .
@prefix eg4pub: <https://data.ujkz.bf/eliora/g4/publication/> .
@prefix eg4aut: <https://data.ujkz.bf/eliora/g4/author/> .
@prefix eliora: <https://data.ujkz.bf/ontology/eliora#> .
@prefix elthes: <https://data.ujkz.bf/eliora/thesaurus/> .
@prefix eldis: <https://data.ujkz.bf/eliora/thesaurus/discipline/> .
@prefix eltop: <https://data.ujkz.bf/eliora/thesaurus/topic/> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix dc: <http://purl.org/dc/elements/1.1/> .
@prefix bibo: <http://purl.org/ontology/bibo/> .
@prefix fabio: <http://purl.org/spar/fabio/> .
@prefix schema: <https://schema.org/> .
@prefix foaf: <http://xmlns.com/foaf/0.1/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix gn: <https://sws.geonames.org/> .

# Métadonnées du jeu de données RDF
<https://data.ujkz.bf/eliora/g4> a schema:Dataset ;
    dcterms:title "Graphe RDF des publications ÉLIORA — Groupe 4 (Sciences exactes et ingénierie)"@fr ;
    dcterms:description "Données bibliographiques structurées des 1 835 publications du Groupe 4 de l'Université Joseph Ki-Zerbo extraites de ProGRES, enrichies d'alignements sémantiques vers OECD FORD et les thésaurus scientifiques."@fr ;
    dcterms:publisher "Université Joseph Ki-Zerbo" ;
    dcterms:license <https://creativecommons.org/licenses/by/4.0/> ;
    dcterms:created "2026-11-11"^^xsd:date .

""")

        triple_count = 5

        # Écriture des publications
        for pub in publications:
            pid = pub['id_progres']
            pub_uri = f"eg4pub:{pid}"
            titre = escape_ttl_string(pub['titre'])
            annee = pub['annee'].strip()
            revue = escape_ttl_string(pub['revue_volume_pages'])
            doi = pub['doi'].strip()
            lien = pub['lien_article'].strip()
            url_fiche = pub['url_fiche'].strip()
            disc = pub['discipline_progres'].strip()
            resume = escape_ttl_string(pub['resume'])
            anon_authors = [a.strip() for a in pub['ids_auteurs_anonymes'].split(';') if a.strip()]

            out.write(f"\n{pub_uri} a eliora:Publication, bibo:AcademicArticle, schema:ScholarlyArticle ;\n")
            out.write(f'    eliora:progresId {pid} ;\n')
            out.write(f'    dcterms:title "{titre}" ;\n')
            triple_count += 3

            if annee:
                out.write(f'    eliora:publicationYear "{annee}"^^xsd:gYear ;\n')
                out.write(f'    dcterms:date "{annee}"^^xsd:gYear ;\n')
                triple_count += 2

            if revue:
                out.write(f'    eliora:journalReference "{revue}" ;\n')
                out.write(f'    bibo:issue "{revue}" ;\n')
                triple_count += 2

            if doi:
                out.write(f'    eliora:articleDoi "{doi}" ;\n')
                out.write(f'    bibo:doi "{doi}" ;\n')
                triple_count += 2

            if lien and (lien.startswith('http://') or lien.startswith('https://')):
                # Validate URI format
                lien_clean = lien.replace(' ', '%20').replace('<', '%3C').replace('>', '%3E')
                out.write(f'    eliora:articleUrl <{lien_clean}> ;\n')
                triple_count += 1

            if url_fiche:
                out.write(f'    eliora:progresRecordUrl <{url_fiche}> ;\n')
                triple_count += 1

            if disc:
                disc_slug = slugify(disc)
                out.write(f'    eliora:hasDiscipline eldis:{disc_slug} ;\n')
                triple_count += 1

            # Auteurs pseudonymisés
            for aid in anon_authors:
                out.write(f'    eliora:hasAuthor eg4aut:{aid} ;\n')
                triple_count += 1

            # Mots-clés associés
            pub_kws = kw_by_pub.get(pid, [])
            for kw_norm, kw_raw in pub_kws:
                kw_slug = slugify(kw_norm)
                out.write(f'    eliora:hasKeyword eltop:{kw_slug} ;\n')
                triple_count += 1
                # Couverture spatiale pour Burkina Faso ou Afrique de l'Ouest
                if 'burkina' in kw_norm:
                    out.write(f'    eliora:hasSpatialCoverage <https://sws.geonames.org/2361809/> ;\n')
                    triple_count += 1

            if resume:
                out.write(f'    dcterms:abstract "{resume}" ;\n')
                triple_count += 1

            out.write('    rdfs:isDefinedBy <https://data.ujkz.bf/eliora/g4> .\n')
            triple_count += 1

            # Émettre les auteurs
            for aid in anon_authors:
                if aid not in authors_emitted:
                    authors_emitted.add(aid)

        # Écriture des entités auteurs pseudonymisés
        out.write("\n# Entités Auteurs Pseudonymisés\n")
        for aid in sorted(authors_emitted, key=lambda x: int(x) if x.isdigit() else x):
            out.write(f'eg4aut:{aid} a eliora:Author, foaf:Person ;\n')
            out.write(f'    eliora:anonymizedId "{aid}" ;\n')
            out.write(f'    rdfs:label "Auteur pseudonymisé #{aid}"@fr .\n\n')
            triple_count += 3

        # Écriture des entités concepts thématiques (hors top 100 déjà dans thesaurus)
        out.write("\n# Définitions minimales des concepts thématiques\n")
        for kw_norm, kw_raw in sorted(distinct_keywords.items()):
            kw_slug = slugify(kw_norm)
            kw_esc = escape_ttl_string(kw_raw)
            out.write(f'eltop:{kw_slug} a eliora:Topic, skos:Concept ;\n')
            out.write(f'    skos:prefLabel "{kw_esc}" ;\n')
            out.write(f'    skos:inScheme elthes:TopicScheme .\n\n')
            triple_count += 3

    print(f"Génération terminée avec succès !")
    print(f"Fichier généré : {output_path}")
    print(f"Nombre d'auteurs distincts : {len(authors_emitted)}")
    print(f"Nombre de concepts thématiques distincts : {len(distinct_keywords)}")
    print(f"Estimation du nombre de triplets RDF : {triple_count}")

if __name__ == '__main__':
    main()
