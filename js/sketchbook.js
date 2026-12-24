'use strict';

const DIR = 'assets/plates/';
const PAGES = [
  { file: 'adventure-cover.png', title: '', place: '', cover: true },
  { file: '2025-title.svg', title: '', place: '2025', year: 2025 },
  { file: 'first-meeting-2025.svg', title: 'First Meeting', place: '2025', year: 2025 },
  { file: 'tinatangi-cafe-2025-1.svg', title: 'Tinatangi Café', place: 'December 8, 2025', year: 2025 },
  { file: 'tinatangi-cafe-2025-2.svg', title: 'Tinatangi Café', place: 'December 8, 2025', year: 2025 },
  { file: '2026-title.svg', title: '', place: '2026', year: 2026 },
  { file: 'intramuros-2026.svg', title: 'Intramuros', place: 'Jan. 3, 2026', year: 2026 },
  { file: 'vermosa-2026-1.svg', title: 'Vermosa', place: 'Jan. 24, 2026', year: 2026 },
  { file: 'vermosa-2026-2.svg', title: 'Vermosa', place: 'Jan. 24, 2026', year: 2026 },
  { file: 'vermosa-2026-3.svg', title: 'Vermosa', place: 'Jan. 24, 2026', year: 2026 },
  { file: 'via-verde-2026.svg', title: 'Via Verde Park', place: 'March 2, 2026', year: 2026 },
  { file: 'angels-cat-cafe-2026.svg', title: 'Angels Cat Cafe', place: 'March 4, 2026', year: 2026 },
  { file: 'bookchigo-2026.svg', title: 'Bookchigo', place: 'April 22, 2026', year: 2026 },
  { file: 'ayongs-adventure-2026-1.svg', title: "Ayong's Adventure Park", place: 'April 24, 2026', year: 2026 },
  { file: 'ayongs-adventure-2026-2.svg', title: "Ayong's Adventure Park", place: 'April 24, 2026', year: 2026 },
  { file: 'u-games-2026.svg', title: 'U-Games', place: 'May 19, 2026', year: 2026 },
  { file: 'peoples-park-2026-1.svg', title: "People's Park", place: 'June 3, 2026', year: 2026 },
  { file: 'peoples-park-2026-2.svg', title: "People's Park", place: 'June 3, 2026', year: 2026 },
  { file: 'peoples-park-2026-3.svg', title: "People's Park", place: 'June 3, 2026', year: 2026 },
  { file: '2027-soon.svg', title: '', place: '2027', year: 2027 }
];
PAGES.forEach(p => p.url = DIR + p.file);
const M = PAGES.length;
const LAND = 6;

const wrap = document.getElementById('sbWrap');
const stage = document.getElementById('sbStage');
const sb3d = document.getElementById('sb3d');
const book = document.getElementById('sbBook');
const capBox = document.getElementById('sbCaptions');
const hint = document.getElementById('sbHint');
const REDUCED = matchMedia('(prefers-reduced-motion: reduce)').matches;

const N = 18;
const SPAN = 0.5;
const BETA = 0.60;
let idx = 0, turn = null;
let strips = [];

function el(t, c) { const e = document.createElement(t); if (c) e.className = c; return e; }
function imgEl(i, side) {
  const im = new Image();
  im.className = 'sb-half-img ' + side;
  im.draggable = false; im.alt = ''; im.src = PAGES[i].url;
  return im;
}

function halfEl(pos, i) {
  const d = el('div', 'sb-half ' + pos);
  d.appendChild(imgEl(i, pos));
  d.appendChild(el('div', 'gutter-shade ' + pos));
  return d;
}

function buildCurl(dir, from, to) {
  strips = [];
  const c = el('div', 'curl next single');
  c.style.setProperty('--n', N);
  c.style.setProperty('--span', 1);
  let host = c;
  const page = dir === 'next' ? from : to;
  for (let i = 0; i < N; i++) {
    const strip = el('div', 'strip');
    const front = el('div', 'face front'), back = el('div', 'face back');
    front.style.backgroundImage = 'url(' + PAGES[page].url + ')';
    front.style.backgroundPositionX = 'calc(var(--bw) * ' + (-i / N) + ')';
    front.appendChild(el('div', 'sh')); front.appendChild(el('div', 'gl'));
    strip.appendChild(front); strip.appendChild(back);
    host.appendChild(strip); host = strip; strips.push(strip);
  }
  return c;
}

