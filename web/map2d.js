// The map drawn without WebGL: for a browser with no WebGL (graphics acceleration off, a blocked graphics card, a
// remote desktop), where MapLibre can't start (owner, Dec 23: "The map didn't load ... Could not create a WebGL
// context"). It takes the part of MapLibre's API that web/index.html uses (sources, layers, paint and layout, filters,
// images, the camera, taps and hovers, what's under a point) and draws the page's own layers with a 2D canvas, every
// style value worked out by MapLibre's own expression code (web/vendor/maplibre-style-spec.js, ISC). The street map
// (vector tiles) isn't drawn: the page shows its political map.
import * as SS from './vendor/maplibre-style-spec.js';

const SPEC = SS.latest;
const MAXLAT = 85.051129;
const TAU = 2 * Math.PI;
const mx = (lng) => ((lng + 180) / 360) * 512;
const my = (lat) => {
  const l = Math.max(-MAXLAT, Math.min(MAXLAT, lat));
  return ((180 - (180 / Math.PI) * Math.log(Math.tan(Math.PI / 4 + (l * Math.PI) / 360))) * 512) / 360;
};
const ilng = (x) => (x / 512) * 360 - 180;
const ilat = (y) => (360 / Math.PI) * Math.atan(Math.exp(((180 - (y * 360) / 512) * Math.PI) / 180)) - 90;
const HEB = /[\u0590-\u05FF]/;

function toLL(c) {
  if (!c) return null;
  if (Array.isArray(c)) return { lng: +c[0], lat: +c[1] };
  if ('lng' in c) return { lng: +c.lng, lat: +c.lat };
  if ('lon' in c) return { lng: +c.lon, lat: +c.lat };
  return null;
}
function boundsArr(b) {
  if (!b) return null;
  if (Array.isArray(b)) return Array.isArray(b[0]) ? b : [[b[0], b[1]], [b[2], b[3]]];
  if (b.toArray) return b.toArray();
  if (b._sw) return [[b._sw.lng, b._sw.lat], [b._ne.lng, b._ne.lat]];
  return null;
}
function padOf(p) {
  if (p == null) return { top: 0, bottom: 0, left: 0, right: 0 };
  if (typeof p === 'number') return { top: p, bottom: p, left: p, right: p };
  return { top: p.top || 0, bottom: p.bottom || 0, left: p.left || 0, right: p.right || 0 };
}
const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

// a feature, its coordinates projected once (512 units round the world at zoom 0), its path drawn about its own corner
function prepFeature(f) {
  const g = f && f.geometry;
  if (!g || !g.coordinates) return null;
  const t = g.type;
  const out = { properties: f.properties || {}, id: f.id, geometry: g };
  if (t === 'Point' || t === 'MultiPoint') {
    out.type = 1;
    out.pts = (t === 'Point' ? [g.coordinates] : g.coordinates).map((c) => [mx(c[0]), my(c[1]), c[0], c[1]]);
    return out;
  }
  let polys;
  if (t === 'Polygon') polys = [g.coordinates];
  else if (t === 'MultiPolygon') polys = g.coordinates;
  else if (t === 'LineString') polys = [[g.coordinates]];
  else if (t === 'MultiLineString') polys = g.coordinates.map((l) => [l]);
  else return null;
  out.type = t.includes('Line') ? 2 : 3;
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  out.polys = polys.map((rings) => rings.map((ring) => {
    const a = new Float64Array(ring.length * 2);
    for (let i = 0; i < ring.length; i++) {
      const x = mx(ring[i][0]), y = my(ring[i][1]);
      a[2 * i] = x; a[2 * i + 1] = y;
      if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
    }
    return a;
  }));
  if (!isFinite(x0)) return null;
  out.bbox = [x0, y0, x1, y1];
  return out;
}
function pathOf(f) {
  if (f.path) return f.path;
  const p = new Path2D(), ox = f.bbox[0], oy = f.bbox[1], closed = f.type === 3;
  for (const rings of f.polys) for (const a of rings) {
    if (a.length < 4) continue;
    p.moveTo(a[0] - ox, a[1] - oy);
    for (let i = 2; i < a.length; i += 2) p.lineTo(a[i] - ox, a[i + 1] - oy);
    // (no closePath: in Chrome it costs more with every ring already in the path; back to the start does the same)
    if (closed) p.lineTo(a[0] - ox, a[1] - oy);
  }
  return (f.path = p);
}
function inPolys(f, x, y) {
  const b = f.bbox;
  if (x < b[0] || x > b[2] || y < b[1] || y > b[3]) return false;
  let inside = false;
  for (const rings of f.polys) for (const a of rings) {
    for (let i = 0, j = a.length - 2; i < a.length; j = i, i += 2) {
      const xi = a[i], yi = a[i + 1], xj = a[j], yj = a[j + 1];
      if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) inside = !inside;
    }
  }
  return inside;
}

class Source {
  constructor(map, spec) { this.map = map; this.type = spec.type; this.version = 0; this.setData(spec.data); }
  setData(data) {
    this.data = data;
    const fs = !data ? [] : data.type === 'FeatureCollection' ? data.features : data.type === 'Feature' ? [data] : data.type ? [{ type: 'Feature', geometry: data, properties: {} }] : [];
    this.feats = [];
    for (const f of fs) { const p = prepFeature(f); if (p) this.feats.push(p); }
    this.version++;
    this.map._update();
    return this;
  }
}

// boxes placed so far, in a grid of cells, so a name finds what it would cover quickly
class Grid {
  constructor() { this.cells = new Map(); }
  key(i, j) { return i * 4096 + j; }
  hits(b) {
    for (let i = Math.floor(b[0] / 64); i <= Math.floor(b[2] / 64); i++) for (let j = Math.floor(b[1] / 64); j <= Math.floor(b[3] / 64); j++) {
      const c = this.cells.get(this.key(i, j));
      if (c) for (const o of c) if (o[0] < b[2] && o[2] > b[0] && o[1] < b[3] && o[3] > b[1]) return true;
    }
    return false;
  }
  add(b) {
    for (let i = Math.floor(b[0] / 64); i <= Math.floor(b[2] / 64); i++) for (let j = Math.floor(b[1] / 64); j <= Math.floor(b[3] / 64); j++) {
      const k = this.key(i, j);
      (this.cells.get(k) || this.cells.set(k, []).get(k)).push(b);
    }
  }
}

