// Figures du cours 3 APIC : theoreme de Pythagore (p-...) et exercices sur le theoreme de Thales (t...).
// Le format est decrit en tete de geo.js.
(() => {
  const mix = (p, q, t) => [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
  const polar = (r, deg) => [r * Math.cos(deg * Math.PI / 180), r * Math.sin(deg * Math.PI / 180)];
  const foot = (p, a, b) => {
    const d = [b[0] - a[0], b[1] - a[1]];
    return mix(a, b, ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] * d[0] + d[1] * d[1]));
  };
  const F = {};

  // ----- Theoreme de Pythagore -----

  // Activite 1 : AB = 3, AC = 4, BC = 5
  F['p-act1'] = {
    unit: 5.8,
    pts: { A: [0, 0], B: [3, 0], C: [0, 4] },
    fill: [['ABC', 'mint']],
    segs: ['AB', 'BC', 'CA'],
    right: [['A', 'B', 'C']],
    labels: { A: 'sw', B: 'se', C: 'n' },
    lens: [['A', 'B', '3 cm', 's'], ['A', 'C', '4 cm', 'w'], ['B', 'C', '5 cm', 'ne']],
  };

  // Propriete 1 : vocabulaire du triangle rectangle
  F['p-prop1'] = {
    unit: 8.8,
    pts: { A: [0, 0], B: [4.6, 0], C: [0, 3] },
    fill: [['ABC', 'paper']],
    segs: [['AB', 'blue'], ['AC', 'blue'], ['BC', 'rose']],
    right: [['A', 'B', 'C']],
    labels: { A: 'sw', B: 'se', C: 'nw' },
    along: [
      ['A', 'B', 'côté de l’angle droit', -1, 'cap blue', 2.6],
      ['A', 'C', 'côté de l’angle droit', 1, 'cap blue', 2.6],
      ['C', 'B', 'hypoténuse', 1, 'cap rose', 2.8],
    ],
  };

  // Exemple : EFG rectangle en E, EF = 5, EG = 3
  F['p-ex1'] = {
    unit: 4.8,
    pts: { E: [0, 0], F: [5, 0], G: [0, 3] },
    fill: [['EFG', 'lilac']],
    segs: ['EF', 'FG', 'GE'],
    right: [['E', 'F', 'G']],
    labels: { E: 'sw', F: 'se', G: 'nw' },
    lens: [['E', 'F', '5', 's'], ['E', 'G', '3', 'w'], ['F', 'G', '?', 'ne']],
  };

  // Exercice d'application : ABC isocele rectangle en A, AB = 4, M milieu de [BC]
  F['p-app1'] = {
    unit: 5.6,
    pts: { A: [0, 0], B: [4, 0], C: [0, 4], M: [2, 2] },
    fill: [['ABC', 'rose']],
    segs: ['AB', 'BC', 'CA', 'AM'],
    right: [['A', 'B', 'C']],
    ticks: [['B', 'M', 2], ['M', 'C', 2]],
    dots: 'M',
    labels: { A: 'sw', B: 'se', C: 'nw', M: 'ne' },
    lens: [['A', 'B', '4 cm', 's']],
  };

  // Activite 2 : AB = 4, AC = 3, BC = 5
  F['p-act2'] = {
    unit: 5.8,
    pts: { A: [0, 0], B: [4, 0], C: [0, 3] },
    fill: [['ABC', 'mint']],
    segs: ['AB', 'BC', 'CA'],
    right: [['A', 'B', 'C']],
    labels: { A: 'sw', B: 'se', C: 'nw' },
    lens: [['A', 'B', '4 cm', 's'], ['A', 'C', '3 cm', 'w'], ['B', 'C', '5 cm', 'ne']],
  };

  // Propriete 2 : triangle rectangle en A
  F['p-prop2'] = {
    unit: 5.8,
    pts: { A: [0, 0], B: [4.6, 0], C: [0, 3] },
    fill: [['ABC', 'paper']],
    segs: ['AB', 'BC', 'CA'],
    right: [['A', 'B', 'C']],
    labels: { A: 'sw', B: 'se', C: 'nw' },
  };

  // Relations metriques : H projete orthogonal de A sur (BC)
  const rA = [0, 0]; const rB = [5, 0]; const rC = [0, 3];
  F['p-rel'] = {
    unit: 5.6,
    pts: { A: rA, B: rB, C: rC, H: foot(rA, rB, rC) },
    fill: [['ABC', 'paper']],
    segs: ['AB', 'BC', 'CA', 'AH'],
    right: [['A', 'B', 'C'], ['H', 'A', 'B']],
    labels: { A: 'sw', B: 'se', C: 'nw', H: 'ne' },
  };

  // ----- Theoreme de Thales -----

  // Exercice 1 : (BC) // (MN), AB = 3, AM = 7, AN = 4
  const a1 = [3, 4]; const m1 = [0.8, 0.9]; const n1 = [3.9, 0.9];
  F.t1 = {
    unit: 8.4,
    pts: { A: a1, M: m1, N: n1, B: mix(a1, m1, 3 / 7), C: mix(a1, n1, 3 / 7) },
    fill: [['AMN', 'sun']],
    lines: [['M', 'A', '', 5, 5], ['N', 'A', '', 5, 5], ['B', 'C', 'blue', 5, 5], ['M', 'N', 'blue', 5, 5]],
    labels: { A: [3.4, 0], B: 'nw', C: 'ne', M: 'nw', N: 'ne' },
    texts: [[0.72, 0.36, '(d)', 'start', 'cap it'], [4.32, 0.36, '(d′)', 'start', 'cap it']],
  };

  // Exercice 2 : (CD) // (HT), GD = 25, GH = 45, GC = 20, donc GT = 36
  F.t2 = {
    unit: 0.56,
    pts: { G: [0, 0], D: polar(25, 55), H: polar(45, 235), C: polar(20, 150), T: polar(36, 330) },
    fill: [['GCD', 'mint'], ['GHT', 'mint']],
    lines: [['C', 'D', 'rose', 4, 4], ['H', 'T', 'rose', 4, 4], ['H', 'D', '', 3, 3], ['C', 'T', '', 3, 3]],
    labels: { C: 'n', D: 'nw', G: [-3.9, 0.9], H: 'nw', T: 'n' },
  };

  // Exercice 3 a : (MT) // (SH), AT = 3, TH = 7, SH = 17,5
  const s3 = [0, 0]; const h3 = [5.2, 1.1]; const a3 = [1.5, 3.1];
  F.t3a = {
    unit: 7.4,
    pts: { S: s3, H: h3, A: a3, M: mix(a3, s3, 0.3), T: mix(a3, h3, 0.3) },
    fill: [['ASH', 'sky']],
    segs: ['AS', 'SH', 'HA', 'MT'],
    labels: { A: 'n', S: 'w', H: 'e', M: 'w', T: 'ne' },
    lens: [['A', 'T', '3', 'ne'], ['T', 'H', '7', 'ne'], ['M', 'T', 'x', 's', 'it'], ['S', 'H', '17,5', 's']],
  };

  // Exercice 3 b : (RO) // (SK), CR = 3, CK = 7, CS = 10,5
  F.t3b = {
    unit: 3,
    pts: { C: [0, 0], R: polar(3, 125), K: polar(7, 305), O: polar(4.5, 30), S: polar(10.5, 210) },
    fill: [['CRO', 'rose'], ['CSK', 'rose']],
    segs: ['RK', 'OS', 'RO', 'SK'],
    labels: { R: 'nw', O: 'ne', C: [1.2, -4], S: 'w', K: 'e' },
    lens: [['R', 'C', '3', 'sw'], ['C', 'O', 'y', 'se', 'it'], ['S', 'C', '10,5', 'nw'], ['C', 'K', '7', 'ne']],
  };

  // Exercice 3 c : pas de parallelisme annonce
  const i3 = [0, 0]; const k3 = [5, 0.9]; const c3 = [3, 3.9];
  F.t3c = {
    unit: 7.4,
    pts: { I: i3, K: k3, C: c3, H: mix(c3, i3, 1 / 3), O: mix(c3, k3, 1 / 3) },
    fill: [['CIK', 'mint']],
    segs: ['CI', 'IK', 'KC', 'HO'],
    labels: { C: 'n', I: 'w', K: 'e', H: 'nw', O: 'ne' },
    lens: [['C', 'O', '2', 'ne'], ['O', 'K', 'z', 'ne', 'it'], ['H', 'O', '3', 's'], ['I', 'K', '9', 's']],
  };

  // Exercice 4 : (RS) et (ME) ne sont pas paralleles
  const t4 = [2.9, 3.6]; const e4 = [0.3, 0.5]; const m4 = [5.6, 0.2];
  F.t4 = {
    unit: 6.8,
    pts: { T: t4, E: e4, M: m4, S: mix(t4, e4, 0.52), R: mix(t4, m4, 0.44) },
    fill: [['TEM', 'wood']],
    segs: ['TE', 'EM', 'MT', 'SR'],
    labels: { T: 'n', S: 'w', R: 'e', E: 'w', M: 'e' },
  };

  // Exercice 5 : MH = 4, MA = 3, MT = 8, ML = 6
  F.t5 = {
    unit: 4.3,
    pts: { M: [0, 0], H: polar(4, 140), A: polar(3, 320), T: polar(8, 25), L: polar(6, 205) },
    fill: [['MHT', 'sky'], ['MLA', 'sky']],
    lines: [['H', 'T', 'sun', 4, 4], ['L', 'A', 'sun', 4, 4]],
    segs: ['HA', 'TL'],
    labels: { H: 'n', T: 'n', M: [0.6, -3.6], L: 's', A: 's' },
    lens: [['H', 'M', '4', 'sw'], ['M', 'T', '8', 'se'], ['L', 'M', '6', 'nw'], ['M', 'A', '3', 'ne']],
  };

  // Exercice 6 a : AB = 3, BM = 5, AC = 6,75, CN = 11,25
  const a6 = [0, 0]; const m6 = polar(8, 250); const n6 = [Math.sqrt(18 * 18 - m6[1] * m6[1]), m6[1]];
  F.t6a = {
    unit: 2.9,
    pts: { A: a6, M: m6, N: n6, B: mix(a6, m6, 3 / 8), C: mix(a6, n6, 3 / 8) },
    fill: [['AMN', 'mint']],
    lines: [['B', 'C', 'blue', 4, 4], ['M', 'N', 'blue', 4, 4]],
    segs: ['AM', 'AN'],
    labels: { A: 'n', B: 'se', C: 'sw', M: 's', N: 's' },
    lens: [['A', 'B', '3', 'nw'], ['B', 'M', '5', 'nw'], ['A', 'C', '6,75', 'ne'], ['C', 'N', '11,25', 'ne']],
  };

  // Exercice 6 b : JL = 3,15, JM = 7, JN = 9, JT = 20 (figure non a l'echelle, comme l'originale)
  F.t6b = {
    unit: 2.6,
    pts: { J: [0, 0], L: polar(5, 140), M: polar(7.5, 320), N: polar(8, 20), T: polar(12, 200) },
    fill: [['JLN', 'rose'], ['JTM', 'rose']],
    lines: [['L', 'N', 'blue', 4, 4], ['T', 'M', 'blue', 4, 4]],
    segs: ['LM', 'NT'],
    labels: { L: 'n', N: 'n', J: [0.4, 3.9], T: 's', M: 's' },
    lens: [['L', 'J', '3,15', 'sw'], ['J', 'N', '9', 'se'], ['T', 'J', '20', 'nw'], ['J', 'M', '7', 'ne']],
  };

  // Exercice 7 : rectangle ABCD, AB = 5, BC = 2, CE = 2, EJ = 1,5, EI = 1
  const k7 = Math.sqrt(13);
  F.t7 = {
    unit: 9,
    pts: {
      A: [0, 2], B: [5, 2], C: [5, 0], D: [0, 0], E: [3, 0], F: [5, -4 / 3],
      J: [3 - 1.5 * 3 / k7, 1.5 * 2 / k7], I: [3 + 3 / k7, -2 / k7],
    },
    segs: ['AB', 'BC', 'CD', 'DA'],
    lines: [['A', 'F', '', 0, 5], ['C', 'F', '', 0, 4]],
    dots: 'ABCDEFJI',
    labels: { A: 'w', B: 'e', D: 'w', C: 'e', E: 'ne', J: 'ne', I: 'ne', F: 'ne' },
  };

  // Exercice 9 : trapeze MNCB, BC = 6, AC = 4, AB = 3, AM = 2, BI = 1,5, BJ = 2,5
  const b9 = [0, 0]; const c9 = [6, 0]; const ax = 29 / 12; const a9 = [ax, Math.sqrt(9 - ax * ax)];
  F.t9 = {
    unit: 7.8,
    pts: { B: b9, C: c9, A: a9, M: mix(c9, a9, 1.5), N: mix(b9, a9, 1.5), I: mix(b9, a9, 0.5), J: [2.5, 0] },
    segs: ['MN', 'NC', 'CB', 'BM', 'MC', 'BN'],
    dots: 'AIJ',
    labels: { M: 'nw', N: 'ne', B: 'sw', C: 'se', A: [0, -3.4], I: 'nw', J: 's' },
  };

  // Exercice 10 : parallelogramme ABCD, AB = 8, AD = 4,5, BE = 1,5, CN = 6
  const a10 = polar(4.5, 72); const b10 = [a10[0] + 8, a10[1]];
  const e10 = [b10[0] + 1.5 * a10[0] / 4.5, b10[1] + 1.5 * a10[1] / 4.5];
  F.t10 = {
    unit: 5,
    pts: { A: a10, B: b10, C: [8, 0], D: [0, 0], E: e10, M: [e10[0] * b10[1] / e10[1], b10[1]], N: [2, 0] },
    fill: [['ABCD', 'wood']],
    segs: ['AB', 'BC', 'CD', 'DA', 'DE', 'BE'],
    dots: 'MNE',
    labels: { A: 'nw', B: 'e', C: 'se', D: 'sw', E: 'e', M: 'nw', N: 's' },
  };

  window.FIGURES = F;
})();
