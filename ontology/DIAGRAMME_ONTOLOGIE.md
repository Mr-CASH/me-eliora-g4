# Diagramme Conceptuel et Documentation de l'Ontologie ÉLIORA G4

**Ontologie :** `https://data.ujkz.bf/ontology/eliora#`  
**Préfixe :** `eliora:`  
**Version :** 1.0.0  
**Licence :** CC BY 4.0  

---

## 1. Diagramme de Classes et Relations (Mermaid)

```mermaid
classDiagram
    direction TB

    class Publication {
        +xsd:integer progresId
        +xsd:string title
        +xsd:gYear publicationYear
        +xsd:string articleDoi
        +xsd:anyURI articleUrl
        +xsd:anyURI progresRecordUrl
        +xsd:string journalReference
        +xsd:string abstract
    }

    class Author {
        +xsd:string anonymizedId
        +rdfs:label label
    }

    class Discipline {
        +skos:prefLabel prefLabel
        +skos:notation fordCode
        +skos:scopeNote scopeNote
    }

    class Topic {
        +skos:prefLabel prefLabel
        +skos:altLabel altLabel
        +xsd:integer frequency
    }

    class SpatialEntity {
        +rdfs:label placeName
        +gn:geonamesId geonameId
    }

    class PhysicalQuantity {
        +qudt:quantityKind kind
    }

    class Institution {
        +rdfs:label name
    }

    class Laboratory {
        +rdfs:label labName
    }

    %% Relations d'héritage externe (subClassOf)
    Publication --|> bibo_AcademicArticle : subClassOf
    Publication --|> schema_ScholarlyArticle : subClassOf
    Author --|> foaf_Person : subClassOf
    Discipline --|> skos_Concept : subClassOf
    Topic --|> skos_Concept : subClassOf
    SpatialEntity --|> dcterms_Location : subClassOf
    PhysicalQuantity --|> qudt_QuantityKind : subClassOf
    Institution --|> org_FormalOrganization : subClassOf
    Laboratory --|> org_OrganizationalUnit : subClassOf

    %% Relations d'objet locales
    Publication --> Discipline : eliora:hasDiscipline
    Publication --> Topic : eliora:hasKeyword
    Publication --> Author : eliora:hasAuthor
    Publication --> SpatialEntity : eliora:hasSpatialCoverage
    Author --> Laboratory : eliora:affiliatedWith
    Laboratory --> Institution : org:unitOf

    %% Mappings externes
    Discipline --> OECD_FORD : skos:closeMatch / broadMatch
    Topic --> MSC2020 : skos:exactMatch / broadMatch
    Topic --> ACM_CCS : skos:exactMatch / closeMatch
    Topic --> PhySH : skos:exactMatch / closeMatch
    Topic --> ChEBI : skos:exactMatch
    Topic --> QUDT : skos:exactMatch
    Topic --> Topic : skos:broader / narrower
```

---

## 2. Dictionnaire des Termes et Propriétés

| Propriété | Type | Domaine | Portée (Range) | Vocabulaire réutilisé / Alignement |
|---|---|---|---|---|
| `eliora:hasDiscipline` | ObjectProperty | `eliora:Publication` | `eliora:Discipline` | `dcterms:subject` |
| `eliora:hasKeyword` | ObjectProperty | `eliora:Publication` | `eliora:Topic` | `dcterms:subject` |
| `eliora:hasAuthor` | ObjectProperty | `eliora:Publication` | `eliora:Author` | `dcterms:creator` |
| `eliora:hasSpatialCoverage` | ObjectProperty | `eliora:Publication` | `eliora:SpatialEntity` | `dcterms:spatial` |
| `eliora:affiliatedWith` | ObjectProperty | `eliora:Author` | `org:Organization` | `org:memberOf` |
| `eliora:mappedToFord` | ObjectProperty | `eliora:Discipline` | `skos:Concept` | `skos:mappingRelation` |
| `eliora:progresId` | DatatypeProperty | `eliora:Publication` | `xsd:integer` | `dcterms:identifier` (Fonctionnelle) |
| `eliora:anonymizedId` | DatatypeProperty | `eliora:Author` | `xsd:string` | `dcterms:identifier` (Fonctionnelle, motif `^[0-9]+$`) |
| `eliora:publicationYear` | DatatypeProperty | `eliora:Publication` | `xsd:gYear` | `dcterms:date` |
| `eliora:articleDoi` | DatatypeProperty | `eliora:Publication` | `xsd:string` | `bibo:doi` |
| `eliora:articleUrl` | DatatypeProperty | `eliora:Publication` | `xsd:anyURI` | `bibo:uri` |
| `eliora:journalReference` | DatatypeProperty | `eliora:Publication` | `xsd:string` | `bibo:issue` |
| `eliora:abstract` | DatatypeProperty | `eliora:Publication` | `xsd:string` | `dcterms:abstract` |