function applyTurn(t) {
  const captionProgress = t;
  if (turn.dir === 'prev') t = 1 - t;
  const th = Math.PI * t;
  const beta = BETA * Math.sin(Math.PI * t);
  const D = 180 / Math.PI;
  const tt = th + beta, td = 2 * beta / N;
  sb3d.style.setProperty('--tt', (tt * D).toFixed(2) + 'deg');
  sb3d.style.setProperty('--td', (td * D).toFixed(3) + 'deg');
  sb3d.style.setProperty('--shade', Math.sin(Math.PI * t).toFixed(3));
  fadeCaption(captionProgress);
  for (let i = 0; i < strips.length; i++) {
    const l1 = Math.abs(Math.cos(tt - i * td));
    const l2 = Math.abs(Math.cos(tt - (i + 1) * td));
    const st = strips[i].style;
    st.setProperty('--lit', l1.toFixed(3));
    st.setProperty('--a1', ((1 - l1) * .62).toFixed(3));
    st.setProperty('--a2', ((1 - l2) * .62).toFixed(3));
  }
}

function paint() {
  book.textContent = '';
  const tilt = document.getElementById('sbTilt');
  tilt.classList.toggle('book-open', !!turn || idx !== 0);
  const pageIndex = turn ? turn.to : idx;
  tilt.style.setProperty('--left-stack', (2 + 3 * pageIndex / (M - 1)) + 'px');
  tilt.style.setProperty('--right-stack', (5 - 3 * pageIndex / (M - 1)) + 'px');
  if (!turn) {
    const f = el('div', 'sb-full');
    const im = new Image();
    im.src = PAGES[idx].url; im.alt = PAGES[idx].title;
    im.draggable = false;
    f.appendChild(im); book.appendChild(f);
    sb3d.style.setProperty('--shade', '0');
  } else {
    const beneath = el('div', 'sb-full');
    const image = new Image();
    const underneath = turn.dir === 'next' ? turn.to : turn.from;
    image.src = PAGES[underneath].url; image.alt = PAGES[underneath].title;
    image.draggable = false;
    beneath.appendChild(image); book.appendChild(beneath);
    book.appendChild(buildCurl(turn.dir, turn.from, turn.to));
    applyTurn(turn.t);
  }
  const a = el('button', 'sb-zone sb-prev'), b = el('button', 'sb-zone sb-next');
  a.setAttribute('aria-label', 'previous page'); b.setAttribute('aria-label', 'next page');
  book.appendChild(a); book.appendChild(b);
  layout();
  caption();
  marks();
  syncZoomLayer();
  placeLoupe();
}

function caption() {
  capBox.textContent = '';
  capOut = capIn = null;
  if (turn) {
    capOut = el('p', 'sb-caption live'); capOut.textContent = PAGES[turn.from].title; capBox.appendChild(capOut);
    capIn = el('p', 'sb-caption live'); capIn.textContent = PAGES[turn.to].title; capBox.appendChild(capIn);
    fadeCaption(turn.t);
  } else {
    const p = el('p', 'sb-caption'); p.textContent = PAGES[idx].title; capBox.appendChild(p);
  }
}
let capOut = null, capIn = null;
function fadeCaption(t) {
  if (!capOut || !capIn) return;
  const out = 1 - Math.max(0, Math.min(1, (t - 0.10) / 0.28));
  const inn = Math.max(0, Math.min(1, (t - 0.56) / 0.30));
  capOut.style.opacity = out.toFixed(3);
  capIn.style.opacity = inn.toFixed(3);
}
function layout() {
  sb3d.style.setProperty('--bw', book.clientWidth + 'px');
}
addEventListener('resize', layout);