export class Map2D {
  constructor(o) {
    this.is2D = true;
    this._container = typeof o.container === 'string' ? document.getElementById(o.container) : o.container;
    this._container.replaceChildren();
    this._container.classList.add('maplibregl-map');
    this._cc = document.createElement('div');
    this._cc.className = 'maplibregl-canvas-container maplibregl-interactive';
    this._canvas = document.createElement('canvas');
    this._canvas.className = 'maplibregl-canvas';
    this._canvas.tabIndex = 0;
    this._canvas.setAttribute('aria-label', 'Map');
    Object.assign(this._canvas.style, { width: '100%', height: '100%', touchAction: 'none', display: 'block' });
    this._cc.append(this._canvas);
    this._ctrls = document.createElement('div');
    this._ctrls.className = 'maplibregl-ctrl-top-right';
    this._container.append(this._cc, this._ctrls);
    this._ctx = this._canvas.getContext('2d');
    this._snapCanvas = document.createElement('canvas');
    this._font = (getComputedStyle(document.documentElement).getPropertyValue('--font-ui') || '').trim() || 'system-ui, sans-serif';
    this._cx = 256; this._cy = 256; this._zoom = 0;
    this._minZoom = o.minZoom ?? 0; this._maxZoom = o.maxZoom ?? 22; this._maxBounds = null;
    this._copies = o.renderWorldCopies !== false;
    this._layers = []; this._byId = new Map(); this._sources = new Map(); this._images = new Map();
    this._events = new Map();
    this._moving = false; this._loaded = false; this._anim = null; this._slowFrame = false;
    this._drawn = new Map(); this._filtered = new Map();
    this.style = {
      addLayer: (layer, before) => this._addLayer(layer, before),
      addSource: (id, src) => this._addSource(id, src),
    };
    this.touchZoomRotate = { disableRotation() {}, enableRotation() {} };
    this.keyboard = { disableRotation() {}, enableRotation() {} };
    this.dragRotate = { disable() {}, enable() {} };
    const st = o.style || {};
    for (const [id, s] of Object.entries(st.sources || {})) if (s.type === 'geojson') this._addSource(id, s);
    for (const l of st.layers || []) this._addLayer(l);
    this._resize();
    this._ro = new ResizeObserver(() => { this._resize(); this._update(); });
    this._ro.observe(this._container);
    this._wire();
    setTimeout(() => { this._loaded = true; this._renderNow(); this.fire('load'); }, 0);
  }

  // ---------- events ----------
  on(type, a, b) { const fn = typeof a === 'function' ? a : b; (this._events.get(type) || this._events.set(type, []).get(type)).push(fn); return this; }
  once(type, fn) { const w = (e) => { this.off(type, w); fn(e); }; return this.on(type, w); }
  off(type, a, b) { const fn = typeof a === 'function' ? a : b; const l = this._events.get(type); if (l) { const i = l.indexOf(fn); if (i >= 0) l.splice(i, 1); } return this; }
  fire(type, data = {}) { const e = { type, target: this, ...data }; for (const fn of [...(this._events.get(type) || [])]) { try { fn(e); } catch (err) { console.error(err); } } }

