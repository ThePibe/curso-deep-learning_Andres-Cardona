/* Barra de progreso de lectura (assets/tema.css, capa «movimiento»).
   El relleno lo mueve CSS con animation-timeline: scroll(); este script solo
   coloca las marcas de los tramos: una por cada selector de data-tramos, en la
   fracción del scroll en la que esa parte llega arriba. No escucha el scroll:
   recalcula cuando cambia la altura de la página o el tamaño de la ventana. */
for (const barra of document.querySelectorAll('.progreso[data-tramos]')) {
  const partes = barra.dataset.tramos.split(',').map(s => document.querySelector(s.trim())).filter(Boolean);
  const marcas = partes.map(() => barra.appendChild(document.createElement('i')));
  const medir = () => {
    if (getComputedStyle(barra).display === 'none') return;
    const max = document.documentElement.scrollHeight - innerHeight;
    if (max <= 0) return;
    const arriba = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0;
    partes.forEach((p, k) => {
      const y = p.getBoundingClientRect().top + scrollY - arriba;
      marcas[k].style.insetInlineStart = (Math.min(1, Math.max(0, y / max)) * 100).toFixed(2) + '%';
    });
  };
  new ResizeObserver(medir).observe(document.body);
  addEventListener('resize', medir);
}
