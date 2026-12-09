// Figures des fiches et des cours, dessinees a partir des attributs data-* :
// - svg.nl     : droite graduee (data-from, data-to, data-step, data-unit en mm,
//                data-labels "all" ou "-1,0,1", data-points "A:3,B:-2" ou "#:-3.5" pour afficher la valeur,
//                "Matin:-2:sun" pour poser le pictogramme #i-sun au-dessus du nom,
//                data-spans "0:-3:3" pour une fleche de distance avec son texte,
//                data-jumps "0:-7:−7,-7:-4:+3" pour des deplacements fleches au-dessus de l'axe,
//                data-mark "-4" pour entourer une valeur sous l'axe)
// - svg.thermo : thermometre horizontal (data-from, data-to, data-unit en mm, data-every)
// - svg.stairs : escalier (data-levels nombre de marches, data-path "0,4,2" marches visitees,
//                data-w et data-h taille d'une marche en mm)
(() => {
  const NS = 'http://www.w3.org/2000/svg';
  const fr = (v) => (v < 0 ? '−' : '') + String(Math.round(Math.abs(v) * 1000) / 1000).replace('.', ',');
  const list = (s) => (s || '').split(',').map((t) => t.trim()).filter(Boolean);
  const r2 = (v) => Math.round(v * 100) / 100;
  const make = (name, attrs, text) => {
    const node = document.createElementNS(NS, name);
    Object.entries(attrs).forEach(([k, v]) => node.setAttribute(k, v));
    if (text !== undefined) node.textContent = text;
    return node;
  };
  const size = (svg, w, h) => {
    svg.setAttribute('viewBox', `0 0 ${r2(w)} ${r2(h)}`);
    svg.style.width = `${r2(w)}mm`;
    svg.style.height = `${r2(h)}mm`;
  };
  // Rang de chaque deplacement : le dernier est le plus proche de l'axe,
  // ceux qu'il recouvre montent d'un rang.
  const stackLevels = (moves) => {
    const placed = [];
    const levels = [];
    for (let i = moves.length - 1; i >= 0; i -= 1) {
      const lo = Math.min(moves[i].from, moves[i].to);
      const hi = Math.max(moves[i].from, moves[i].to);
      let level = 0;
      while (placed.some((p) => p.level === level && lo < p.hi && hi > p.lo)) level += 1;
      placed.push({ lo, hi, level });
      levels[i] = level;
    }
    return levels;
  };

  document.querySelectorAll('svg.nl').forEach((svg) => {
    const d = svg.dataset;
    const from = +d.from;
    const to = +d.to;
    const step = +(d.step || 1);
    const unit = +(d.unit || 10);
    const spans = list(d.spans).map((s) => s.split(':'));
    const points = list(d.points).map((p) => p.split(':'));
    const marks = list(d.mark).map(Number);
    const jumps = list(d.jumps).map((s) => {
      const [a, b, label] = s.split(':');
      return { from: +a, to: +b, label };
    });
    const levels = stackLevels(jumps);
    const rows = jumps.length ? Math.max(...levels) + 1 : 0;
    const rowH = 5.6;
    const names = points.length ? 5.4 : 0;
    const icons = points.some((p) => p[2]) ? 5.6 : 0;
    const left = 6;
    const axisY = rows ? rows * rowH + 2.4 + names : 9 + icons;
    const width = left + (to - from) * unit + 10;
    const x = (v) => left + (v - from) * unit;
    size(svg, width, axisY + (spans.length ? 13 : 7));

    svg.append(make('path', { class: 'nl-axis', d: `M${left - 4} ${axisY}H${width - 3}` }));
    svg.append(make('path', { class: 'nl-arrow', d: `M${width - 0.8} ${axisY}l-4.4-1.9v3.8z` }));
    const count = Math.round((to - from) / step);
    for (let i = 0; i <= count; i += 1) {
      const v = from + i * step;
      const half = Math.abs(v - Math.round(v)) < 1e-9 ? 1.7 : 1.1;
      svg.append(make('path', { class: 'nl-tick', d: `M${x(v)} ${axisY - half}V${axisY + half}` }));
    }

    const labels = d.labels === 'all'
      ? Array.from({ length: Math.floor(to) - Math.ceil(from) + 1 }, (_, i) => Math.ceil(from) + i)
      : list(d.labels).map(Number);
    marks.forEach((v) => {
      if (!labels.includes(v)) labels.push(v);
      const w = Math.max(5, fr(v).length * 1.9 + 2.4);
      svg.append(make('rect', { class: 'nl-mark', x: r2(x(v) - w / 2), y: axisY + 2, width: r2(w), height: 4.6, rx: 2.3 }));
    });
    labels.forEach((v) => svg.append(make('text', { class: marks.includes(v) ? 'nl-num mk' : 'nl-num', x: x(v), y: axisY + 5.4, 'font-size': 3.1 }, fr(v))));

    points.forEach(([name, raw, icon]) => {
      const v = +raw;
      svg.append(make('circle', { class: 'nl-dot', cx: x(v), cy: axisY, r: 0.9 }));
      const text = name === '#' ? fr(v) : name;
      svg.append(make('text', { class: 'nl-pt', x: x(v), y: axisY - 3.1, 'font-size': name === '#' ? 3.2 : 3.7 }, text));
      if (icon) svg.append(make('use', { href: `#i-${icon}`, x: r2(x(v) - 2.6), y: r2(axisY - 12.4), width: 5.2, height: 5.2 }));
    });

    jumps.forEach((j, i) => {
      const y = r2(axisY - 3.2 - names - levels[i] * rowH);
      const dir = j.to > j.from ? 1 : -1;
      const kind = dir > 0 ? 'up' : 'down';
      const xa = x(j.from);
      const xb = x(j.to);
      svg.append(make('path', { class: 'nl-guide', d: `M${xa} ${y}V${axisY - 2}M${xb} ${y}V${axisY - 2}` }));
      svg.append(make('path', { class: `nl-jump ${kind}`, d: `M${xa} ${y}H${r2(xb - dir * 1.6)}` }));
      svg.append(make('path', { class: `nl-jhead ${kind}`, d: `M${xb} ${y}l${-dir * 2.5}-1.15v2.3z` }));
      svg.append(make('circle', { class: `nl-jdot ${kind}`, cx: xa, cy: y, r: 0.65 }));
      svg.append(make('text', { class: `nl-jlab ${kind}`, x: (xa + xb) / 2, y: r2(y - 1.3), 'font-size': 3.3 }, j.label));
    });

    spans.forEach(([a, b, label]) => {
      const x1 = Math.min(x(+a), x(+b));
      const x2 = Math.max(x(+a), x(+b));
      const y = r2(axisY + 10.6);
      svg.append(make('path', { class: 'nl-span', d: `M${x1 + 0.8} ${y}H${x2 - 0.8}` }));
      svg.append(make('path', { class: 'nl-head', d: `M${x1} ${y}l2.3-1.05v2.1zM${x2} ${y}l-2.3-1.05v2.1z` }));
      svg.append(make('text', { class: 'nl-spanlab', x: (x1 + x2) / 2, y: r2(y - 1.1), 'font-size': 3.1 }, label));
    });
  });

  document.querySelectorAll('svg.thermo').forEach((svg) => {
    const d = svg.dataset;
    const from = +d.from;
    const to = +d.to;
    const unit = +(d.unit || 4.2);
    const every = +(d.every || 2);
    const x0 = 13;
    const tubeY = 3.2;
    const tubeH = 3.6;
    const width = x0 + (to - from) * unit + 6;
    const x = (v) => x0 + (v - from) * unit;
    size(svg, width, 15.5);

    svg.append(make('rect', { class: 'th-tube', x: 6, y: tubeY, width: width - 8, height: tubeH, rx: tubeH / 2 }));
    svg.append(make('rect', { class: 'th-liquid', x: 6, y: tubeY + 1, width: x(from) - 6, height: tubeH - 2, rx: 0.8 }));
    svg.append(make('circle', { class: 'th-bulb', cx: 5.2, cy: tubeY + tubeH / 2, r: 4 }));
    for (let v = from; v <= to; v += 1) {
      const big = v % every === 0;
      svg.append(make('path', { class: 'nl-tick', d: `M${x(v)} ${tubeY + tubeH + 0.6}v${big ? 2.2 : 1.3}` }));
      if (big) svg.append(make('text', { class: 'nl-num', x: x(v), y: tubeY + tubeH + 6.4, 'font-size': 2.9 }, fr(v)));
    }
    svg.append(make('text', { class: 'th-unit', x: width - 0.5, y: 2.3, 'font-size': 2.9 }, '°C'));
  });

  document.querySelectorAll('svg.stairs').forEach((svg) => {
    const d = svg.dataset;
    const n = +d.levels;
    const stops = list(d.path).map(Number);
    const w = +(d.w || 4.2);
    const h = +(d.h || 2.6);
    const base = 3.8; // socle sous la premiere marche : place pour l'etiquette
    const landing = 7; // palier en haut de l'escalier
    const kid = 6.8; // hauteur du personnage
    const rowH = 4.8; // ecart entre deux fleches superposees
    const moves = stops.slice(1).map((to, i) => ({ from: stops[i], to }));
    const levels = stackLevels(moves);
    const rows = Math.max(...levels) + 1;
    const head = kid + 1.8 + (rows - 1) * rowH + 2.4;
    const left = 1;
    const right = left + n * w + landing;
    const height = head + (n - 1) * h + base + 0.6;
    const ground = height - 0.6;
    const tx = (k) => left + k * w;
    const ty = (k) => ground - base - k * h;
    const cx = (k) => tx(k) + w / 2;
    size(svg, right + 1, height);

    let body = `M${left} ${r2(ground)}V${r2(ty(0))}`;
    for (let k = 1; k < n; k += 1) body += `H${r2(tx(k))}V${r2(ty(k))}`;
    svg.append(make('path', { class: 'st-body', d: `${body}H${r2(right)}V${r2(ground)}Z` }));

    const tag = (k, text) => svg.append(make('text', { class: 'st-tag', x: r2(tx(k) + 0.9), y: r2(ty(k) + 2.75), 'font-size': 2.5 }, text));
    tag(stops[0], 'Départ');
    tag(stops[stops.length - 1], 'Arrivée');

    const person = (k, ghost) => {
      const g = make('g', { class: ghost ? 'kid ghost' : 'kid', transform: `translate(${r2(cx(k))} ${r2(ty(k))})` });
      g.append(make('path', { class: 'kid-limb', d: 'M-.8-2.3V-.25M.8-2.3V-.25M-1.5-3.9l-.95 1.5M1.5-3.9l.95 1.5' }));
      g.append(make('rect', { class: 'kid-body', x: -1.5, y: -4.5, width: 3, height: 2.5, rx: 0.9 }));
      g.append(make('circle', { class: 'kid-head', cx: 0, cy: -5.55, r: 1.25 }));
      g.append(make('path', { class: 'kid-hair', d: 'M-1.25-5.75a1.25 1.25 0 0 1 2.5 0q-1.25-.75-2.5 0z' }));
      g.append(make('path', { class: 'kid-face', d: 'M-.45-5.35h.01M.45-5.35h.01M-.38-4.95q.38.32.76 0' }));
      svg.append(g);
    };
    person(stops[0], true);
    person(stops[stops.length - 1], false);

    moves.forEach((m, i) => {
      const off = kid + 1.8 + levels[i] * rowH;
      const a = { x: cx(m.from), y: ty(m.from) - off };
      const b = { x: cx(m.to), y: ty(m.to) - off };
      const len = Math.hypot(b.x - a.x, b.y - a.y);
      const u = { x: (b.x - a.x) / len, y: (b.y - a.y) / len };
      const p = u.x > 0 ? { x: u.y, y: -u.x } : { x: -u.y, y: u.x }; // perpendiculaire tournee vers le haut
      const kind = m.to > m.from ? 'up' : 'down';
      const back = { x: b.x - u.x * 2.6, y: b.y - u.y * 2.6 };
      svg.append(make('path', { class: `nl-jump ${kind}`, d: `M${r2(a.x)} ${r2(a.y)}L${r2(b.x - u.x * 1.8)} ${r2(b.y - u.y * 1.8)}` }));
      svg.append(make('path', { class: `nl-jhead ${kind}`, d: `M${r2(b.x)} ${r2(b.y)}L${r2(back.x + p.x * 1.15)} ${r2(back.y + p.y * 1.15)}L${r2(back.x - p.x * 1.15)} ${r2(back.y - p.y * 1.15)}Z` }));
      svg.append(make('circle', { class: `nl-jdot ${kind}`, cx: r2(a.x), cy: r2(a.y), r: 0.65 }));
      const side = levels[i] === rows - 1 ? 1 : -1; // texte a l'exterieur pour la fleche la plus haute
      const diff = m.to - m.from;
      svg.append(make('text', {
        class: `nl-jlab ${kind}`,
        x: r2((a.x + b.x) / 2 + p.x * 3 * side),
        y: r2((a.y + b.y) / 2 + p.y * 3 * side + 1.15),
        'font-size': 3.3,
      }, `${diff > 0 ? '+' : '−'}${Math.abs(diff)}`));
    });
  });
})();