  // ---------- style ----------
  _addSource(id, src) { if (src.type === 'geojson') this._sources.set(id, new Source(this, src)); this._update(); return this; }
  addSource(id, src) { return this._addSource(id, src); }
  getSource(id) { return this._sources.get(id); }
  _addLayer(layer, before) {
    const L = { ...layer, layout: { ...(layer.layout || {}) }, paint: { ...(layer.paint || {}) }, _c: {} };
    if (this._byId.has(L.id)) return this;
    const i = before ? this._layers.findIndex((x) => x.id === before) : -1;
    if (i >= 0) this._layers.splice(i, 0, L); else this._layers.push(L);
    this._byId.set(L.id, L);
    this._update();
    return this;
  }
  addLayer(layer, before) { return this._addLayer(layer, before); }
  getLayer(id) { return this._byId.get(id); }
  getStyle() { return { version: 8, sources: {}, layers: this._layers.map(({ _c, _f, ...l }) => l) }; }
  setPaintProperty(id, name, value) { const L = this._byId.get(id); if (!L) return this; L.paint[name] = value; delete L._c[`paint|${name}`]; this._update(); return this; }
  setLayoutProperty(id, name, value) { const L = this._byId.get(id); if (!L) return this; L.layout[name] = value; delete L._c[`layout|${name}`]; this._update(); return this; }
  getLayoutProperty(id, name) { const L = this._byId.get(id); return L ? L.layout[name] : undefined; }
  getPaintProperty(id, name) { const L = this._byId.get(id); return L ? L.paint[name] : undefined; }
  setFilter(id, filter) { const L = this._byId.get(id); if (!L) return this; L.filter = filter; L._f = null; this._update(); return this; }
  setLayerZoomRange(id, min, max) { const L = this._byId.get(id); if (L) { L.minzoom = min; L.maxzoom = max; this._update(); } return this; }
  addImage(name, img, opts = {}) {
    const pr = opts.pixelRatio || 1, c = document.createElement('canvas');
    const w = img.width, h = img.height;
    c.width = w; c.height = h;
    const g = c.getContext('2d');
    if (img instanceof ImageData) g.putImageData(img, 0, 0);
    else if (img.data) g.putImageData(new ImageData(new Uint8ClampedArray(img.data), w, h), 0, 0);
    else g.drawImage(img, 0, 0);
    this._images.set(name, { canvas: c, w: w / pr, h: h / pr });
    this._update();
  }
  hasImage(name) { return this._images.has(name); }
  removeImage(name) { this._images.delete(name); this._update(); }
  addControl(ctrl) {
    const text = ctrl && ctrl.options && ctrl.options.customAttribution;
    if (text) {
      const d = document.createElement('div');
      d.className = 'maplibregl-ctrl maplibregl-ctrl-attrib';
      d.textContent = Array.isArray(text) ? text.join(' | ') : text;
      this._ctrls.append(d);
    }
    return this;
  }
  _prop(L, kind, name) {
    const k = `${kind}|${name}`, c = L._c;
    if (c[k]) return c[k];
    const sp = (SPEC[`${kind}_${L.type}`] || {})[name];
    const value = L[kind][name];
    let e = null;
    if (sp && value !== undefined) {
      try {
        const n = SS.normalizePropertyExpression(value, sp);
        e = n.kind === 'constant' ? { k: 1, v: n.evaluate({ zoom: 0 }) } : { k: 0, n };
      } catch (err) { console.warn('map2d', L.id, name, err.message); }
    }
    if (!e) {
      let v = sp ? sp.default : undefined;
      if (sp && sp.type === 'color' && typeof v === 'string') v = SS.Color.parse(v);
      e = { k: 1, v };
    }
    return (c[k] = e);
  }
  _ev(L, kind, name, f) {
    const e = this._prop(L, kind, name);
    if (e.k) return e.v;
    try { return e.n.evaluate({ zoom: this._zoom }, f); } catch (err) { return undefined; }
  }
  _filter(L) {
    if (L._f === null || L._f === undefined) {
      try { L._f = L.filter ? SS.featureFilter(L.filter) : { filter: () => true }; } catch (err) { console.warn('map2d filter', L.id, err.message); L._f = { filter: () => true }; }
    }
    return L._f;
  }
  _shown(L) { return (L.layout.visibility || 'visible') !== 'none' && this._zoom >= (L.minzoom ?? 0) && this._zoom < (L.maxzoom ?? 24); }
  _featsOf(L) {
    const src = this._sources.get(L.source);
    if (!src) return [];
    const ff = this._filter(L), g = { zoom: this._zoom };
    const out = [];
    for (const f of src.feats) { let ok = true; try { ok = ff.filter(g, f); } catch (e) { ok = false; } if (ok) out.push(f); }
    return out;
  }

