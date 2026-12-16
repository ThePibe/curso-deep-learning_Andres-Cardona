/* Vistas 3D del curso.
 *
 * Reglas (DESIGN.md, «Vistas 3D»):
 * - Three.js con versión fija, como módulo ES desde el importmap de la página.
 *   Este archivo no lo importa al cargar: lo pide la primera vez que una vista
 *   se acerca a la pantalla.
 * - Un solo WebGLRenderer para toda la página. Solo una vista está activa (la
 *   más visible); las demás muestran una copia fija de su último cuadro.
 * - Render bajo demanda: se dibuja solo cuando cambia la cámara o los datos.
 *   No hay bucle de animación, así que fuera de pantalla no se gasta nada.
 * - Sin WebGL, o si Three.js no carga, la página se queda con la vista 2D.
 * - Controles: arrastrar o un dedo gira, rueda o pellizco acerca; con el
 *   teclado, flechas giran, + y − acercan, R o Inicio reinician. La cámara
 *   nunca se mueve sola, y el reinicio es instantáneo.
 */

let T = null, Orbit = null, cargando = null, renderer = null, activa = null;
const vistas = new Set();

export function hayWebGL() {
  try {
    const c = document.createElement('canvas');
    return !!(c.getContext('webgl2') || c.getContext('webgl'));
  } catch { return false; }
}

export function cargarThree() {
  cargando ??= Promise.all([import('three'), import('three/addons/controls/OrbitControls.js')])
    .then(([t, o]) => { T = t; Orbit = o.OrbitControls; return t; });
  return cargando;
}

/* Pide Three.js cuando `el` queda a `margen` de la pantalla. */
export function precargarAlAcercarse(el, margen = '400px') {
  const io = new IntersectionObserver(es => {
    if (es.some(e => e.isIntersecting)) { io.disconnect(); cargarThree().catch(() => {}); }
  }, { rootMargin: margen });
  io.observe(el);
}

/* ---------- utilidades de dibujo ---------- */
function srgb(T, hex) { return new T.Color(hex); }

function textura(T, w, h, pintar) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  pintar(c.getContext('2d'));
  const tx = new T.CanvasTexture(c); tx.colorSpace = T.SRGBColorSpace; tx.anisotropy = 4;
  return tx;
}

/* Rótulo de texto que siempre mira a la cámara. `alto` en unidades de escena. */
function rotulo(T, texto, { color = '#cbbfd5', alto = 0.09, peso = 500 } = {}) {
  const px = 64, fuente = `${peso} ${px}px Inter, system-ui, sans-serif`;
  const m = document.createElement('canvas').getContext('2d'); m.font = fuente;
  const w = Math.ceil(m.measureText(texto).width) + 16, h = px + 24;
  const map = textura(T, w, h, g => { g.font = fuente; g.fillStyle = color; g.textBaseline = 'middle'; g.fillText(texto, 8, h / 2); });
  const s = new T.Sprite(new T.SpriteMaterial({ map, depthTest: false, transparent: true }));
  s.scale.set(alto * w / h, alto, 1); s.renderOrder = 10; s.userData.rotulo = [alto * w / h, alto];
  return s;
}

/* Marca de punto con la regla de las dos clases: disco rosa (1) o anillo lila (0).
   `tipo`: 1, 0, 'neutro' (anillo mist), 'fantasma' (anillo dusk) o 'error'
   (aro rosa sin relleno, para rodear un punto mal clasificado). */
function marca(T, tipo, tam = 0.11) {
  const n = 128;
  const map = textura(T, n, n, g => {
    const r = n / 2;
    g.beginPath(); g.arc(r, r, r - 10, 0, 2 * Math.PI);
    if (tipo === 'error') { g.lineWidth = 7; g.strokeStyle = '#ff8fa3'; g.stroke(); }
    else if (tipo === 1) { g.fillStyle = '#ff8fa3'; g.fill(); g.lineWidth = 8; g.strokeStyle = '#1a0f1f'; g.stroke(); }
    else {
      g.fillStyle = '#1a0f1f'; g.fill(); g.lineWidth = 16;
      g.strokeStyle = tipo === 0 ? '#b9a6d6' : tipo === 'fantasma' ? '#8f7aa8' : '#cbbfd5'; g.stroke();
    }
  });
  const s = new T.Sprite(new T.SpriteMaterial({ map, depthTest: false, transparent: true }));
  s.scale.set(tam, tam, 1); s.renderOrder = 11;
  return s;
}

