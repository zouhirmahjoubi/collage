# Livre d'exercices et corrigés 1APIC : consignes de rédaction

Book: "Mathématiques 1re année APIC, exercices et corrigés", for Zouhir Mahjoubi's 1APIC classes
(Lycée Collégial Ibno Sina, Morocco, 2026/2027). French maths content, pdflatex, one book of 21 chapters.
The model chapter is `sources/ch01.tex` with its checks in `verif/ch01.py`. Read both before writing.

## Files you write for chapter NN (two digits)

1. `sources/chNN.tex`: the chapter source in the @-directive format (see `generer.py` docstring and ch01).
2. `verif/chNN.py`: exact checks of every computed answer (see `verif/outils.py` docstring and ch01).

Never edit `preambule.tex`, `generer.py`, `verif/outils.py`, `verif/tout.py` or another chapter's files.
`\newcommand` is not allowed in a source (chapters share one document); use plain LaTeX/TikZ, or
report the need for a shared macro in your final message.

## Content

- 20 to 25 exercises per chapter, all ORIGINAL (do not copy exercises from books or websites; the
  type and level of Moroccan 1AC exercise books is the target).
- Three levels, in this order in the file: `@exo 1 | ...` (Je m'entraîne, about 8),
  `@exo 2 | ...` (J'approfondis, about 9), `@exo 3 | ...` (Je relève le défi, about 6).
  Level 1 = direct application of one rule; level 2 = several steps or a short problem;
  level 3 = harder reasoning, multi-step problems, proofs, open questions, but still 1APIC (age 12).
- Cover every section of the chapter's plan in `E:\1apic\cahier-de-textes\plans\plan-1APIC.json`
  (field "plan" of the chapter with that "numero"), in roughly the order of the lesson.
  Moroccan 1APIC programme only: no notions from later years (no negative exponents except the
  one-line note 10^-n in puissances, no square roots, no Pythagore, no Thalès, no algebraic fractions).
- Each exercise has a short title (3 to 6 words, French, no final period) after the `|`.
- Moroccan context in problems: dirhams written `DH`, Moroccan first names (Salma, Karim, Yassine,
  Imane, Hamza, Nour, Aya, Mehdi...), Moroccan towns (Essaouira, Marrakech, Agadir, Fès...), plausible data.
- `@objectifs`: 4 to 6 `\item` lines. `@essentiel`: the key rules of the lesson in 12 to 25 lines,
  using `\regle{Titre}` for each rule heading (see ch01). It must fit on the opener page with the
  objectives (about 150 mm of height available).
- Solutions are complete and worked (steps shown, a sentence of method when useful, the geometric
  property named). Put each final answer in `\rep{...}` (text-mode argument; math inside as
  `\rep{$...$}`). For true/false use `\vf{Vrai}` / `\vf{Faux}`.

## Typography rules (strict)

- French. Decimal comma in math: `$12,5$` (package icomma). In a list write `$3$, $4$` (separate math)
  or `$3 ;\ 4$` so the comma is not read as a decimal comma.
- Thousands: `$12\,500$`. Units in math: `$12\U{cm}$`, `$5\U{cm^2}$`, `$3\U{m^3}$`; degrees `$35\dg$`;
  angles `$\ang{ABC}$`; segment `$\seg{AB}$`, droite `$\dte{AB}$`, demi-droite `$\ddte{AB}$`, length `$AB$`.
- NEVER use the em dash (—) or an en dash as punctuation, anywhere. No exclamation marks in solutions.
  No coloured text except what the macros produce.
- Lists: `\begin{questions} \item ... \end{questions}` (1. 2. 3.), nested `\begin{souspoints}` (a) b) c)),
  or `itemize`. Small calculation grids: `\begin{center}\begin{tabular}{ll} ... \end{tabular}\end{center}`.
- Useful macros (from preambule.tex): `\rep{}`, `\aide{}` (hint line in an exercise), `\remarque{}`,
  `\methode{}`, `\conclusion{}`, `\vf{}`, `\U{}`, `\dg`, `\ang{}`, `\seg{}`, `\dte{}`, `\ddte{}`.
- Nothing may stick out of the box: keep tables and figures narrower than `\linewidth`
  (about 150 mm inside an exercise box, 155 mm in a corrigé).

## Figures (TikZ, required in geometry)

- `\begin{center}\begin{tikzpicture}[fig, scale=...] ... \end{tikzpicture}\end{center}`.
  Styles: `trait`, `constr` (construction lines), `cote` (dimension arrows), `grille`, `axe`, `remplie`,
  `code1`/`code2`/`code3` (equal-length tick marks on a path), plus macros
  `\point[pos]{coord}{A}` (dot + label), `\croix[pos]{coord}{A}` (cross + label),
  `\angledroit{A}{B}{C}` (right-angle mark at B, needs named coordinates).
- A figure must MATCH the data: compute coordinates from the given lengths and angles (use
  `({4*cos(35)},{4*sin(35)})`, `calc`, `intersections`). If a figure is not to scale, write
  "(figure à main levée)" and still keep it plausible. Label every point used in the text.
- Keep figures modest: width at most about 9 cm, use `scale` (e.g. 0.8) for big ones. Use
  `\begin{minipage}` side by side when a figure sits next to text.
- A "construis" exercise needs the finished figure in its corrigé, plus the construction steps.
- Use only black/grey lines plus `chap` (the chapter colour) and light fills (`chap!12`, `fond`).
  No pale text, no orange text.

## Checks you must run (from E:\1apic\livre-exercices-1apic)

1. `python verif/tout.py NN` : must print `OK` with 0 erreurs and every exercise covered.
   Every number printed as an answer (results, intermediate results worth checking, lengths,
   areas, angles, percentages, coordinates, solutions of equations, identities) gets a `calc`,
   `egal`, `approx`, `ident`, `solution` or `vrai` check, written from the exercise data (not copied
   from the answer). Pure constructions or proofs with no number: `sans_calcul(n, "raison")`, but
   still check any numbers they contain. Plant one wrong value once to see the check fail, then fix it.
2. `.\outils\compiler-test.ps1 NN` (PowerShell) : generates, compiles (waits for a global lock so
   only one LaTeX compile runs at a time on this PC; never run pdflatex yourself), lists overfull
   boxes over 1 pt and errors, and renders every page to `build\apercus\chNN\`.
   It must end with no error and no overfull hbox over 1 pt.
3. Look at EVERY rendered page PNG with the Read tool: figures correct and labelled, nothing cut,
   nothing overlapping, tables aligned, no orphan box title at a page bottom.
4. Reread every solution against its statement once more (wrong answers cost the teacher a lot).

## Final message

Report per chapter: number of exercises (by level), checks count from verif/tout.py, compile result
(pages, overfull), what you looked at, and anything doubtful you could not resolve. Short, factual.
