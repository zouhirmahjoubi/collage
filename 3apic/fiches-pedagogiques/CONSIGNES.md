# Fiches pédagogiques 3APIC : consignes de rédaction

Dossier : `E:\1apic\3apic\fiches-pedagogiques`. Une fiche par chapitre, en français, pour le professeur
Zouhir Mahjoubi (Lycée Collégial Ibno Sina, 3APIC1 et 3APIC2, 2026/2027). Le modèle est
`fiches\f01.tex` (Les racines carrées) : le lire en entier avant d'écrire, et suivre sa structure,
son ton et sa densité.

## Fichiers à produire pour la fiche NN

- `fiches\fNN.tex` : la fiche (LaTeX, macros de `preambule.tex`, ne pas modifier le préambule).
- `verif\fNN.py` : vérification sympy de **tous** les calculs, réponses, solutions et résultats
  numériques écrits dans la fiche (modèle `verif\f01.py`, fonctions dans `verif\outils.py` :
  `calc`, `approx`, `egal`, `ident`, `solution`, `solutions`, `systeme`, `vrai`, `sans_calcul`).
  Écrire les racines `sqrt(...)` (ou `√(...)` avec parenthèses). Géométrie : vérifier les longueurs,
  angles, coordonnées, rapports avec `egal`/`vrai` (Pythagore, Thalès, trigonométrie avec
  `sp.cos(sp.rad(...))` ou des valeurs exactes, etc.).

Numéros : f01..f09 = semestre 1, chapitres 1..9 ; f10..f17 = semestre 2, chapitres 1..8
(f10 = S2 ch. 1, ..., f17 = S2 ch. 8). Titres, heures et plan du cours :
`E:\1apic\cahier-de-textes\plans\plan-3APIC.json` (champs `semestre`, `numero`, `titre`, `heures`,
`plan` = sections, sous-sections, définitions, propriétés, exemples, applications du cahier de cours
du professeur). **Suivre l'ordre et le découpage de ce plan** : une `\partie` par section du plan
(on peut regrouper deux petites sections ou séparer une grosse), plus une dernière partie
« Synthèse, évaluation et soutien ». Le titre de `\begin{fiche}` doit être exactement le titre du plan.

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
  10 ou 20, réponses données), soutien (le reste).
- Page 1 = en-tête, cadre, ouverture, difficultés ; elle doit **tenir sur une page** (le déroulement
  commence page 2 automatiquement). Cadre : 3 à 6 items courts par colonne. Situation-problème :
  concrète (vie quotidienne, collège, Maroc), 2 ou 3 questions, une phrase « But : ... ».
- Capacités attendues : formulées comme dans les orientations pédagogiques (verbes d'action :
  reconnaître, calculer, utiliser, résoudre, construire, déterminer...). Références : programme et
  orientations pédagogiques, manuel scolaire de 3e année, cahier de cours du professeur (pages du
  champ `source` du plan).

## Colonnes du déroulement

- Professeur : 1 à 3 phrases, verbes au présent (« Présente », « Distribue », « Fait comparer »).
- Contenu (trace écrite, colonne large ~100 mm) : le vrai cours, mathématiquement exact et complet :
  `\definition[Titre]{...}`, `\propriete[Titre]{...}`, `\regle[...]{...}`, `\methode[...]{...}`,
  `\rappel[Rappel]{...}` (boîte jaune, pour les prérequis),
  `\exemple[Exemples]{...}`, `\remarque{...}` (boîte avec « ! »), `\consigne{Exercice d'application.}` puis énoncé et
  « Réponses : ... ». Dans les cellules, `\\` est un retour à la ligne.
- Élèves : ce qu'ils font (1 à 2 phrases). Évaluation : une question de contrôle ou l'erreur fréquente.
- **Une ligne (`\phase`) ne se coupe pas entre deux pages** : garder chaque ligne sous ~ 110 mm de
  haut ; couper une longue institutionnalisation en deux `\phase`. Pas de grande page vide.
- Figures de géométrie : TikZ dans la colonne contenu, petites (largeur ≤ 45 mm), souvent à côté du
  texte avec deux `minipage`. Bibliothèques chargées : calc, angles, quotes, arrows.meta, patterns,
  intersections, positioning, 3d, babel. Angle droit : `\angledroit{A}{B}{C}` (sommet B, dans un
  `tikzpicture` avec coordonnées nommées). Figures exactes (vraies proportions, mesures cohérentes).
- Macros utiles : `\U{cm}` (unité, en mode math : `5\U{cm}`, `12\U{cm^2}`), `\dg` (degré),
  `\ang{ABC}`, `\seg{AB}`, `\dte{AB}`, `\vect{AB}`, `\coord{2}{-3}`, `\R`, `\reponse{...}`.

## Règles d'écriture

- Français correct, virgule décimale (`2{,}5` ou `2,5` en mode math, icomma est chargé),
  espaces françaises gérées par babel (écrire « a : b », « ; », « ? » avec une espace avant).
- **Aucun tiret long ni tiret moyen** (—, –, ---, \textemdash). Utiliser virgule, deux-points,
  parenthèses.
- Pas de texte de couleur claire (les couleurs du préambule sont déjà sûres pour l'impression).
- Pas de nom d'auteur, de site ou d'autre enseignant. Pas d'emoji.
- Contenu du programme marocain de 3APIC seulement ; notions des chapitres suivants : non.

## Contrôles à faire avant de rendre (tous doivent passer)

```powershell
python verif\fNN.py                 # 0 erreur
python outils\lint.py NN            # ok
.\outils\compiler-fiche.ps1 NN      # code 0, pas d'avertissement « Overfull » > 1 pt ni « fiches Warning »
python outils\verifier_pdf.py build\test-fNN.pdf   # alertes : 0
```

Puis **regarder chaque page** rendue dans `build\apercus\fNN\` (lire les PNG) : alignements,
figures, débordements, lignes trop hautes, page 1 complète. Corriger et recompiler.
Le verrou global de compilation fait attendre si une autre compilation tourne : c'est normal.

Pièges LaTeX connus : `\U{m^2}` doit être en mode math ; un `\color` au début d'une cellule
demande `\leavevmode` (déjà géré par `\cel`) ; avec babel french, `;` `:` `!` `?` sont actifs
(la bibliothèque TikZ babel est chargée) ; dans un nœud TikZ, ne pas mettre `\\` à l'intérieur
d'un groupe `{...}` (utiliser un `tabular`).
