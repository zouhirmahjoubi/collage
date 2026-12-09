/* Accolades sous un produit, pour les cours de 1 APIC.
   HTML : <span class="pw-ub"><span>2 × 2 × 2</span><svg class="pw-br"></svg><small>3 facteurs</small></span>
   L'accolade prend la largeur reelle du texte au-dessus. Elle est redessinee quand les polices
   sont chargees, car la largeur du texte change a ce moment-la. */
(() => {
  const PX_PER_MM = 96 / 25.4;
  const H = 2.2;

  const draw = () => {
    document.querySelectorAll('svg.pw-br').forEach((svg) => {
      const w = svg.getBoundingClientRect().width / PX_PER_MM;
      if (!w) return;
      const r = Math.min(1.1, w / 6);
      const m = w / 2;
      const y = H / 2;
      const f = (v) => v.toFixed(2);
      svg.setAttribute('viewBox', `0 0 ${f(w)} ${H}`);
      svg.setAttribute('preserveAspectRatio', 'none');
      svg.setAttribute('aria-hidden', 'true');
      svg.innerHTML = `<path d="M0 0Q0 ${y} ${f(r)} ${y}H${f(m - r)}Q${f(m)} ${y} ${f(m)} ${H}`
        + `Q${f(m)} ${y} ${f(m + r)} ${y}H${f(w - r)}Q${f(w)} ${y} ${f(w)} 0"/>`;
    });
  };

  draw();
  if (document.fonts) document.fonts.ready.then(draw);
})();
