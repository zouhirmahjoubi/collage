# Graph Report - sources  (2026-11-24)

## Corpus Check
- Corpus is ~1,217 words - fits in a single context window. You may not need a graph.

## Summary
- 48 nodes · 148 edges · 6 communities
- Extraction: 70% EXTRACTED · 29% INFERRED · 1% AMBIGUOUS · INFERRED: 43 edges (avg confidence: 0.88)
- Token cost: 251,678 input · 0 output

## Community Hubs (Navigation)
- Théorème direct et hypoténuse
- Réciproque et contraposée
- Série 2 et racines carrées
- Hauteur et projeté orthogonal
- Carré, milieu, triangle isocèle
- Conditions d'application

## God Nodes (most connected - your core abstractions)
1. `Théorème de Pythagore` - 26 edges
2. `Triangle rectangle` - 19 edges
3. `Réciproque du théorème de Pythagore` - 15 edges
4. `Racine carrée` - 15 edges
5. `Série d'exercices N°2 (Théorème de Pythagore)` - 12 edges
6. `Hypoténuse` - 11 edges
7. `Série d'exercices N°1 (Théorème de Pythagore)` - 8 edges
8. `Série 1 Exercice 6 (ABC rectangle en A par la réciproque, puis AH et CH)` - 8 edges
9. `Série 1 Exercice 2 (triangle rectangle isocèle en A, AB = 4 cm, calculer BC puis AM)` - 7 edges
10. `Côté le plus grand d'un triangle` - 7 edges

## Surprising Connections (you probably didn't know these)
- `Cours Exercice 1 (calculer l'hypoténuse BC, AB = 4 cm, AC = 5 cm)` --references--> `Racine carrée`  [INFERRED]
  pythagore-3apic-p68-72.pdf → pythagore-3apic-p68-72.pdf  _Bridges community 0 → community 2_
- `Série 1 Exercice 2 (triangle rectangle isocèle en A, AB = 4 cm, calculer BC puis AM)` --references--> `Hypoténuse`  [INFERRED]
  pythagore-3apic-p68-72.pdf → pythagore-3apic-p68-72.pdf  _Bridges community 4 → community 0_
- `Série 1 Exercice 2 (triangle rectangle isocèle en A, AB = 4 cm, calculer BC puis AM)` --references--> `Racine carrée`  [INFERRED]
  pythagore-3apic-p68-72.pdf → pythagore-3apic-p68-72.pdf  _Bridges community 4 → community 2_
- `Série 1 Exercice 6 (ABC rectangle en A par la réciproque, puis AH et CH)` --semantically_similar_to--> `Série 2 Exercice 2 (quatre cas, déterminer quand ABC est rectangle)`  [INFERRED] [semantically similar]
  pythagore-3apic-p68-72.pdf → pythagore-3apic-p68-72.pdf  _Bridges community 3 → community 1_
- `Série 1 Exercice 6 (ABC rectangle en A par la réciproque, puis AH et CH)` --references--> `Théorème de Pythagore`  [INFERRED]
  pythagore-3apic-p68-72.pdf → pythagore-3apic-p68-72.pdf  _Bridges community 3 → community 0_

## Hyperedges (group relationships)
- **Triangles 3, 4, 5 et leurs multiples réutilisés dans le chapitre** — pythagore_3apic_p68_72_activite_1, pythagore_3apic_p68_72_activite_2, pythagore_3apic_p68_72_exemple_1, pythagore_3apic_p68_72_cours_exercice_3, pythagore_3apic_p68_72_serie_1_exercice_4, pythagore_3apic_p68_72_serie_1_exercice_5, pythagore_3apic_p68_72_serie_2_exercice_8 [INFERRED 0.85]
- **Triangle rectangle et hauteur relative à l'hypoténuse (Pythagore dans les deux sous-triangles)** — pythagore_3apic_p68_72_serie_1_exercice_4, pythagore_3apic_p68_72_serie_1_exercice_6, pythagore_3apic_p68_72_serie_2_exercice_5, pythagore_3apic_p68_72_serie_2_exercice_10, pythagore_3apic_p68_72_hauteur_issue_d_un_sommet, pythagore_3apic_p68_72_projete_orthogonal_d_un_point_sur_une_droite [INFERRED 0.85]

## Communities (6 total, 0 thin omitted)

### Community 0 - "Théorème direct et hypoténuse"
Cohesion: 0.44
Nodes (12): Activité 1 (découverte du théorème, triangle 9, 12, 15 cm), Activité 2 (triangle ABM inscrit dans le cercle de diamètre [AB], calculer BM), Cercle de diamètre [AB] et triangle inscrit, Côtés de l'angle droit, Cours Exercice 1 (calculer l'hypoténuse BC, AB = 4 cm, AC = 5 cm), Cours Exercice 2 (TEN rectangle en E, TE = √5 cm, calculer TN), Hypoténuse, Section 1. Théorème de Pythagore (+4 more)