/* Línea poligonal; `puntos` es un arreglo de [x, y, z]. */
function linea(T, puntos, color, { discontinua = false, opacidad = 1 } = {}) {
  const g = new T.BufferGeometry().setFromPoints(puntos.map(p => new T.Vector3(...p)));
  const mat = discontinua
    ? new T.LineDashedMaterial({ color: srgb(T, color), dashSize: 0.04, gapSize: 0.03, transparent: opacidad < 1, opacity: opacidad })
    : new T.LineBasicMaterial({ color: srgb(T, color), transparent: opacidad < 1, opacity: opacidad });
  const l = new T.Line(g, mat); if (discontinua) l.computeLineDistances();
  return l;
}

/* Superficie z = f(u, v) sobre un cuadrado de lado `lado` centrado en el origen,
   en el plano XZ, con una malla tenue de líneas encima. */
function superficie(T, { n = 40, lado = 2, lineas = 10, colorMalla = '#8f7aa8' } = {}) {
  const geo = new T.PlaneGeometry(lado, lado, n, n); geo.rotateX(-Math.PI / 2);
  geo.setAttribute('color', new T.BufferAttribute(new Float32Array(geo.attributes.position.count * 3), 3));
  const malla = new T.Mesh(geo, new T.MeshBasicMaterial({ vertexColors: true, side: T.DoubleSide, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 }));
  const paso = n / lineas, segs = [];
  for (let k = 0; k <= lineas; k++) for (let i = 0; i < n; i++) segs.push([k * paso, i], [k * paso, i + 1], [i, k * paso], [i + 1, k * paso]);
  const lg = new T.BufferGeometry(); lg.setAttribute('position', new T.BufferAttribute(new Float32Array(segs.length * 3), 3));
  const red = new T.LineSegments(lg, new T.LineBasicMaterial({ color: srgb(T, colorMalla), transparent: true, opacity: 0.55 }));
  const grupo = new T.Group(); grupo.add(malla, red);
  const pos = geo.attributes.position, col = geo.attributes.color, lp = lg.attributes.position;
  const c = new T.Color();
  /* f(u, v) → [altura, [r, g, b] en 0–255]; u y v van de 0 a 1 en los ejes X y −Z. */
  grupo.actualizar = f => {
    const alt = new Float32Array((n + 1) * (n + 1));
    for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) {
      const k = j * (n + 1) + i, [h, rgb] = f(i / n, 1 - j / n);
      alt[k] = h; pos.setY(k, h);
      c.setRGB(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, T.SRGBColorSpace); col.setXYZ(k, c.r, c.g, c.b);
    }
    pos.needsUpdate = col.needsUpdate = true; geo.computeBoundingSphere();
    segs.forEach(([i, j], q) => { const k = j * (n + 1) + i; lp.setXYZ(q, pos.getX(k), alt[k] + 0.004, pos.getZ(k)); });
    lp.needsUpdate = true; lg.computeBoundingSphere();
  };
  return grupo;
}

/* Piso con cuadrícula en plum-line, de lado `lado`, a la altura `y`. */
function piso(T, lado = 2, div = 8, y = 0) {
  const g = new T.GridHelper(lado, div, srgb(T, '#3e2c49'), srgb(T, '#3e2c49'));
  g.position.y = y - 0.002; return g;
}