let spring = null;
function animateTo(target, onDone, stiff, damp) {
  spring = { kind: 'spring', v: 0, target: target, done: onDone, k: stiff || 150, c: damp || 22 };
  kick();
}
function tweenTo(target, dur, onDone) {
  spring = { kind: 'tween', from: turn ? turn.t : 0, target: target, dur: dur, e: 0, done: onDone };
  kick();
}
let raf = null, last = 0;
function tick(now) {
  raf = null;
  const dt = Math.min(0.032, (now - last) / 1000 || 0.016); last = now;
  if (spring && turn) {
    const s = spring;
    if (s.kind === 'tween') {
      s.e += dt;
      const k = Math.min(1, s.e / s.dur);
      turn.t = s.from + (s.target - s.from) * k;
      applyTurn(turn.t);
      if (k >= 1) { spring = null; const d = s.done; d && d(); }
    } else {
      const x = turn.t - s.target;
      s.v += (-s.k * x - s.c * s.v) * dt;
      turn.t += s.v * dt;
      if (Math.abs(turn.t - s.target) < 0.002 && Math.abs(s.v) < 0.02) {
        turn.t = s.target; spring = null;
        applyTurn(turn.t);
        const d = s.done; d && d();
      } else applyTurn(turn.t);
    }
  }
  viewSpring();
  const lmoved = loupeEase();
  if ((spring || viewActive || lmoved) && raf === null) raf = requestAnimationFrame(tick);
}
function kick() { if (raf === null) { last = performance.now(); raf = requestAnimationFrame(tick); } }

const TILT_X = 4.5, TILT_Y = 7;
const ZOOM_MIN = 0.9, ZOOM_MAX = 1.5;
const view = { rx: 0, ry: 0, z: 1, trx: 0, try_: 0, tz: 1 };
let viewActive = false;
let lastZ = 1;
function applyView() {
  sb3d.style.setProperty('--rx', view.rx.toFixed(2) + 'deg');
  sb3d.style.setProperty('--ry', view.ry.toFixed(2) + 'deg');
  sb3d.style.setProperty('--zoom', view.z.toFixed(3));
  if (view.z !== lastZ) { lastZ = view.z; placeLoupe(); }
}
function viewSpring() {
  const e = 0.14;
  let moved = false;
  for (const [k, t] of [['rx', 'trx'], ['ry', 'try_'], ['z', 'tz']]) {
    const d = view[t] - view[k];
    if (Math.abs(d) > 0.0006) { view[k] += d * e; moved = true; }
    else view[k] = view[t];
  }
  if (moved) applyView();
  viewActive = moved;
  return moved;
}
function setView(rx, ry, z) {
  view.trx = Math.max(-TILT_X, Math.min(TILT_X, rx));
  view.try_ = Math.max(-TILT_Y, Math.min(TILT_Y, ry));
  view.tz = Math.max(ZOOM_MIN, Math.min(ZOOM_MAX, z));
  viewActive = true; kick();
  syncZoom();
}
function tiltTo(cx, cy) {
  if (drag) return;
  const r = book.getBoundingClientRect();
  if (!r.width) return;
  const nx = Math.max(-1, Math.min(1, (cx - (r.left + r.width / 2)) / (r.width * 0.62)));
  const ny = Math.max(-1, Math.min(1, (cy - (r.top + r.height / 2)) / (r.height * 0.9)));
  setView(-ny * TILT_X, nx * TILT_Y, view.tz);
}
addEventListener('pointermove', e => {
  if (e.pointerType === 'touch') return;
  tiltTo(e.clientX, e.clientY);
}, { passive: true });
addEventListener('pointerout', e => { if (!e.relatedTarget) setView(0, 0, view.tz); });
addEventListener('blur', () => setView(0, 0, view.tz));
stage.addEventListener('dblclick', () => setView(view.trx, view.try_, 1));

let drag = null;
function bookRect() { return book.getBoundingClientRect() }
function hideHint() { hint.classList.add('gone') }