  // ---------- the camera ----------
  get _scale() { return 2 ** this._zoom; }
  _resize() {
    const r = this._container.getBoundingClientRect();
    this._w = Math.max(1, r.width); this._h = Math.max(1, r.height);
    this._dpr = Math.min(window.devicePixelRatio || 1, 2);
    this._canvas.width = Math.round(this._w * this._dpr); this._canvas.height = Math.round(this._h * this._dpr);
  }
  resize() { this._resize(); this._update(); return this; }
  getContainer() { return this._container; }
  getCanvas() { return this._canvas; }
  getCanvasContainer() { return this._cc; }
  getZoom() { return this._zoom; }
  getCenter() { const lng = ilng(this._cx), lat = ilat(this._cy); return window.maplibregl && window.maplibregl.LngLat ? new window.maplibregl.LngLat(lng, lat) : { lng, lat }; }
  getBounds() { const a = this.unproject([0, this._h]), b = this.unproject([this._w, 0]); return window.maplibregl ? new window.maplibregl.LngLatBounds(a, b) : [[a.lng, a.lat], [b.lng, b.lat]]; }
  getMinZoom() { return this._minZoom; }
  getMaxZoom() { return this._maxZoom; }
  setMinZoom(z) { this._minZoom = z ?? 0; this._clamp(); this._update(); return this; }
  setMaxZoom(z) { this._maxZoom = z ?? 22; this._clamp(); this._update(); return this; }
  setMaxBounds(b) { const a = boundsArr(b); this._maxBounds = a ? [mx(a[0][0]), my(a[1][1]), mx(a[1][0]), my(a[0][1])] : null; this._clamp(); this._update(); return this; }
  setRenderWorldCopies(v) { this._copies = v !== false; this._update(); return this; }
  getRenderWorldCopies() { return this._copies; }
  loaded() { return this._loaded; }
  isMoving() { return this._moving; }
  project(ll) { const p = toLL(ll), s = this._scale; return { x: (mx(p.lng) - this._cx) * s + this._w / 2, y: (my(p.lat) - this._cy) * s + this._h / 2 }; }
  unproject(pt) {
    const x = Array.isArray(pt) ? pt[0] : pt.x, y = Array.isArray(pt) ? pt[1] : pt.y, s = this._scale;
    const lng = ilng(this._cx + (x - this._w / 2) / s), lat = ilat(this._cy + (y - this._h / 2) / s);
    return window.maplibregl && window.maplibregl.LngLat ? new window.maplibregl.LngLat(lng, lat) : { lng, lat };
  }
  _clamp() {
    this._zoom = Math.max(this._minZoom, Math.min(this._maxZoom, this._zoom));
    if (this._maxBounds) {
      const [x0, y0, x1, y1] = this._maxBounds;
      this._cx = Math.max(x0, Math.min(x1, this._cx)); this._cy = Math.max(y0, Math.min(y1, this._cy));
    }
    this._cy = Math.max(0, Math.min(512, this._cy));
    if (!this._copies && !this._maxBounds) this._cx = Math.max(0, Math.min(512, this._cx));
  }
  _set(cx, cy, z) { this._cx = cx; this._cy = cy; this._zoom = z; this._clamp(); }
  _camOf(o) {
    const c = toLL(o.center), z = o.zoom ?? this._zoom;
    return { cx: c ? mx(c.lng) : this._cx, cy: c ? my(c.lat) : this._cy, z };
  }
  _startMove(orig) { if (!this._moving) { this._moving = true; this.fire('movestart', orig ? { originalEvent: orig } : {}); } }
  _endMove(orig) { if (this._moving) { this._moving = false; this.fire('moveend', orig ? { originalEvent: orig } : {}); } this._update(true); }
  jumpTo(o) {
    this.stop();
    const t = this._camOf(o || {});
    this._set(t.cx, t.cy, t.z);
    this._startMove(); this.fire('move'); this._endMove();
    return this;
  }
  easeTo(o) {
    this.stop();
    const d = o.duration ?? 500;
    if (!d || matchMedia('(prefers-reduced-motion: reduce)').matches && !o.essential) return this.jumpTo(o);
    const a = { cx: this._cx, cy: this._cy, z: this._zoom }, b = this._camOf(o);
    // (the shorter way round the world)
    if (this._copies) { while (b.cx - a.cx > 256) b.cx -= 512; while (a.cx - b.cx > 256) b.cx += 512; }
    const t0 = performance.now();
    this._startMove();
    const step = (now) => {
      const t = Math.min(1, (now - t0) / d), k = ease(t);
      // (the centre moves evenly on the screen while the zoom changes: interpolated at each zoom's scale)
      const z = a.z + (b.z - a.z) * k;
      const sa = 2 ** a.z, sb = 2 ** b.z, s = 2 ** z;
      const u = sa === sb ? k : (1 - sa / s) / (1 - sa / sb);
      this._set(a.cx + (b.cx - a.cx) * u, a.cy + (b.cy - a.cy) * u, z);
      this.fire('move');
      this._update();
      if (t < 1) this._anim = requestAnimationFrame(step);
      else { this._anim = null; if (this._copies) this._cx = ((this._cx % 512) + 512) % 512; this._endMove(); }
    };
    this._anim = requestAnimationFrame(step);
    return this;
  }
  flyTo(o) { return this.easeTo({ duration: 800, ...o }); }
  stop() { if (this._anim) { cancelAnimationFrame(this._anim); this._anim = null; this._endMove(); } return this; }
  zoomIn(o = {}) { return this.easeTo({ ...o, zoom: this._zoom + 1, duration: o.duration ?? 300 }); }
  zoomOut(o = {}) { return this.easeTo({ ...o, zoom: this._zoom - 1, duration: o.duration ?? 300 }); }
  cameraForBounds(bounds, o = {}) {
    const b = boundsArr(bounds);
    if (!b) return undefined;
    const x0 = mx(b[0][0]), x1 = mx(b[1][0]), y0 = my(b[1][1]), y1 = my(b[0][1]);
    const p = padOf(o.padding), aw = this._w - p.left - p.right, ah = this._h - p.top - p.bottom;
    if (aw <= 0 || ah <= 0 || x1 <= x0 || y1 <= y0) return undefined;
    const s = Math.min(aw / (x1 - x0), ah / (y1 - y0));
    let z = Math.log2(s);
    if (o.maxZoom != null) z = Math.min(z, o.maxZoom);
    z = Math.min(z, this._maxZoom);
    const sc = 2 ** z;
    const cx = (x0 + x1) / 2 - (p.left - p.right) / 2 / sc, cy = (y0 + y1) / 2 - (p.top - p.bottom) / 2 / sc;
    const lng = ilng(cx), lat = ilat(cy);
    return { center: window.maplibregl && window.maplibregl.LngLat ? new window.maplibregl.LngLat(lng, lat) : { lng, lat }, zoom: z, bearing: 0, pitch: 0 };
  }
  fitBounds(bounds, o = {}) {
    const cam = this.cameraForBounds(bounds, o);
    if (!cam) return this;
    return o.duration === 0 || o.animate === false ? this.jumpTo(cam) : this.easeTo({ ...cam, duration: o.duration ?? 600 });
  }
  remove() { this.stop(); this._ro.disconnect(); for (const off of this._unwire || []) off(); this._container.replaceChildren(); this._container.classList.remove('maplibregl-map'); }
  triggerRepaint() { this._update(); }

