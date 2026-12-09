// Ecriture mathematique compacte : dans le texte, tout ce qui est entre deux signes $ est mis en forme.
//
//   \f{a}{b}    fraction                 \r{a}      racine carree
//   ^2  ^{n+1}  exposant                 _{A}       indice
//   \le \ge \lt \gt \ne \x \div          symboles   (\x est le signe de multiplication)
//   \perp       perpendiculaire          \P{...}    grandes parentheses autour d'une fraction
//   \sys{...}{...}  systeme avec accolade (2 lignes ou plus)
//   \b{...}     resultat mis en valeur   \t{mot}    texte droit
//
// Les lettres minuscules sont des variables (italique), les majuscules des noms de points (droit).
// Le signe - devient un vrai signe moins.
//
// <pre class="calc"> : un calcul par ligne. Tout ce qui suit "|" est aligne (en general le signe =).
// "mot :: calcul" ajoute un mot de liaison devant la ligne.
(() => {
  const SYMBOLS = { le: '≤', ge: '≥', lt: '<', gt: '>', ne: '≠', x: '×', div: '÷', approx: '≈' };
  const RADICAL = '<svg class="rs" viewBox="0 0 10 20" preserveAspectRatio="none" aria-hidden="true"><path d="M.6 12.5 2.8 11 5.6 19 10 .4"/></svg>';
  const BRACE = '<svg class="br" viewBox="0 0 6 40" preserveAspectRatio="none" aria-hidden="true"><path d="M5.6 .6C2.6 .6 3.2 4 3.2 9v6.5c0 2.6-.7 4.5-2.7 4.5 2 0 2.7 1.9 2.7 4.5V31c0 5-.6 8.4 2.4 8.4"/></svg>';
  const PERP = '<svg class="perp" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 9h8M5 9V1.2"/></svg>';

  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

  function typeset(src) {
    let i = 0;
    const fail = (why) => { throw new Error(`maths : ${why} dans « ${src} »`); };

    const char = (ch) => {
      if (ch === '-') return '−';
      if (ch === "'") return '′';
      if (ch === '~') return '&nbsp;';
      if (ch >= 'a' && ch <= 'z') return `<var>${ch}</var>`;
      return esc(ch);
    };
    const group = () => {
      if (src[i] !== '{') fail('accolade ouvrante attendue');
      i += 1;
      const html = run(true);
      if (src[i] !== '}') fail('accolade non fermee');
      i += 1;
      return html;
    };
    const plain = () => {
      if (src[i] !== '{') fail('accolade ouvrante attendue');
      const end = src.indexOf('}', i);
      if (end < 0) fail('accolade non fermee');
      const text = src.slice(i + 1, end);
      i = end + 1;
      return esc(text);
    };
    const atom = () => {
      if (src[i] === '{') return group();
      if (i >= src.length) fail('exposant ou indice vide');
      i += 1;
      return char(src[i - 1]);
    };
    const command = (name) => {
      if (name === 'f') { const a = group(); const b = group(); return `<span class="f"><span>${a}</span><span>${b}</span></span>`; }
      if (name === 'r') return `<span class="rt">${RADICAL}<span class="ra">${group()}</span></span>`;
      if (name === 't') return `<span class="mt">${plain()}</span>`;
      if (name === 'b') return `<b class="res">${group()}</b>`;
      if (name === 'P') return `<span class="par">(</span>${group()}<span class="par">)</span>`;
      if (name === 'perp') return PERP;
      if (name === 'sys') {
        let rows = '';
        while (src[i] === '{') rows += `<span>${group()}</span>`;
        if (!rows) fail('systeme vide');
        return `<span class="sys">${BRACE}<span class="sr">${rows}</span></span>`;
      }
      if (SYMBOLS[name]) return SYMBOLS[name];
      return fail(`commande inconnue \\${name}`);
    };
    function run(inGroup) {
      let out = '';
      while (i < src.length) {
        const ch = src[i];
        if (ch === '}') {
          if (inGroup) return out;
          fail('accolade fermante en trop');
        }
        if (ch === '\\') {
          const m = /^\\([A-Za-z]+)/.exec(src.slice(i));
          if (!m) fail('commande invalide');
          i += m[0].length;
          out += command(m[1]);
        } else if (ch === '^') { i += 1; out += `<sup>${atom()}</sup>`; }
        else if (ch === '_') { i += 1; out += `<sub>${atom()}</sub>`; }
        else { i += 1; out += char(ch); }
      }
      return out;
    }
    return run(false);
  }

  const report = (el, err) => {
    console.error(err.message);
    if (el && el.classList) el.classList.add('math-error');
  };

  // Calculs alignes
  document.querySelectorAll('pre.calc').forEach((pre) => {
    const grid = document.createElement('div');
    grid.className = 'calc';
    try {
      pre.textContent.split('\n').map((l) => l.trim()).filter(Boolean).forEach((line) => {
        let prefix = '';
        let body = line;
        const k = line.indexOf('::');
        if (k >= 0) { prefix = line.slice(0, k).trim(); body = line.slice(k + 2).trim(); }
        const bar = body.indexOf('|');
        let cells = `<span class="cp">${esc(prefix)}</span>`;
        if (bar >= 0) {
          cells += `<span class="cl m">${typeset(body.slice(0, bar).trim())}</span><span class="cr m">${typeset(body.slice(bar + 1).trim())}</span>`;
        } else {
          cells += `<span class="cc m">${typeset(body)}</span>`;
        }
        grid.insertAdjacentHTML('beforeend', cells);
      });
    } catch (err) { report(grid, err); }
    pre.replaceWith(grid);
  });

  // Maths dans le texte
  const HTML_NS = 'http://www.w3.org/1999/xhtml';
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
    acceptNode(n) {
      if (!n.nodeValue.includes('$')) return NodeFilter.FILTER_REJECT;
      for (let p = n.parentNode; p && p !== document.body; p = p.parentNode) {
        if (p.namespaceURI !== HTML_NS || p.tagName === 'SCRIPT' || p.tagName === 'STYLE') return NodeFilter.FILTER_REJECT;
      }
      return NodeFilter.FILTER_ACCEPT;
    },
  });
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach((n) => {
    const parent = n.parentNode;
    try {
      const parts = n.nodeValue.split('$');
      if (parts.length % 2 === 0) throw new Error(`maths : signe $ non ferme dans « ${n.nodeValue.trim().slice(0, 70)} »`);
      const frag = document.createDocumentFragment();
      parts.forEach((part, k) => {
        if (k % 2 === 0) { if (part) frag.append(part); return; }
        const span = document.createElement('span');
        span.className = 'm';
        span.innerHTML = typeset(part);
        frag.append(span);
      });
      n.replaceWith(frag);
    } catch (err) { report(parent, err); }
  });

  // Petite icone devant le titre de chaque carte
  const ICONS = { more: 'i-check', act: 'i-loupe', prop: 'i-star', rem: 'i-bulb', exe: 'i-book', app: 'i-pencil', exo: 'i-pencil' };
  const SVG_NS = 'http://www.w3.org/2000/svg';
  document.querySelectorAll('.card > .tag').forEach((tag) => {
    const kind = Object.keys(ICONS).find((k) => tag.parentNode.classList.contains(k));
    if (!kind) return;
    const svg = document.createElementNS(SVG_NS, 'svg');
    svg.setAttribute('class', 'ico');
    svg.setAttribute('aria-hidden', 'true');
    const use = document.createElementNS(SVG_NS, 'use');
    use.setAttribute('href', `#${ICONS[kind]}`);
    svg.append(use);
    tag.prepend(svg);
  });

  // Le cadre de chaque carte : tout le contenu, sauf l'etiquette, passe dans un bloc .body
  document.querySelectorAll('.card').forEach((card) => {
    const body = document.createElement('div');
    body.className = 'body';
    [...card.childNodes].forEach((n) => {
      if (!(n.nodeType === 1 && n.classList.contains('tag'))) body.append(n);
    });
    card.append(body);
  });
})();