stage.addEventListener('pointerdown', e => {
  if (e.button !== 0) return;
  e.preventDefault();
  const onBook = e.target.closest('.sb-zone');
  stage.setPointerCapture(e.pointerId);
  hideHint();
  if (!onBook || introOn) return;
  const r = bookRect();
  const dir = (e.clientX - r.left) / r.width > 0.5 ? 'next' : 'prev';
  startTurn(dir, 0);
  drag = { dir: dir, x0: e.clientX, w: r.width, moved: 0, vel: 0, tPrev: performance.now() };
});
stage.addEventListener('pointermove', e => {
  if (!drag) return;
  const dx = e.clientX - drag.x0;
  drag.moved = Math.max(drag.moved, Math.abs(dx));
  const raw = (drag.dir === 'next' ? -dx : dx) / (drag.w * 0.62);
  const t = Math.max(0, Math.min(1, raw));
  const now = performance.now();
  drag.vel = (t - (turn ? turn.t : 0)) / Math.max(0.001, (now - drag.tPrev) / 1000);
  drag.tPrev = now;
  if (turn) { turn.t = t; applyTurn(t); }
});
function endDrag(e) {
  if (!drag) return;
  const d = drag; drag = null;
  if (!turn) return;
  if (d.moved < 6) { commit(); return; }
  const go = turn.t > 0.42 || d.vel > 1.1;
  if (go) commit(); else cancel();
}
stage.addEventListener('dragstart', e => e.preventDefault());
stage.addEventListener('selectstart', e => e.preventDefault());
stage.addEventListener('pointerup', endDrag);
stage.addEventListener('pointercancel', endDrag);

function startTurn(dir, t) {
  spring = null;
  if (turn) { idx = turn.to; turn = null; }
  shoveLoupe(dir);
  const from = idx;
  turn = { dir: dir, from: from, to: dir === 'next' ? (from + 1) % M : (from - 1 + M) % M, t: t || 0 };
  paint();
}
function commit() {
  if (!turn) return;
  if (REDUCED) { idx = turn.to; turn = null; paint(); return; }
  animateTo(1, () => { idx = turn.to; turn = null; paint(); }, 170, 26);
  kick();
}
function cancel() {
  if (!turn) return;
  animateTo(0, () => { turn = null; paint(); }, 150, 24);
  kick();
}
function step(dir) {
  if (introOn) endIntro();
  if (turn) { idx = turn.to; turn = null; }
  startTurn(dir, 0); commit();
}
function goTo(i) {
  if (introOn) endIntro();
  if (i === idx) return;
  if (turn) { idx = turn.to; turn = null; }
  const fwd = (i - idx + M) % M, back = (idx - i + M) % M;
  if (Math.min(fwd, back) === 1) { step(fwd === 1 ? 'next' : 'prev'); return; }
  idx = i; paint();
}
document.getElementById('sbLeft').onclick = () => step('prev');
document.getElementById('sbRight').onclick = () => step('next');
addEventListener('keydown', e => {
  if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  const t = e.target;
  if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable)) return;
  e.preventDefault(); hideHint();
  step(e.key === 'ArrowRight' ? 'next' : 'prev');
});

const loupe = document.getElementById('loupe');
const zRead = document.getElementById('zRead');
const loupeBtn = document.getElementById('loupeBtn');
const zInBtn = document.getElementById('zIn'), zOutBtn = document.getElementById('zOut');
const MAG = 2.3;
let loupeOn = !matchMedia('(pointer:coarse)').matches, lx = null, ly = null, lgrab = null, lTarget = null;