  // ---------- taps, drags, the wheel, two fingers ----------
  _wire() {
    const cv = this._canvas, P = new Map();
    let start = null, pinch = null, wheelEnd = 0;
    const pt = (e) => { const r = cv.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; };
    const at = (p) => ({ point: p, lngLat: this.unproject(p) });
    const zoomAround = (p, z) => {
      const s0 = this._scale, wx = this._cx + (p.x - this._w / 2) / s0, wy = this._cy + (p.y - this._h / 2) / s0;
      const z1 = Math.max(this._minZoom, Math.min(this._maxZoom, z)), s1 = 2 ** z1;
      this._set(wx - (p.x - this._w / 2) / s1, wy - (p.y - this._h / 2) / s1, z1);
    };
    const down = (e) => {
      if (e.button > 0) return;
      cv.setPointerCapture(e.pointerId);
      this.stop();
      P.set(e.pointerId, pt(e));
      if (P.size === 1) start = { ...pt(e), cx: this._cx, cy: this._cy, t: performance.now(), moved: false, id: e.pointerId };
      if (P.size === 2) {
        const [a, b] = [...P.values()];
        const mid = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }, s = this._scale;
        pinch = { d: Math.hypot(a.x - b.x, a.y - b.y) || 1, z: this._zoom, wx: this._cx + (mid.x - this._w / 2) / s, wy: this._cy + (mid.y - this._h / 2) / s };
        if (start) start.moved = true;
        this._startMove(e);
      }
    };
    const move = (e) => {
      const p = pt(e);
      if (!P.has(e.pointerId)) { if (e.pointerType === 'mouse') this.fire('mousemove', { ...at(p), originalEvent: e }); return; }
      P.set(e.pointerId, p);
      if (P.size >= 2 && pinch) {
        const [a, b] = [...P.values()];
        const mid = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }, z = Math.max(this._minZoom, Math.min(this._maxZoom, pinch.z + Math.log2(Math.hypot(a.x - b.x, a.y - b.y) / pinch.d))), s = 2 ** z;
        this._set(pinch.wx - (mid.x - this._w / 2) / s, pinch.wy - (mid.y - this._h / 2) / s, z);
        this.fire('move', { originalEvent: e }); this._update();
        return;
      }
      if (!start) return;
      const dx = p.x - start.x, dy = p.y - start.y;
      if (!start.moved && Math.hypot(dx, dy) < (e.pointerType === 'touch' ? 8 : 3)) return;
      if (!start.moved) { start.moved = true; cv.style.cursor = 'grabbing'; this._startMove(e); }
      const s = this._scale;
      this._set(start.cx - dx / s, start.cy - dy / s, this._zoom);
      this.fire('move', { originalEvent: e }); this._update();
    };
    const up = (e) => {
      if (!P.has(e.pointerId)) return;
      P.delete(e.pointerId);
      if (P.size < 2) pinch = null;
      if (P.size === 1) { const [id, q] = [...P.entries()][0]; start = { ...q, cx: this._cx, cy: this._cy, t: performance.now(), moved: true, id }; return; }
      if (!start) return;
      const was = start; start = null; cv.style.cursor = '';
      if (was.moved) { if (this._copies) this._cx = ((this._cx % 512) + 512) % 512; this._endMove(e); }
      else if (e.type === 'pointerup') this.fire('click', { ...at(pt(e)), originalEvent: e });
    };
    const wheel = (e) => {
      e.preventDefault();
      this.stop();
      const p = pt(e), d = e.deltaMode === 1 ? e.deltaY * 40 : e.deltaMode === 2 ? e.deltaY * 400 : e.deltaY;
      this._startMove(e);
      zoomAround(p, this._zoom - Math.max(-1, Math.min(1, d / (e.ctrlKey ? 100 : 300))));
      this.fire('move', { originalEvent: e }); this._update();
      clearTimeout(wheelEnd);
      wheelEnd = setTimeout(() => this._endMove(e), 200);
    };
    const dbl = (e) => {
      e.preventDefault();
      const p = pt(e), s0 = this._scale, wx = this._cx + (p.x - this._w / 2) / s0, wy = this._cy + (p.y - this._h / 2) / s0;
      const z1 = Math.min(this._maxZoom, this._zoom + (e.shiftKey ? -1 : 1)), s1 = 2 ** z1;
      this.easeTo({ center: [ilng(wx - (p.x - this._w / 2) / s1), ilat(wy - (p.y - this._h / 2) / s1)], zoom: z1, duration: 250 });
    };
    const key = (e) => {
      const s = this._scale, step = 100 / s;
      const k = { ArrowLeft: [-step, 0], ArrowRight: [step, 0], ArrowUp: [0, -step], ArrowDown: [0, step] }[e.key];
      if (k) { e.preventDefault(); this.easeTo({ center: [ilng(this._cx + k[0]), ilat(this._cy + k[1])], duration: 150 }); }
      else if (e.key === '+' || e.key === '=') this.zoomIn();
      else if (e.key === '-' || e.key === '_') this.zoomOut();
    };
    const leave = () => { if (!P.size) cv.style.cursor = ''; };
    const opts = { passive: false };
    cv.addEventListener('pointerdown', down);
    cv.addEventListener('pointermove', move);
    cv.addEventListener('pointerup', up);
    cv.addEventListener('pointercancel', up);
    cv.addEventListener('wheel', wheel, opts);
    cv.addEventListener('dblclick', dbl);
    cv.addEventListener('keydown', key);
    cv.addEventListener('mouseleave', leave);
    this._unwire = [() => cv.removeEventListener('pointerdown', down), () => cv.removeEventListener('pointermove', move), () => cv.removeEventListener('pointerup', up),
      () => cv.removeEventListener('pointercancel', up), () => cv.removeEventListener('wheel', wheel, opts), () => cv.removeEventListener('dblclick', dbl), () => cv.removeEventListener('keydown', key)];
  }

  // ---------- drawing ----------
  // A frame: the whole map, or (while it moves, when drawing it all takes long) the last picture moved and scaled, and
  // the whole map again once it stops
  _update(full) {
    if (full) this._full = true;
    if (this._raf) return this;
    this._raf = requestAnimationFrame(() => {
      this._raf = 0;
      if (!this._loaded) return;
      if (this._moving && this._slowFrame && !this._full && this._snap) this._drawSnap();
      else this._renderNow();
      this._full = false;
    });
    return this;
  }
  _drawSnap() {
    const g = this._ctx, sn = this._snap, k = 2 ** (this._zoom - sn.zoom), s = this._scale, d = this._dpr;
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.fillStyle = sn.bg; g.fillRect(0, 0, this._canvas.width, this._canvas.height);
    // where the old picture's corner is now
    let dx = sn.cx - this._cx;
    if (this._copies) { while (dx > 256) dx -= 512; while (dx < -256) dx += 512; }
    const x = (dx * s + this._w / 2 - (sn.w / 2) * k) * d, y = ((sn.cy - this._cy) * s + this._h / 2 - (sn.h / 2) * k) * d;
    g.drawImage(this._snapCanvas, x, y, sn.w * k * d, sn.h * k * d);
  }
  _copiesNow() {
    if (!this._copies) return [0];
    const s = this._scale, W = 512 * s, out = [];
    for (let k = Math.floor((this._cx * s - this._w / 2) / W) - 1; k <= Math.floor((this._cx * s + this._w / 2) / W) + 1; k++) {
      const x0 = (512 * k - this._cx) * s + this._w / 2;
      if (x0 < this._w && x0 + W > 0) out.push(k);
    }
    return out.length ? out : [0];
  }
  _renderNow() {
    const t0 = performance.now();
    const g = this._ctx, d = this._dpr, s = this._scale, W = this._w, H = this._h, copies = this._copiesNow();
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.globalAlpha = 1;
    g.clearRect(0, 0, this._canvas.width, this._canvas.height);
    this._drawn = new Map(); this._filtered = new Map();
    let bg = '#ffffff';
    // what each layer shows, then the names placed (higher layers first)
    for (const L of this._layers) if (L.type !== 'background' && this._shown(L)) this._filtered.set(L.id, this._featsOf(L));
    const placed = this._place(copies);
    for (const L of this._layers) {
      if (!this._shown(L)) continue;
      const feats = this._filtered.get(L.id) || [];
      if (L.type === 'background') {
        const c = this._ev(L, 'paint', 'background-color'), o = this._ev(L, 'paint', 'background-opacity') ?? 1;
        g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = o; g.fillStyle = bg = c ? c.toString() : bg; g.fillRect(0, 0, this._canvas.width, this._canvas.height);
      } else if (L.type === 'fill') this._drawFill(L, feats, copies);
      else if (L.type === 'line') this._drawLine(L, feats, copies);
      else if (L.type === 'circle') this._drawCircle(L, feats, copies);
      else if (L.type === 'symbol') this._drawSymbols(L, placed.get(L.id) || []);
    }
    g.globalAlpha = 1;
    g.setLineDash([]);
    // the picture kept, to move while the map moves
    const sc = this._snapCanvas;
    if (sc.width !== this._canvas.width || sc.height !== this._canvas.height) { sc.width = this._canvas.width; sc.height = this._canvas.height; }
    const sg = sc.getContext('2d');
    sg.setTransform(1, 0, 0, 1, 0, 0); sg.clearRect(0, 0, sc.width, sc.height); sg.drawImage(this._canvas, 0, 0);
    this._snap = { cx: this._cx, cy: this._cy, zoom: this._zoom, w: W, h: H, bg };
    this._slowFrame = performance.now() - t0 > 28;
    this.fire('render');
    if (!this._moving) this.fire('idle');
  }
  _visible(f, k) {
    const s = this._scale, b = f.bbox;
    const x0 = (b[0] + 512 * k - this._cx) * s + this._w / 2, x1 = (b[2] + 512 * k - this._cx) * s + this._w / 2;
    const y0 = (b[1] - this._cy) * s + this._h / 2, y1 = (b[3] - this._cy) * s + this._h / 2;
    return x1 >= -2 && x0 <= this._w + 2 && y1 >= -2 && y0 <= this._h + 2;
  }
  _toFeat(f, k) { return f; }
  _place2(f, k, g) {
    const s = this._scale, d = this._dpr;
    g.setTransform(d * s, 0, 0, d * s, d * ((f.bbox[0] + 512 * k - this._cx) * s + this._w / 2), d * ((f.bbox[1] - this._cy) * s + this._h / 2));
  }
  _drawFill(L, feats, copies) {
    const g = this._ctx;
    for (const f of feats) {
      if (f.type !== 3) continue;
      const o = this._ev(L, 'paint', 'fill-opacity', f), c = this._ev(L, 'paint', 'fill-color', f);
      if (!c || !(o > 0) || c.a === 0) continue;
      g.globalAlpha = Math.min(1, o);
      g.fillStyle = c.toString();
      const p = pathOf(f);
      for (const k of copies) { if (!this._visible(f, k)) continue; this._place2(f, k, g); g.fill(p, 'evenodd'); }
    }
  }
  _drawLine(L, feats, copies) {
    const g = this._ctx, s = this._scale;
    g.lineCap = this._ev(L, 'layout', 'line-cap') || 'butt';
    g.lineJoin = this._ev(L, 'layout', 'line-join') || 'miter';
    for (const f of feats) {
      if (f.type === 1) continue;
      const w = this._ev(L, 'paint', 'line-width', f), o = this._ev(L, 'paint', 'line-opacity', f), c = this._ev(L, 'paint', 'line-color', f);
      if (!(w > 0) || !(o > 0) || !c || c.a === 0) continue;
      const dash = this._ev(L, 'paint', 'line-dasharray', f);
      g.globalAlpha = Math.min(1, o);
      g.strokeStyle = c.toString();
      g.lineWidth = w / s;
      g.setLineDash(Array.isArray(dash) && dash.length ? dash.map((x) => (x * Math.max(w, 1)) / s) : []);
      const p = pathOf(f);
      for (const k of copies) { if (!this._visible(f, k)) continue; this._place2(f, k, g); g.stroke(p); }
    }
    g.setLineDash([]);
  }
  _drawCircle(L, feats, copies) {
    const g = this._ctx, d = this._dpr, s = this._scale, out = [];
    g.setTransform(d, 0, 0, d, 0, 0);
    for (const f of feats) {
      if (f.type !== 1) continue;
      const r = this._ev(L, 'paint', 'circle-radius', f), c = this._ev(L, 'paint', 'circle-color', f), o = this._ev(L, 'paint', 'circle-opacity', f);
      const sw = this._ev(L, 'paint', 'circle-stroke-width', f) || 0, sc = this._ev(L, 'paint', 'circle-stroke-color', f), so = this._ev(L, 'paint', 'circle-stroke-opacity', f) ?? 1;
      if (!(r >= 0)) continue;
      for (const p of f.pts) for (const k of copies) {
        const x = (p[0] + 512 * k - this._cx) * s + this._w / 2, y = (p[1] - this._cy) * s + this._h / 2;
        if (x < -r - sw || x > this._w + r + sw || y < -r - sw || y > this._h + r + sw) continue;
        g.beginPath(); g.arc(x, y, Math.max(0, r), 0, TAU);
        if (c && o > 0 && c.a > 0) { g.globalAlpha = Math.min(1, o); g.fillStyle = c.toString(); g.fill(); }
        if (sw > 0 && sc && so > 0 && sc.a > 0) { g.globalAlpha = Math.min(1, so); g.strokeStyle = sc.toString(); g.lineWidth = sw; g.stroke(); }
        out.push({ f, k, p, x, y, r: r + sw / 2 });
      }
    }
    this._drawn.set(L.id, out);
  }
  _cssFont(stack, px) {
    const n = Array.isArray(stack) ? stack.join(' ') : String(stack || '');
    const w = /Black|Heavy/.test(n) ? 800 : /Bold/.test(n) ? 700 : /Semi ?bold/i.test(n) ? 600 : /Medium/.test(n) ? 500 : /Light/.test(n) ? 300 : 400;
    return `${/Italic|Oblique/.test(n) ? 'italic ' : ''}${w} ${px.toFixed(2)}px ${this._font}`;
  }
  // a name's lines, each a row of runs (a run: its text, its font), measured
  _layout(L, f, tf) {
    const g = this._ctx, size = this._ev(L, 'layout', 'text-size', f) || 16, base = this._ev(L, 'layout', 'text-font', f);
    const lh = (this._ev(L, 'layout', 'text-line-height', f) || 1.2) * size, ls = (this._ev(L, 'layout', 'text-letter-spacing', f) || 0) * size;
    const maxW = (this._ev(L, 'layout', 'text-max-width', f) ?? 10) * size;
    const sections = typeof tf === 'string' ? [{ text: tf }] : (tf && tf.sections) || [];
    const lines = [[]];
    for (const sec of sections) {
      if (!sec.text) continue;
      const px = size * (sec.scale || 1), font = this._cssFont(sec.fontStack || base, px);
      sec.text.split('\n').forEach((part, i) => { if (i) lines.push([]); if (part) lines[lines.length - 1].push({ text: part, font, px }); });
    }
    if ('letterSpacing' in g) g.letterSpacing = `${ls}px`;
    const measure = (r) => { g.font = r.font; return g.measureText(r.text).width; };
    const out = [];
    for (const runs of lines) {
      if (runs.length === 1 && maxW > 0 && measure(runs[0]) > maxW) {
        // (one font: wrapped at spaces, as the map does, to the widest line it allows)
        const words = runs[0].text.split(' ');
        let cur = '';
        for (const w of words) {
          const t = cur ? `${cur} ${w}` : w;
          if (cur && measure({ text: t, font: runs[0].font }) > maxW) { out.push([{ ...runs[0], text: cur }]); cur = w; } else cur = t;
        }
        if (cur) out.push([{ ...runs[0], text: cur }]);
      } else out.push(runs);
    }
    const rows = out.filter((r) => r.length).map((runs) => {
      for (const r of runs) r.w = measure(r);
      const rtl = runs.some((r) => HEB.test(r.text));
      return { runs: rtl ? [...runs].reverse() : runs, w: runs.reduce((a, r) => a + r.w, 0) };
    });
    if ('letterSpacing' in g) g.letterSpacing = '0px';
    if (!rows.length) return null;
    return { rows, w: Math.max(...rows.map((r) => r.w)), h: rows.length * lh, lh, size, ls };
  }
  _box(anchor, x, y, w, h) {
    const a = anchor || 'center';
    const bx = /left/.test(a) ? x : /right/.test(a) ? x - w : x - w / 2;
    const by = /^top/.test(a) ? y : /^bottom/.test(a) ? y - h : y - h / 2;
    return [bx, by, bx + w, by + h];
  }
  _place(copies) {
    const grid = new Grid(), out = new Map(), s = this._scale, W = this._w, H = this._h;
    for (let li = this._layers.length - 1; li >= 0; li--) {
      const L = this._layers[li];
      if (L.type !== 'symbol' || !this._shown(L)) continue;
      const items = [];
      let feats = this._filtered.get(L.id) || [];
      if (this._prop(L, 'layout', 'symbol-sort-key').k === 0 || this._prop(L, 'layout', 'symbol-sort-key').v != null) {
        feats = feats.map((f) => [this._ev(L, 'layout', 'symbol-sort-key', f) ?? 0, f]).sort((a, b) => a[0] - b[0]).map((x) => x[1]);
      }
      const iAllow = this._ev(L, 'layout', 'icon-allow-overlap'), iIgnore = this._ev(L, 'layout', 'icon-ignore-placement');
      const tAllow = this._ev(L, 'layout', 'text-allow-overlap'), tIgnore = this._ev(L, 'layout', 'text-ignore-placement');
      for (const f of feats) {
        const pts = f.type === 1 ? f.pts : [[(f.bbox[0] + f.bbox[2]) / 2, (f.bbox[1] + f.bbox[3]) / 2]];
        const img = this._ev(L, 'layout', 'icon-image', f);
        const iname = img && (typeof img === 'string' ? img : img.name);
        const icon = iname ? this._images.get(iname) : null;
        const tf = this._ev(L, 'layout', 'text-field', f);
        const lay = tf && (typeof tf === 'string' ? tf : (tf.sections || []).some((x) => x.text)) ? this._layout(L, f, tf) : null;
        if (!icon && !lay) continue;
        for (const p of pts) for (const k of copies) {
          const x = (p[0] + 512 * k - this._cx) * s + W / 2, y = (p[1] - this._cy) * s + H / 2;
          if (x < -200 || x > W + 200 || y < -100 || y > H + 100) continue;
          let ib = null;
          if (icon) {
            const isz = this._ev(L, 'layout', 'icon-size', f) ?? 1, w = icon.w * isz, h = icon.h * isz, ip = this._ev(L, 'layout', 'icon-padding', f) ?? 2;
            ib = [x - w / 2, y - h / 2, x + w / 2, y + h / 2];
            if (!iAllow && grid.hits([ib[0] - ip, ib[1] - ip, ib[2] + ip, ib[3] + ip])) continue;
          }
          let tb = null, anchor = null;
          if (lay) {
            // (the map's own boxes are its letters' whole squares, a few pixels round the words: as many names as it shows)
            const tp = (this._ev(L, 'layout', 'text-padding', f) ?? 2) + lay.size * 0.25, em = lay.size;
            const va = this._ev(L, 'layout', 'text-variable-anchor', f);
            const cands = [];
            if (Array.isArray(va) && va.length) {
              const r = this._ev(L, 'layout', 'text-radial-offset', f) ?? 0, h = r / Math.SQRT2;
              const off = { center: [0, 0], left: [r, 0], right: [-r, 0], top: [0, r], bottom: [0, -r], 'top-left': [h, h], 'top-right': [-h, h], 'bottom-left': [h, -h], 'bottom-right': [-h, -h] };
              for (const a of va) cands.push([a, off[a] || [0, 0]]);
            } else cands.push([this._ev(L, 'layout', 'text-anchor', f) || 'center', this._ev(L, 'layout', 'text-offset', f) || [0, 0]]);
            for (const [a, o] of cands) {
              const b = this._box(a, x + o[0] * em, y + o[1] * em, lay.w, lay.h);
              if (tAllow || !grid.hits([b[0] - tp, b[1] - tp, b[2] + tp, b[3] + tp])) { tb = b; anchor = a; break; }
            }
            if (!tb) continue;
          }
          if (ib && !iIgnore) grid.add(ib);
          if (tb && !tIgnore) grid.add(tb);
          items.push({ f, k, p, x, y, icon, ib, lay, tb, anchor });
        }
      }
      out.set(L.id, items);
    }
    return out;
  }
  _drawSymbols(L, items) {
    const g = this._ctx, d = this._dpr;
    g.setTransform(d, 0, 0, d, 0, 0);
    for (const it of items) {
      const f = it.f;
      if (it.icon) {
        const o = this._ev(L, 'paint', 'icon-opacity', f) ?? 1;
        if (o > 0) { g.globalAlpha = Math.min(1, o); g.drawImage(it.icon.canvas, it.ib[0], it.ib[1], it.ib[2] - it.ib[0], it.ib[3] - it.ib[1]); }
      }
      if (it.lay) {
        const o = this._ev(L, 'paint', 'text-opacity', f) ?? 1, c = this._ev(L, 'paint', 'text-color', f);
        if (!(o > 0) || !c) continue;
        const hw = this._ev(L, 'paint', 'text-halo-width', f) || 0, hc = this._ev(L, 'paint', 'text-halo-color', f);
        const j0 = this._ev(L, 'layout', 'text-justify', f) || 'center';
        const j = j0 === 'auto' ? (/left/.test(it.anchor) ? 'left' : /right/.test(it.anchor) ? 'right' : 'center') : j0;
        const lay = it.lay, b = it.tb;
        g.globalAlpha = Math.min(1, o);
        g.textBaseline = 'middle'; g.textAlign = 'left'; g.lineJoin = 'round';
        if ('letterSpacing' in g) g.letterSpacing = `${lay.ls}px`;
        lay.rows.forEach((row, i) => {
          let x = j === 'left' ? b[0] : j === 'right' ? b[2] - row.w : b[0] + (lay.w - row.w) / 2;
          const y = b[1] + (i + 0.5) * lay.lh;
          for (const r of row.runs) {
            g.font = r.font;
            if (hw > 0 && hc && hc.a > 0) { g.strokeStyle = hc.toString(); g.lineWidth = hw * 2; g.strokeText(r.text, x, y); }
            g.fillStyle = c.toString();
            g.fillText(r.text, x, y);
            x += r.w;
          }
        });
        if ('letterSpacing' in g) g.letterSpacing = '0px';
      }
    }
    this._drawn.set(L.id, items);
  }

  // ---------- what's under a point ----------
  queryRenderedFeatures(geom, o = {}) {
    let b;
    if (Array.isArray(geom) && Array.isArray(geom[0])) b = [Math.min(geom[0][0], geom[1][0]), Math.min(geom[0][1], geom[1][1]), Math.max(geom[0][0], geom[1][0]), Math.max(geom[0][1], geom[1][1])];
    else if (!geom) b = [0, 0, this._w, this._h]; // (no point: the whole view)
    else { const p = Array.isArray(geom) ? { x: geom[0], y: geom[1] } : geom; b = [p.x, p.y, p.x, p.y]; }
    const ids = o.layers ? new Set(o.layers) : null, out = [], s = this._scale;
    const ptGeom = (p, k) => ({ type: 'Point', coordinates: [p[2] + 360 * k, p[3]] });
    const res = (L, f, geometry) => ({ type: 'Feature', id: f.id, properties: f.properties, geometry: geometry || f.geometry, layer: { id: L.id, type: L.type }, source: L.source });
    for (let li = this._layers.length - 1; li >= 0; li--) {
      const L = this._layers[li];
      if ((ids && !ids.has(L.id)) || !this._shown(L)) continue;
      if (L.type === 'circle') {
        for (const it of [...(this._drawn.get(L.id) || [])].reverse()) {
          const nx = Math.max(b[0], Math.min(it.x, b[2])), ny = Math.max(b[1], Math.min(it.y, b[3]));
          if (Math.hypot(nx - it.x, ny - it.y) <= it.r) out.push(res(L, it.f, ptGeom(it.p, it.k)));
        }
      } else if (L.type === 'symbol') {
        for (const it of [...(this._drawn.get(L.id) || [])].reverse()) {
          const hit = [it.ib, it.tb].some((q) => q && q[0] <= b[2] && q[2] >= b[0] && q[1] <= b[3] && q[3] >= b[1]);
          if (hit) out.push(res(L, it.f, it.f.type === 1 ? ptGeom(it.p, it.k) : null));
        }
      } else if (L.type === 'fill') {
        const cx = (b[0] + b[2]) / 2, cy = (b[1] + b[3]) / 2;
        const wx = this._cx + (cx - this._w / 2) / s, wy = this._cy + (cy - this._h / 2) / s;
        const feats = this._filtered.get(L.id) || [];
        for (let i = feats.length - 1; i >= 0; i--) {
          const f = feats[i];
          if (f.type !== 3) continue;
          for (const k of this._copiesNow()) if (inPolys(f, wx - 512 * k, wy)) { out.push(res(L, f)); break; }
        }
      }
    }
    return out;
  }
}
