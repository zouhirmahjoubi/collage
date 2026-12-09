// Figures de geometrie : <svg class="geo" data-fig="nom"></svg> est dessine a partir de window.FIGURES.nom.
//
// Une figure :
//   unit    taille d'une unite en mm (les coordonnees ont l'axe y vers le haut)
//   pts     { A: [x, y], ... }
//   fill    [['ABC', 'sky']]                      polygones colores
//   lines   [['B', 'C', 'blue', 4, 4]]            droite (BC) prolongee de 4 mm de chaque cote
//   segs    ['AB', ['BC', 'rose']]                segments
//   right   [['A', 'B', 'C']]                     angle droit en A, entre [AB) et [AC)
//   ticks   [['B', 'M', 2]]                       codage de longueurs egales
//   dots    'MN'                                  points marques
//   labels  { A: 'sw', G: [-4, 1] }               nom du point : direction (n, s, e, w, ne...) ou decalage en mm
//   lens    [['A', 'B', '3 cm', 's', 'it']]       longueur ecrite pres du milieu de [AB]
//   along   [['B', 'C', 'hypoténuse', 1, 'cap']]  texte ecrit le long de [BC] (1 : au-dessus, -1 : en dessous)
//   texts   [[x, y, 'texte', 'start', 'cap']]     texte libre (coordonnees en unites)
(() => {
  const NS = 'http://www.w3.org/2000/svg';
  const DIRS = { n: [0, -1], s: [0, 1], e: [1, 0], w: [-1, 0], ne: [0.71, -0.71], nw: [-0.71, -0.71], se: [0.71, 0.71], sw: [-0.71, 0.71] };
  const round = (v) => Math.round(v * 100) / 100;
  const node = (name, attrs, text) => {
    const n = document.createElementNS(NS, name);
    Object.entries(attrs).forEach(([k, v]) => n.setAttribute(k, v));
    if (text !== undefined) n.textContent = text;
    return n;
  };

  function draw(svg, spec) {
    const u = spec.unit || 8;
    const at = (name) => {
      const p = spec.pts[name];
      if (!p) throw new Error(`geo : point inconnu « ${name} »`);
      return [p[0] * u, -p[1] * u];
    };
    const box = [Infinity, Infinity, -Infinity, -Infinity];
    const grow = (x, y) => {
      box[0] = Math.min(box[0], x); box[1] = Math.min(box[1], y);
      box[2] = Math.max(box[2], x); box[3] = Math.max(box[3], y);
    };
    const layers = { fill: [], line: [], seg: [], mark: [], dot: [], text: [] };
    const path = (cls, pts, close) => node('path', {
      class: cls,
      d: pts.map((p, k) => `${k ? 'L' : 'M'}${round(p[0])} ${round(p[1])}`).join('') + (close ? 'Z' : ''),
    });
    const dir = (a, b) => {
      const l = Math.hypot(b[0] - a[0], b[1] - a[1]);
      return [(b[0] - a[0]) / l, (b[1] - a[1]) / l];
    };
    const text = (x, y, anchor, str, cls, size, extra) => {
      const w = str.length * size * 0.6;
      const x0 = anchor === 'start' ? x : anchor === 'end' ? x - w : x - w / 2;
      grow(x0, y - size * 0.62);
      grow(x0 + w, y + size * 0.62);
      layers.text.push(node('text', { class: cls, x: round(x), y: round(y), 'text-anchor': anchor, 'font-size': size, ...extra }, str));
    };
    const place = (x, y, where, dist, str, cls, size) => {
      if (typeof where === 'string' && !DIRS[where]) throw new Error(`geo : direction inconnue « ${where} »`);
      const [dx, dy] = typeof where === 'string' ? DIRS[where].map((v) => v * dist) : where;
      text(x + dx, y + dy, dx > 0.9 ? 'start' : dx < -0.9 ? 'end' : 'middle', str, cls, size);
    };

    Object.keys(spec.pts).forEach((n) => grow(...at(n)));

    (spec.fill || []).forEach(([poly, color]) => layers.fill.push(path(`fill ${color}`, [...poly].map(at), true)));

    (spec.lines || []).forEach(([a, b, cls, before = 4, after = 4]) => {
      const p = at(a); const q = at(b); const [ux, uy] = dir(p, q);
      const p2 = [p[0] - ux * before, p[1] - uy * before];
      const q2 = [q[0] + ux * after, q[1] + uy * after];
      grow(...p2); grow(...q2);
      layers.line.push(path(`ln ${cls || ''}`.trim(), [p2, q2]));
    });

    (spec.segs || []).forEach((s) => {
      const [name, cls] = Array.isArray(s) ? s : [s, ''];
      layers.seg.push(path(`seg ${cls}`.trim(), [at(name[0]), at(name[1])]));
    });

    (spec.right || []).forEach(([o, a, b]) => {
      const p = at(o); const [ax, ay] = dir(p, at(a)); const [bx, by] = dir(p, at(b)); const s = 2;
      layers.mark.push(path('mark', [[p[0] + ax * s, p[1] + ay * s], [p[0] + (ax + bx) * s, p[1] + (ay + by) * s], [p[0] + bx * s, p[1] + by * s]]));
    });

    (spec.ticks || []).forEach(([a, b, count = 1]) => {
      const p = at(a); const q = at(b); const [ux, uy] = dir(p, q);
      const mx = (p[0] + q[0]) / 2; const my = (p[1] + q[1]) / 2; const h = 1.15; const lean = 0.4;
      for (let k = 0; k < count; k += 1) {
        const o = (k - (count - 1) / 2) * 0.95;
        const cx = mx + ux * o; const cy = my + uy * o;
        layers.mark.push(path('mark', [
          [cx - uy * h + ux * lean, cy + ux * h + uy * lean],
          [cx + uy * h - ux * lean, cy - ux * h - uy * lean],
        ]));
      }
    });

    [...(spec.dots || '')].forEach((n) => {
      const [x, y] = at(n);
      layers.dot.push(node('circle', { class: 'dot', cx: round(x), cy: round(y), r: 0.7 }));
    });

    Object.entries(spec.labels || {}).forEach(([n, where]) => {
      const [x, y] = at(n);
      place(x, y, where, 2.9, n, 'pt', 3.7);
    });

    (spec.lens || []).forEach(([a, b, str, where, cls]) => {
      const p = at(a); const q = at(b);
      place((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, where, 2.6, str, `len ${cls || ''}`.trim(), 3.3);
    });

    (spec.along || []).forEach(([a, b, str, side = 1, cls = 'cap', size = 2.9]) => {
      const p = at(a); const q = at(b);
      let ang = Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI;
      if (ang > 90) ang -= 180;
      if (ang < -90) ang += 180;
      const rad = ang * Math.PI / 180;
      const nx = Math.sin(rad) * side; const ny = -Math.cos(rad) * side;
      const x = (p[0] + q[0]) / 2 + nx * 2.4; const y = (p[1] + q[1]) / 2 + ny * 2.4;
      grow(x + nx * 2, y + ny * 2);
      layers.text.push(node('text', {
        class: cls, x: round(x), y: round(y), 'text-anchor': 'middle', 'font-size': size,
        transform: `rotate(${round(ang)} ${round(x)} ${round(y)})`,
      }, str));
    });

    (spec.texts || []).forEach(([x, y, str, anchor = 'middle', cls = 'cap', size = 3.2]) => text(x * u, -y * u, anchor, str, cls, size));

    const pad = spec.pad === undefined ? 1.2 : spec.pad;
    const [pt, pr, pb, pl] = Array.isArray(pad) ? pad : [pad, pad, pad, pad];
    const w = box[2] - box[0] + pl + pr;
    const h = box[3] - box[1] + pt + pb;
    svg.setAttribute('viewBox', `${round(box[0] - pl)} ${round(box[1] - pt)} ${round(w)} ${round(h)}`);
    svg.style.width = `${round(w)}mm`;
    svg.style.height = `${round(h)}mm`;
    Object.values(layers).forEach((items) => items.forEach((n) => svg.append(n)));
  }

  document.querySelectorAll('svg.geo[data-fig]').forEach((svg) => {
    try {
      const spec = (window.FIGURES || {})[svg.dataset.fig];
      if (!spec) throw new Error(`geo : figure inconnue « ${svg.dataset.fig} »`);
      draw(svg, spec);
    } catch (err) {
      console.error(err.message);
    }
  });
})();
