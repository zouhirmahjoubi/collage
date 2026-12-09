# Fiches pédagogiques 2APIC : consignes de rédaction

Dossier : `E:\1apic\fiches-pedagogiques-2apic`. Une fiche par chapitre, en français, pour le professeur
Zouhir Mahjoubi (Lycée Collégial Ibno Sina, 2APIC, 2026/2027). Élèves de 2e année du collège
(12 à 13 ans). Le professeur veut « quelque chose de très bien pour les élèves » : activités de
découverte vraiment concrètes et motivantes, cours exact et clair, exercices progressifs et variés.

**Modèles de forme** (déjà validés, même gabarit) : à lire en entier avant d'écrire, et suivre leur
structure, leur ton et leur densité, mais **ne pas les modifier** :
- `E:\1apic\3apic\fiches-pedagogiques\fiches\f01.tex` (numérique) et sa vérification
  `E:\1apic\3apic\fiches-pedagogiques\verif\f01.py` ;
- `E:\1apic\3apic\fiches-pedagogiques\fiches\f05.tex` (géométrie, figures TikZ à côté du texte) ;
- en 1APIC, déjà finies : `E:\1apic\fiches-pedagogiques-1apic\fiches\f02.tex` (fractions),
  `f13.tex` (symétrie centrale), `f19.tex` (repère), avec leurs `verif\fNN.py`.

## Fichiers à produire pour la fiche NN

- `fiches\fNN.tex` : la fiche (LaTeX, macros de `preambule.tex`, ne pas modifier le préambule).
- `verif\fNN.py` : vérification sympy de **tous** les calculs, réponses, solutions et résultats
  numériques écrits dans la fiche (modèle `verif\f01.py` des fiches 3APIC, fonctions dans
  `verif\outils.py` : `calc`, `approx`, `egal`, `ident`, `solution`, `solutions`, `systeme`, `vrai`,
  `sans_calcul`). Géométrie : vérifier longueurs, angles, aires, volumes, coordonnées avec
  `egal`/`vrai` (et les coordonnées des figures TikZ quand une mesure ou une propriété est montrée).

## Numéros et sources

fNN = chapitre NN de `plan-2APIC.json` (dans ce dossier) : f01..f07 = semestre 1,
f08..f17 = semestre 2, numéros continus de 1 à 17. Champs : `semestre`, `numero`, `titre`,
`heures`, `source`, `pages_pdf`, `capacites` (capacités attendues du programme, à couvrir toutes).
Le titre de `\begin{fiche}` doit être exactement le `titre` du plan, et les heures exactement `heures`.

Il n'y a pas de cours écrit du professeur pour ce niveau. Sources :
- Le manuel `E:\1apic\college math\Manuel_de_Maths_2AC_-_EspritMATHS.pdf` (conforme au programme
  marocain) : lire les pages `pages_pdf` du chapitre avec PyMuPDF (`fitz`, `page.get_text()`,
  et rendre les pages en PNG pour voir les figures). Il donne les capacités, prérequis,
  activités, cours et exercices. S'en inspirer (définitions et notations du programme marocain),
  **ne pas recopier** ses textes : écrire ses propres activités et exercices, avec d'autres nombres.
- Le programme et les orientations pédagogiques marocaines du collège (2e année).
- Découpage : choisir les parties à partir du cours du manuel et des capacités (une `\partie` par
  notion importante, 3 à 6 parties), plus une dernière partie « Synthèse, évaluation et soutien ».

## Structure obligatoire (dans cet ordre)

```latex
\begin{fiche}{sem}{num}{Titre exact du plan}{heures}
\cadre{\item prérequis ...}{\item capacités attendues ...}{\item objectifs ...}{\item outils ...}{\item références ...}
\ouverture{\rh{I}{titre de partie}{2} \rh{II}{...}{1,5} ...}{situation-problème de départ}
\difficultes{\item erreur fréquente : remédiation ... (4 items)}
\begin{deroulement}
\partie{I}{Titre de la partie (2 h)}
\phase{type}{minutes}{professeur}{contenu}{élèves}{évaluation}
...
\end{deroulement}
\bilan
\end{fiche}
```

- Types d'étapes : `situation`, `rappel`, `decouverte`, `institution`, `application`, `evaluation`
  (formative), `soutien`, `synthese`, `devoir`, `sommative` (évaluation de fin de chapitre, 45 min).
- **Durées** : la somme des minutes de toutes les `\phase` = heures × 60 ; la somme des phases de
  chaque `\partie` = l'heure de la ligne `\rh` correspondante (même nombre de `\rh` et de `\partie`).
  Demi-heures permises (`1,5`). `python outils\lint.py NN` le vérifie.
- Chaque partie suit la démarche : découverte (activité concrète) → institutionnalisation (définition,
  propriété, règle, méthode dans les blocs) → application (exercice avec réponses) → évaluation
  formative ou devoir. Dernière partie : synthèse (20 min), évaluation sommative (45 min, barème sur
  10 ou 20, réponses données), soutien (le reste). Pour un chapitre de 4 ou 5 h, la dernière partie
  peut durer 1 h 30 avec une sommative plus courte (30 min) si le volume l'exige.
- Page 1 = en-tête, cadre, ouverture, difficultés ; elle doit **tenir sur une page** (le déroulement
  commence page 2 automatiquement). Cadre : 3 à 6 items courts par colonne. Situation-problème :
  concrète (vie quotidienne, collège, Maroc : souk, dirhams, terrain de sport, Essaouira, artisanat,
  voyage en car...), 2 ou 3 questions, une phrase « But : ... ».