function loupeSize() { return Math.round(Math.max(165, Math.min(262, book.clientWidth * 0.235))); }
function bookBox() {
  return { x: 0, y: 0, w: book.clientWidth, h: book.clientHeight };
}
function restLoupe() {
  const b = bookBox();
  lx = b.x + b.w * 0.88; ly = b.y + b.h * 0.855;
  placeLoupe();
}
const zoomWrap = document.getElementById('zoomWrap');
const zoomInner = document.getElementById('zoomInner');
function syncZoomLayer() {
  zoomInner.textContent = '';
  for (const c of book.children) {
    if (c.classList.contains('sb-zone')) continue;
    zoomInner.appendChild(c.cloneNode(true));
  }
}
function placeLoupe() {
  if (lx === null) return;
  const B = bookBox(), bw = B.w, bh = B.h;
  if (!bw) return;
  const R = loupeSize() / 2, bez = R * 2 * 0.058;
  loupe.style.setProperty('--lr', R * 2 + 'px');
  loupe.style.transform = 'translate3d(' + (lx - R).toFixed(1) + 'px,' + (ly - R).toFixed(1) + 'px,0)';
  if (loupeOn) loupe.classList.add('on');

  const z = view.z, cx = bw / 2, cy = bh / 2;
  const x0 = cx + (bw * .012 - cx) * z, x1 = cx + (bw * .988 - cx) * z;
  const y0 = cy + (bh * .02 - cy) * z, y1 = cy + (bh * .98 - cy) * z;
  const nx = Math.max(x0, Math.min(lx, x1));
  const ny = Math.max(y0, Math.min(ly, y1));
  const inside = (lx > x0 && lx < x1 && ly > y0 && ly < y1)
    ? Math.min(lx - x0, x1 - lx, ly - y0, y1 - ly)
    : -Math.hypot(lx - nx, ly - ny);
  const k = Math.max(0, Math.min(1, (inside + R * 0.30) / (R * 0.55)));

  zoomWrap.style.opacity = (loupeOn ? k : 0).toFixed(3);
  if (k <= 0.002) return;
  const r = (R - bez).toFixed(1);
  const mask = 'radial-gradient(circle ' + r + 'px at ' + lx.toFixed(1) + 'px ' + ly.toFixed(1) + 'px,'
    + '#000 calc(100% - 1px),transparent 100%)';
  zoomWrap.style.webkitMaskImage = mask;
  zoomWrap.style.maskImage = mask;
  const px = cx + (lx - cx) / z, py = cy + (ly - cy) / z, s = MAG * z;
  zoomInner.style.transform = 'translate(' + (lx - px * s).toFixed(1) + 'px,' + (ly - py * s).toFixed(1) + 'px) '
    + 'scale(' + s.toFixed(4) + ')';
}
function shoveLoupe(dir) {
  if (!loupeOn || lx === null || lgrab) return;
  const b = bookBox();
  const nx = (b.w / 2 + (lx - b.x - b.w / 2) / view.z) / b.w, ny = (b.h / 2 + (ly - b.y - b.h / 2) / view.z) / b.h;
  if (nx < 0.02 || nx > 0.98 || ny < 0.17 || ny > 0.83) return;
  lTarget = { x: b.x + b.w * (dir === 'next' ? 0.12 : 0.88), y: b.y + b.h * 0.855 };
  kick();
}
function loupeEase() {
  if (!lTarget) return false;
  if (lgrab) { lTarget = null; return false; }
  const dx = lTarget.x - lx, dy = lTarget.y - ly;
  if (Math.abs(dx) < 0.5 && Math.abs(dy) < 0.5) { lx = lTarget.x; ly = lTarget.y; lTarget = null; placeLoupe(); return false; }
  lx += dx * 0.17; ly += dy * 0.17; placeLoupe();
  return true;
}
loupe.addEventListener('pointerdown', e => {
  if (!loupeOn || e.button !== 0) return;
  e.preventDefault(); e.stopPropagation();
  lTarget = null;
  lgrab = { cx: e.clientX, cy: e.clientY, lx0: lx, ly0: ly };
  loupe.classList.add('held');
  loupe.setPointerCapture(e.pointerId);
  hideHint();
});
loupe.addEventListener('pointermove', e => {
  if (!lgrab) return;
  const b = bookBox(), R = loupeSize() / 2;
  lx = Math.max(b.x - R * 0.7, Math.min(b.x + b.w + R * 0.7, lgrab.lx0 + (e.clientX - lgrab.cx)));
  ly = Math.max(b.y - R * 0.7, Math.min(b.y + b.h + R * 1.0, lgrab.ly0 + (e.clientY - lgrab.cy)));
  placeLoupe();
});
function dropLoupe() { lgrab = null; loupe.classList.remove('held'); }
loupe.addEventListener('pointerup', dropLoupe);
loupe.addEventListener('pointercancel', dropLoupe);
function setLoupe(enabled) {
  loupeOn = enabled;
  loupeBtn.setAttribute('aria-pressed', String(loupeOn));
  loupeBtn.textContent = 'Magnifying glass: ' + (loupeOn ? 'On' : 'Off');
  loupe.classList.toggle('on', loupeOn);
  if (loupeOn && lx === null) restLoupe();
  else placeLoupe();
}
try {
  const savedLoupe = localStorage.getItem('adventure-magnifier');
  if (savedLoupe !== null) loupeOn = savedLoupe === 'on';
} catch (_) {}
setLoupe(loupeOn);
loupeBtn.addEventListener('click', () => {
  setLoupe(!loupeOn);
  try { localStorage.setItem('adventure-magnifier', loupeOn ? 'on' : 'off'); } catch (_) {}
});
addEventListener('resize', () => { lx = null; restLoupe(); });