### Community 1 - "Réciproque et contraposée"
Cohesion: 0.36
Nodes (11): Chapitre 6 Théorème de Pythagore (3APIC), Contraposée du théorème de Pythagore, Côté le plus grand d'un triangle, Cours Exercice 3 (ABC de côtés 3,6 cm ; 4,8 cm ; 6 cm, montrer rectangle en A), Droites perpendiculaires (orthogonalité), Exemple 1 (triangle de côtés 4,5 cm ; 6 cm ; 7,5 cm, rectangle en A), Réciproque du théorème de Pythagore, Section 2. Réciproque du théorème de Pythagore (+3 more)

### Community 2 - "Série 2 et racines carrées"
Cohesion: 0.46
Nodes (8): Racine carrée, Série 2 Exercice 10 (ABC rectangle en A, AB = 3√2, AC = 3, BC = 3√3, puis AH et BH), Série 2 Exercice 3 (BC = 3√3, AC = 3√2, AB = 3, montrer (AB) ⊥ (AC)), Série 2 Exercice 4 (carré ABCD de côté 10 cm, I milieu de [BC], montrer AI = 5√5), Série 2 Exercice 5 (figure avec hauteur [AH], BH = 2, AB = 2√5, AC = 4√5), Série 2 Exercice 6 (ABC rectangle en A, AB = 2, AC = 3, calculer BC et condition d'application), Série 2 Exercice 9 (AB = 3 + √2, AC = 3 − √2, BC = √22, ABC rectangle), Série d'exercices N°2 (Théorème de Pythagore)

### Community 3 - "Hauteur et projeté orthogonal"
Cohesion: 0.48
Nodes (7): Aire d'un triangle rectangle, Hauteur issue d'un sommet, Identités remarquables, Projeté orthogonal d'un point sur une droite, Série 1 Exercice 4 (EFP rectangle en P, projeté orthogonal H, calculer FP, FH, PH), Série 1 Exercice 6 (ABC rectangle en A par la réciproque, puis AH et CH), Série d'exercices N°1 (Théorème de Pythagore)

### Community 4 - "Carré, milieu, triangle isocèle"
Cohesion: 0.47
Nodes (6): Carré (quadrilatère), Médiane relative à l'hypoténuse, Milieu d'un segment, Série 1 Exercice 2 (triangle rectangle isocèle en A, AB = 4 cm, calculer BC puis AM), Série 1 Exercice 3 (carré ABCD de diagonale 4 cm, calculer AB), Triangle rectangle isocèle

### Community 5 - "Conditions d'application"
Cohesion: 0.67
Nodes (4): Conditions d'application du théorème de Pythagore, Série 2 Exercice 7 (peut-on appliquer le théorème ? triangle LUO 62° et 28°, triangle équilatéral RTI), Somme des angles d'un triangle, Triangle équilatéral

## Ambiguous Edges - Review These
- `Cours Exercice 2 (TEN rectangle en E, TE = √5 cm, calculer TN)` → `Côtés de l'angle droit`  [AMBIGUOUS]
  pythagore-3apic-p68-72.pdf · relation: references

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Théorème de Pythagore` connect `Théorème direct et hypoténuse` to `Réciproque et contraposée`, `Série 2 et racines carrées`, `Hauteur et projeté orthogonal`, `Carré, milieu, triangle isocèle`, `Conditions d'application`?**
  _High betweenness centrality (0.309) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `Théorème de Pythagore` (e.g. with `Activité 2 (triangle ABM inscrit dans le cercle de diamètre [AB], calculer BM)` and `Contraposée du théorème de Pythagore`) actually correct?**
  _`Théorème de Pythagore` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Triangle rectangle` connect `Théorème direct et hypoténuse` to `Réciproque et contraposée`, `Série 2 et racines carrées`, `Hauteur et projeté orthogonal`, `Carré, milieu, triangle isocèle`, `Conditions d'application`?**
  _High betweenness centrality (0.199) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Triangle rectangle` (e.g. with `Activité 2 (triangle ABM inscrit dans le cercle de diamètre [AB], calculer BM)` and `Cercle de diamètre [AB] et triangle inscrit`) actually correct?**
  _`Triangle rectangle` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Réciproque du théorème de Pythagore` connect `Réciproque et contraposée` to `Théorème direct et hypoténuse`, `Série 2 et racines carrées`, `Hauteur et projeté orthogonal`?**
  _High betweenness centrality (0.115) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `Racine carrée` (e.g. with `Cours Exercice 1 (calculer l'hypoténuse BC, AB = 4 cm, AC = 5 cm)` and `Théorème de Pythagore`) actually correct?**
  _`Racine carrée` has 5 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Cours Exercice 2 (TEN rectangle en E, TE = √5 cm, calculer TN)` and `Côtés de l'angle droit`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._