/* ---------- renderer compartido ---------- */
function asegurarRenderer() {
  if (renderer) return renderer;
  renderer = new T.WebGLRenderer({ antialias: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.setClearColor(srgb(T, '#1f1226'));
  renderer.domElement.className = 'v3d-canvas';
  return renderer;
}

let pendiente = 0;
function pedirRender(v) {
  if (v !== activa) { v.sucio = true; return; }
  if (pendiente) return;
  pendiente = requestAnimationFrame(() => { pendiente = 0; if (activa) dibujar(activa); });
}

function dibujar(v) {
  const w = v.lienzo.clientWidth, h = v.lienzo.clientHeight;
  if (!w || !h) return;
  const s = renderer.getSize(new T.Vector2());
  if (s.x !== w || s.y !== h) renderer.setSize(w, h, true);
  if (v.camara.aspect !== w / h) { v.camara.aspect = w / h; v.camara.updateProjectionMatrix(); }
  /* En lienzos angostos el texto crece, para no bajar de 13 px. */
  const k = Math.min(1.45, Math.max(1, 400 / w));
  v.escena.traverse(o => { const r = o.userData.rotulo; if (r) o.scale.set(r[0] * k, r[1] * k, 1); });
  renderer.render(v.escena, v.camara); v.sucio = false;
  globalThis.__v3dCuadros = (globalThis.__v3dCuadros || 0) + 1; // cuadros dibujados: sirve para comprobar el render bajo demanda (consola o Playwright)
}

function congelar(v) {
  /* Copia fija del último cuadro, para que la vista no quede en blanco. */
  dibujar(v);
  const c = v.copia, w = renderer.domElement.width, h = renderer.domElement.height;
  c.width = w; c.height = h; c.getContext('2d').drawImage(renderer.domElement, 0, 0);
  c.hidden = false;
}

function activar(v) {
  if (activa === v) return;
  if (activa) { congelar(activa); activa.controles.enabled = false; }
  activa = v;
  if (!v) return;
  v.lienzo.append(renderer.domElement);
  v.copia.hidden = true; v.controles.enabled = true;
  dibujar(v);
}

function elegirActiva() {
  let mejor = null, r = 0;
  for (const v of vistas) if (v.visible && v.listo && v.razon > r) { r = v.razon; mejor = v; }
  if (mejor) activar(mejor);
  else if (activa && !(activa.visible && activa.razon > 0)) { congelar(activa); activa.controles.enabled = false; activa = null; }
}

const io = typeof IntersectionObserver === 'function' ? new IntersectionObserver(es => {
  for (const e of es) { const v = e.target.__v3d; if (v) v.razon = e.isIntersecting ? e.intersectionRatio : 0; }
  elegirActiva();
}, { threshold: [0, 0.1, 0.25, 0.5, 0.75, 1] }) : null;

const ro = typeof ResizeObserver === 'function' ? new ResizeObserver(() => { if (activa) pedirRender(activa); }) : null;

/* ---------- una vista ---------- */
/**
 * crearVista(caja, opciones)
 * caja: el elemento .v3d, con un .v3d-lienzo (enfocable), un botón .v3d-reiniciar
 *       y un .v3d-estado.
 * opciones.construir(T, escena, util) → función actualizar(), que relee el estado
 *       de la página y cambia la escena. util = { rotulo, marca, linea, superficie, piso }.
 * opciones.camara: { pos: [x, y, z], mira: [x, y, z], min, max }
 * Devuelve { mostrar(), ocultar(), actualizar() }; mostrar() resuelve a true si la
 * vista 3D quedó lista y a false si hay que volver al 2D.
 */
export function crearVista(caja, opciones) {
  const lienzo = caja.querySelector('.v3d-lienzo'), estado = caja.querySelector('.v3d-estado');
  const copia = document.createElement('canvas'); copia.className = 'v3d-copia'; copia.hidden = true; copia.setAttribute('aria-hidden', 'true');
  lienzo.append(copia);
  const v = { caja, lienzo, copia, visible: false, listo: false, razon: 0, sucio: true };
  lienzo.__v3d = v; vistas.add(v);
  let actualizarEscena = null, preparando = null;

  function preparar() {
    preparando ??= cargarThree().then(() => {
      asegurarRenderer();
      const { pos, mira = [0, 0, 0], min = 1.2, max = 8 } = opciones.camara;
      v.escena = new T.Scene();
      v.camara = new T.PerspectiveCamera(40, 1, 0.05, 50);
      v.inicio = { pos: new T.Vector3(...pos), mira: new T.Vector3(...mira) };
      v.camara.position.copy(v.inicio.pos);
      v.controles = new Orbit(v.camara, renderer.domElement);
      Object.assign(v.controles, { enableDamping: false, enablePan: false, minDistance: min, maxDistance: max, minPolarAngle: 0.12, maxPolarAngle: Math.PI * 0.62, enabled: false });
      v.controles.target.copy(v.inicio.mira); v.controles.update();
      v.controles.addEventListener('change', () => pedirRender(v));
      actualizarEscena = opciones.construir(T, v.escena, { rotulo: (...a) => rotulo(T, ...a), marca: (...a) => marca(T, ...a), linea: (...a) => linea(T, ...a), superficie: o => superficie(T, o), piso: (...a) => piso(T, ...a) });
      actualizarEscena();
      v.listo = true;
    });
    return preparando;
  }

  function reiniciar() {
    if (!v.listo) return;
    v.camara.position.copy(v.inicio.pos); v.controles.target.copy(v.inicio.mira); v.controles.update(); pedirRender(v);
  }

  function girar(dTheta, dPhi, factor = 1) {
    if (!v.listo) return;
    const c = v.controles, off = v.camara.position.clone().sub(c.target), s = new T.Spherical().setFromVector3(off);
    s.theta += dTheta;
    s.phi = Math.min(c.maxPolarAngle, Math.max(c.minPolarAngle, s.phi + dPhi));
    s.radius = Math.min(c.maxDistance, Math.max(c.minDistance, s.radius * factor));
    v.camara.position.copy(c.target).add(new T.Vector3().setFromSpherical(s)); c.update(); pedirRender(v);
  }

  lienzo.addEventListener('keydown', e => {
    const p = e.shiftKey ? Math.PI / 60 : Math.PI / 18;
    const acc = { ArrowLeft: () => girar(-p, 0), ArrowRight: () => girar(p, 0), ArrowUp: () => girar(0, -p), ArrowDown: () => girar(0, p),
      '+': () => girar(0, 0, 0.88), '=': () => girar(0, 0, 0.88), PageUp: () => girar(0, 0, 0.88),
      '-': () => girar(0, 0, 1 / 0.88), PageDown: () => girar(0, 0, 1 / 0.88), r: reiniciar, R: reiniciar, Home: reiniciar }[e.key];
    if (acc) { e.preventDefault(); e.stopPropagation(); acc(); }
  });
  caja.querySelector('.v3d-reiniciar')?.addEventListener('click', reiniciar);

  return {
    async mostrar() {
      caja.hidden = false; v.visible = true;
      if (!v.listo) {
        if (estado) estado.textContent = 'Cargando la vista 3D…';
        try { await preparar(); }
        catch { v.visible = false; caja.hidden = true; if (estado) estado.textContent = ''; return false; }
        if (estado) estado.textContent = '';
      }
      io?.observe(lienzo); ro?.observe(lienzo);
      requestAnimationFrame(() => { const r = lienzo.getBoundingClientRect(); v.razon = r.bottom > 0 && r.top < innerHeight ? 0.5 : 0; elegirActiva(); pedirRender(v); });
      return true;
    },
    ocultar() {
      v.visible = false; caja.hidden = true; io?.unobserve(lienzo); ro?.unobserve(lienzo); v.razon = 0;
      if (activa === v) { v.controles.enabled = false; activa = null; elegirActiva(); }
    },
    actualizar() {
      if (!v.listo || !actualizarEscena) return;
      actualizarEscena();
      if (activa === v) pedirRender(v);
      else if (v.visible && v.razon > 0) congelarSinActivar(v);
      else v.sucio = true;
    },
  };
}

/* Si una vista visible pero inactiva cambia, se dibuja una vez en el lienzo
   compartido (fuera del árbol) y se actualiza su copia; la activa no se toca. */
function congelarSinActivar(v) {
  const prev = activa; activa = v; congelar(v); activa = prev;
  if (prev) dibujar(prev);
}