function syncZoom() {
  zRead.textContent = Math.round(view.tz * 100) + '%';
  zOutBtn.disabled = view.tz <= ZOOM_MIN + 0.001;
  zInBtn.disabled = view.tz >= ZOOM_MAX - 0.001;
}
zInBtn.onclick = () => { setView(view.trx, view.try_, view.tz * 1.16); hideHint(); };
zOutBtn.onclick = () => { setView(view.trx, view.try_, view.tz / 1.16); hideHint(); };

function marks() {}


let riffle = null, riffleAt = 0, introOn = false;
function endIntro() {
  introOn = false; wrap.classList.remove('intro', 'b2');
}
function riffleStep() {
  const s = riffle[riffleAt];
  wrap.classList.toggle('b2', s.bell > 0.55);
  startTurn('next', 0);
  tweenTo(1, s.dur, () => {
    idx = turn.to; turn = null;
    riffleAt++;
    if (introOn && riffleAt < riffle.length) { paint(); riffleStep(); }
    else { endIntro(); paint(); }
  });
}
function startIntro() {
  if (idx === 0) return; // Keep the front cover closed until opened by the reader.
  const coarse = matchMedia('(max-width: 640px), (pointer: coarse)').matches;
  if (coarse || REDUCED) { idx = 0; paint(); return; }
  const steps = Math.ceil((M + LAND) / M) * M;
  riffle = [];
  for (let r = 0; r < steps; r++) {
    const bell = Math.sin(Math.PI * (r / (steps - 1)));
    riffle.push({ bell: bell, dur: 0.26 - 0.19 * bell });
  }
  riffleAt = 0; introOn = true; wrap.classList.add('intro');
  riffleStep();
}

(async function boot() {
  paint(); applyView();
  await Promise.all(PAGES.map(p => {
    const im = new Image(); im.src = p.url;
    return im.decode ? im.decode().catch(() => {}) : new Promise(r => { im.onload = im.onerror = r; });
  }));
  if (document.fonts && document.fonts.ready) await document.fonts.ready.catch(() => {});
  syncZoom(); restLoupe();
  document.body.dataset.ready = '1';
  setTimeout(startIntro, 220);
})();

const backgroundToggle = document.getElementById('backgroundToggle');
function setBackground(enabled) {
  document.body.classList.toggle('show-background', enabled);
  backgroundToggle.setAttribute('aria-pressed', String(enabled));
  backgroundToggle.textContent = 'Background: ' + (enabled ? 'On' : 'Off');
}
try { setBackground(localStorage.getItem('adventure-background') !== 'off'); } catch (_) {}
backgroundToggle.addEventListener('click', () => {
  const enabled = !document.body.classList.contains('show-background');
  setBackground(enabled);
  try { localStorage.setItem('adventure-background', enabled ? 'on' : 'off'); } catch (_) {}
});
