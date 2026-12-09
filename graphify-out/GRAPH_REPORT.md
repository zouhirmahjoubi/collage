# Graph Report - sources  (2026-11-23)

## Corpus Check
- Corpus is ~2,823 words - fits in a single context window. You may not need a graph.

## Summary
- 29 nodes · 53 edges · 6 communities
- Extraction: 75% EXTRACTED · 23% INFERRED · 2% AMBIGUOUS · INFERRED: 12 edges (avg confidence: 0.86)
- Token cost: 212,013 input · 0 output

## Community Hubs (Navigation)
- Opérations sur les puissances
- Source et puissances de 10
- Définition d'une puissance
- Notation scientifique
- Base, signe et priorité
- Exposant et parité

## God Nodes (most connected - your core abstractions)
1. `Puissance d'un nombre relatif` - 13 edges
2. `Opérations sur les puissances` - 8 edges
3. `Notation scientifique` - 7 edges
4. `Signe d'une puissance` - 6 edges
5. `Exposant négatif` - 6 edges
6. `Produit de deux puissances de même base` - 5 edges
7. `Produit de deux puissances de même exposant` - 5 edges
8. `Quotient de deux puissances de même base` - 4 edges
9. `Puissance d'une puissance` - 4 edges
10. `Puissance de 10` - 4 edges

## Surprising Connections (you probably didn't know these)
- `Exposant négatif` --conceptually_related_to--> `Puissance d'un nombre relatif`  [AMBIGUOUS]
  puissances-1apic-p57-66.pdf → puissances-1apic-p57-66.pdf  _Bridges community 2 → community 0_
- `Propriété (-a)^n = a^n (n pair)` --conceptually_related_to--> `Signe d'une puissance`  [INFERRED]
  puissances-1apic-p57-66.pdf → puissances-1apic-p57-66.pdf  _Bridges community 4 → community 5_
- `Puissance de 10` --conceptually_related_to--> `Produit de deux puissances de même base`  [INFERRED]
  puissances-1apic-p57-66.pdf → puissances-1apic-p57-66.pdf  _Bridges community 0 → community 1_
- `Puissance d'un nombre relatif` --references--> `Base d'une puissance`  [EXTRACTED]
  puissances-1apic-p57-66.pdf → puissances-1apic-p57-66.pdf  _Bridges community 2 → community 4_
- `Puissance d'un nombre relatif` --references--> `Exposant d'une puissance`  [EXTRACTED]
  puissances-1apic-p57-66.pdf → puissances-1apic-p57-66.pdf  _Bridges community 2 → community 5_

## Hyperedges (group relationships)
- **Règles de même base : on garde la base et on combine les exposants (m+n, m-n, m×n)** — puissances_1apic_p57_66_produit_de_deux_puissances_de_meme_base, puissances_1apic_p57_66_quotient_de_deux_puissances_de_meme_base, puissances_1apic_p57_66_puissance_d_une_puissance [INFERRED 0.85]
- **Détermination du signe de a^n (arbre 'Le signe de a^n')** — puissances_1apic_p57_66_signe_d_une_puissance, puissances_1apic_p57_66_base_d_une_puissance, puissances_1apic_p57_66_parite_de_l_exposant, puissances_1apic_p57_66_propriete_a_n_a_n_n_pair [EXTRACTED 1.00]

## Communities (6 total, 0 thin omitted)

### Community 0 - "Opérations sur les puissances"
Cohesion: 0.54
Nodes (8): Carré EFGH, Exposant négatif, Opérations sur les puissances, Produit de deux puissances de même base, Produit de deux puissances de même exposant, Puissance d'une puissance, Quotient de deux puissances de même base, Quotient de deux puissances de même exposant

### Community 1 - "Source et puissances de 10"
Cohesion: 0.50
Nodes (3): Abdelaaly Taadoummant, Puissance de 10, steinmaths.com

### Community 2 - "Définition d'une puissance"
Cohesion: 0.50
Nodes (5): Carré d'un nombre, Cube d'un nombre, Puissance 0^0 (n'existe pas), Puissance d'exposant 0 ou 1, Puissance d'un nombre relatif

### Community 3 - "Notation scientifique"
Cohesion: 0.40
Nodes (5): Nombre d'atomes dans un gramme d'hydrogène, Nombre décimal relatif, Notation E de la calculatrice, Notation scientifique, Vitesse de la lumière

### Community 4 - "Base, signe et priorité"
Cohesion: 0.67
Nodes (3): Base d'une puissance, Priorité des puissances, Signe d'une puissance

### Community 5 - "Exposant et parité"
Cohesion: 0.67
Nodes (3): Exposant d'une puissance, Parité de l'exposant, Propriété (-a)^n = a^n (n pair)

## Ambiguous Edges - Review These
- `Puissance d'un nombre relatif` → `Exposant négatif`  [AMBIGUOUS]
  puissances-1apic-p57-66.pdf · relation: conceptually_related_to

## Knowledge Gaps
- **4 isolated node(s):** `Cube d'un nombre`, `Notation E de la calculatrice`, `Vitesse de la lumière`, `Nombre d'atomes dans un gramme d'hydrogène`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 5 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Puissance d'un nombre relatif` connect `Définition d'une puissance` to `Opérations sur les puissances`, `Source et puissances de 10`, `Notation scientifique`, `Base, signe et priorité`, `Exposant et parité`?**
  _High betweenness centrality (0.457) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Signe d'une puissance` (e.g. with `Priorité des puissances` and `Propriété (-a)^n = a^n (n pair)`) actually correct?**
  _`Signe d'une puissance` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Cube d'un nombre`, `Notation E de la calculatrice`, `Vitesse de la lumière` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Notation scientifique` connect `Notation scientifique` to `Opérations sur les puissances`, `Source et puissances de 10`?**
  _High betweenness centrality (0.220) - this node is a cross-community bridge._
- **Why does `Opérations sur les puissances` connect `Opérations sur les puissances` to `Source et puissances de 10`, `Définition d'une puissance`, `Notation scientifique`?**
  _High betweenness centrality (0.162) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Puissance d'un nombre relatif` and `Exposant négatif`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._