- Capacités attendues : reprendre celles du champ `capacites` (verbes d'action). Références :
  programme et orientations pédagogiques de la 2e année du collège, manuel scolaire de 2e année
  (« Manuel EspritMATHS 2AC, chapitre N »), sans numéro de page inventé.
- **Au plus 10 pages par fiche** (viser 5 à 8 ; une fiche de 4 à 6 h tient souvent en 4 à 6 pages).

## Colonnes du déroulement

- Professeur : 1 à 3 phrases, verbes au présent (« Présente », « Distribue », « Fait comparer »).
- Contenu (trace écrite, colonne large ~100 mm) : le vrai cours, mathématiquement exact et complet :
  `\definition[Titre]{...}`, `\propriete[Titre]{...}`, `\regle[...]{...}`, `\methode[...]{...}`,
  `\rappel[Rappel]{...}` (boîte jaune, pour les prérequis),
  `\exemple[Exemples]{...}`, `\remarque{...}` (boîte avec « ! »), `\consigne{Exercice d'application.}`
  puis énoncé et « Réponses : ... ». Dans les cellules, `\\` est un retour à la ligne.
- Élèves : ce qu'ils font (1 à 2 phrases). Évaluation : une question de contrôle ou l'erreur fréquente.
- **Une ligne (`\phase`) ne se coupe pas entre deux pages** : garder chaque ligne sous ~ 110 mm de
  haut ; couper une longue institutionnalisation en deux `\phase`. Pas de grande page vide.
  Un titre de `\partie` ne reste jamais seul en bas de page (le préambule l'attache à la ligne
  suivante) : **ne pas ajouter de `\pagebreak`** sauf vrai besoin constaté sur le rendu.
- Figures de géométrie : TikZ dans la colonne contenu, petites (largeur ≤ 45 mm), souvent à côté du
  texte avec deux `minipage` (mettre `\raggedright` dans la minipage du texte). Bibliothèques
  chargées : calc, angles, quotes, arrows.meta, patterns, intersections, positioning, 3d, babel,
  shadows. Angle droit : `\angledroit{A}{B}{C}` (sommet B, dans un `tikzpicture` avec coordonnées
  nommées). Figures exactes (vraies proportions, mesures cohérentes avec le texte).
  Une grille TikZ avec `x=`/`y=` modifiés demande `step=1` (sinon le pas reste 1 cm).
- Macros utiles : `\U{cm}` (unité, en mode math : `5\U{cm}`, `12\U{cm^2}`), `\dg` (degré),
  `\ang{ABC}`, `\seg{AB}`, `\dte{AB}`, `\vect{AB}`, `\coord{2}{-3}`, `\R`, `\reponse{...}`.
  Une macro propre à une fiche (demi-droite, etc.) se définit **à l'intérieur** de
  l'environnement `fiche` (après `\begin{fiche}...`), pas au niveau global.

## Règles d'écriture

- Français correct, virgule décimale (`2{,}5` ou `2,5` en mode math, icomma est chargé),
  espaces françaises gérées par babel (écrire « a : b », « ; », « ? » avec une espace avant).
- **Aucun tiret long ni tiret moyen** (—, –, ---, \textemdash). Utiliser virgule, deux-points,
  parenthèses.
- Pas de texte de couleur claire (les couleurs du préambule sont déjà sûres pour l'impression).
- Pas de nom d'auteur, de site, d'éditeur (sauf la référence « Manuel EspritMATHS 2AC ») ni d'autre
  enseignant. Pas d'emoji. Pas de `\texttt` (police bitmap) : utiliser `\sans`.
- Contenu du programme marocain de 2APIC seulement, dans l'ordre du plan : pas de notion d'un
  chapitre suivant (par exemple pas de Pythagore avant f10, pas de cosinus avant f11, pas
  d'identités remarquables, pas de racine carrée hors de f10 et f11, pas de Thalès général :
  seulement la propriété de f05).

## Contrôles à faire avant de rendre (tous doivent passer)

```powershell
python verif\fNN.py                 # 0 erreur
python outils\lint.py NN            # ok
.\outils\compiler-fiche.ps1 NN      # code 0, pas d'avertissement « Overfull » > 1 pt ni « fiches Warning »
python outils\verifier_pdf.py build\test-fNN.pdf   # alertes : 0
```

Puis **regarder chaque page** rendue dans `build\apercus\fNN\` (lire les PNG, zoomer sur les
figures) : alignements, figures, débordements, lignes trop hautes, page 1 complète, pas de titre de
partie seul en bas de page, pas de page avec le seul bilan. Corriger et recompiler.
Le verrou global de compilation fait attendre si une autre compilation tourne : c'est normal.

Pièges LaTeX connus :
- `\U{m^2}` doit être en mode math ; un `\color` au début d'une cellule demande `\leavevmode`
  (déjà géré par `\cel`).
- Avec babel french, `;` `:` `!` `?` sont actifs (la bibliothèque TikZ babel est chargée), mais
  **dans les arguments de `\phase`** : pas de `!` en TikZ (`($(A)!0.5!(B)$)`, `filet!40`), pas de
  coordonnées polaires `(30:2)` ; écrire des coordonnées explicites (calculées). Le corps d'un
  `\foreach` doit être entre accolades `{...}`.
- Dans un nœud TikZ, ne pas mettre `\\` à l'intérieur d'un groupe `{...}` (utiliser un `tabular`).
- Éditer les fichiers avec l'outil d'édition ou un script Python écrit dans un fichier : les
  heredocs de l'outil Bash écrasent `\\` en `\`. Faire une copie avant un gros remplacement.
