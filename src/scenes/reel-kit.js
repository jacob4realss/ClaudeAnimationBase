// reel-kit.js: shared pieces for the vertical flame reels: the cast in costume, sets, props, captions, the fire wipe.
// Costumes are drawn on flame() through its draw / back hooks, in body units (feet at y 0, face around y -4.5).
const REEL = (() => {
  const P = (u, pts) => pts.map(([a, b]) => [a * u, b * u]);
  const INK = '#0A1F1B', STEEL = '#AEBBB8', NIGHT = '#0D1430';
  const join = (a, b) => a && b ? (u, sw) => { a(u, sw); b(u, sw); } : a || b;

  // ---------- cast ----------
  // Doom: a flame in an iron mask and a hood. o.white: the God Emperor's robes. o.lift 0..1 raises the mask off the face.
  function doom(x, y, u, o = {}) {
    const robe = o.white ? '#F1EBDD' : '#1C6B43', trim = o.white ? '#E8B84A' : '#0F3F29', lift = o.lift || 0, eye = o.eye || '#7DFFA8';
    const back = (u, sw) => paint(P(u, [[-4.4, -8.2], [-6.2, -3], [-7.2, .3], [7.2, .3], [6.2, -3], [4.4, -8.2]]), { wash: trim, ink: INK, sw });
    const draw = (u, sw) => {
      // hood: an arch round the face with the fire coming out of the top
      const arch = (a, h, n) => Array.from({ length: n + 1 }, (_, i) => { const q = Math.PI * (1 - i / n); return [Math.cos(q) * a, -4.4 - Math.pow(Math.sin(q), .8) * h - (i === n / 2 ? .5 : 0)]; });
      paint(P(u, [[-5.2, .2], ...arch(5.5, 5.8, 14), [5.2, .2], [3.3, .2], ...arch(3.75, 3.9, 12).reverse(), [-3.3, .2]]), { wash: robe, ink: INK, sw });
      for (const s of [-1, 1]) paint(ellPts(s * 3.9 * u, -.9 * u, .8 * u, .8 * u, 12), { wash: '#E8B84A', ink: INK, sw: sw * .7 });
      if (lift > 0 && o.under) o.under(u, sw);
      push(); translate(0, -lift * 9 * u); rotate(-lift * .5);
      paint(P(u, [[-3.3, -6.6], [-1.6, -7.9], [1.6, -7.9], [3.3, -6.6], [3.5, -3.6], [2.4, -1.2], [1.2, -.5], [-1.2, -.5], [-2.4, -1.2], [-3.5, -3.6]]), { wash: o.white ? '#E9EDEA' : STEEL, ink: INK, sw });
      paint(P(u, [[-3.1, -6.4], [-1.6, -7.6], [-.5, -7.7], [-1.3, -4], [-1, -.8], [-2.3, -1.4], [-3.3, -3.6]]), { wash: '#FFFFFF', washOp: 70, ink: null });
      const blink = (T * .9 + 1.1) % 3.1 < .1 ? .15 : 1, k = o.wide ? 1.5 : 1, lx = (o.lookX || 0) * .35;
      for (const s of [-1, 1]) {
        paint(P(u, [[s * .6, -4.6], [s * 2.7, -5.5 * (o.wide ? 1.06 : 1)], [s * 2.7, -4.1], [s * .8, -3.9]]), { wash: '#07140F', ink: INK, sw: sw * .7 });
        paint(ellPts((s * 1.7 + lx) * u, -4.55 * u, .5 * k * u, .42 * k * blink * u, 12), { wash: eye, ink: null });
      }
      inkLine(P(u, [[0, -4.4], [-.25, -3.2], [.25, -3.2]]), sw * .7, INK, 'ink', 0);
      paint(P(u, [[-1.4, -2.5], [1.4, -2.5], [1.1, -1.5], [-1.1, -1.5]]), { wash: '#07140F', ink: INK, sw: sw * .6 });
      for (const a of [-.7, 0, .7]) inkLine(P(u, [[a, -2.5], [a, -1.5]]), sw * .6, STEEL, 'ink', 0);
      for (const [a, b] of [[-2.7, -6.2], [2.7, -6.2], [-2.8, -2.6], [2.8, -2.6]]) paint(ellPts(a * u, b * u, .2 * u, .2 * u, 8), { wash: '#6D7C78', ink: null });
      pop();
    };
    flame(x, y, u, { ...flameFeel('neutral', T), eyes: 'narrow', emote: null, aL: .2, aR: .2, ...o, back: join(back, o.back), draw: join(draw, o.draw), heat: { h: 1.25, aura: 1.5, sparks: 7, ...o.heat } });
  }
  const goatee = (u, sw) => { for (const s of [-1, 1]) inkLine(P(u, [[s * .15, -3.55], [s * .9, -3.45], [s * 1.25, -3.1]]), sw * 1.2, INK, 'ink', .4); paint(P(u, [[-.55, -2.35], [.55, -2.35], [.35, -1.75], [0, -1.55], [-.35, -1.75]]), { wash: INK, ink: null }); };
  // Tony: goatee and a glowing chest light
  function tony(x, y, u, o = {}) {
    const draw = (u, sw) => {
      goatee(u, sw);
      glow(0, -.75 * u, 2.6 * u, '#8FE9FF', .9);
      paint(ellPts(0, -.75 * u, .72 * u, .62 * u, 16), { wash: '#D9FBFF', ink: '#B23A3A', sw: sw * 1.3 });
    };
    flame(x, y, u, { ...flameFeel('happy', T, { eyes: 'normal' }), ...o, draw: join(draw, o.draw) });
  }
  function hammer(u, sw) { paint(rectPts(-.25 * u, -2.2 * u, .5 * u, 3.4 * u), { wash: '#8A5B3A', ink: INK, sw: sw * .7 }); paint(rectPts(-1.6 * u, -4 * u, 3.2 * u, 2 * u), { wash: '#A9B4BC', ink: INK, sw }); }
  function thor(x, y, u, o = {}) {
    const back = (u, sw) => paint(P(u, [[-3.6, -6], [-6.4 + wob(T, .8) * .5, .2], [6.4 + wob(T, .8, .2) * .5, .2], [3.6, -6]]), { wash: '#B93340', ink: INK, sw });
    const draw = (u, sw) => {
      paint(P(u, [[-4.3, -6.4], [-3.4, -8], [0, -8.7], [3.4, -8], [4.3, -6.4], [2, -6.9], [0, -6.4], [-2, -6.9]]), { wash: '#C3CDD3', ink: INK, sw: sw * .9 });
      for (const s of [-1, 1]) paint(P(u, [[s * 3.8, -6.8], [s * 6, -10.4], [s * 5.4, -7.6], [s * 4.6, -6.2]]), { wash: '#FFF5E2', ink: INK, sw: sw * .8 });
    };
    flame(x, y, u, { ...flameFeel('determined', T), ...o, back, draw: join(draw, o.draw), armR: o.noHammer ? null : hammer });
  }
  function shield(u, sw, r = 2.6) { [[1, '#C9414B'], [.76, '#F1EBDD'], [.54, '#C9414B'], [.36, '#33589E']].forEach(([k, c], i) => paint(ellPts(0, 0, r * k * u, r * k * u, 22), { wash: c, ink: i ? null : INK, sw: sw * .8 })); paint(starPts(0, 0, r * .32 * u, .42, 5), { wash: '#FFF5E2', ink: null }); }
  const steve = (x, y, u, o = {}) => flame(x, y, u, { ...flameFeel('determined', T), ...o, armL: (u, sw) => shield(u, sw) });
  function reed(x, y, u, o = {}) {
    const draw = (u, sw) => {
      paint(P(u, [[-4.2, -2.3], [0, -1.9], [4.2, -2.3], [3.7, -.9], [2.3, .1], [-2.3, .1], [-3.7, -.9]]), { wash: '#2F6FB0', ink: INK, sw: sw * .8 });
      paint(ellPts(0, -.95 * u, .72 * u, .72 * u, 14), { wash: '#F1EBDD', ink: INK, sw: sw * .6 });
      for (const s of [-1, 1]) paint(P(u, [[s * 4.3, -7], [s * 4.6, -4.8], [s * 3.5, -5.2], [s * 3.4, -6.8]]), { wash: '#DDE3E1', ink: null });   // grey temples
    };
    flame(x, y, u, { ...flameFeel('neutral', T), ...o, draw });
  }

  // ---------- sets ----------
  function space(t, cols = [NIGHT, '#1A2A55', '#123F3C'], dim = 0) {
    boilSeed('space'); const c = k => mixCol(cols[k], '#04060C', dim);
    paint(rectPts(-500, -500, W + 1000, H + 1000), { wash: c(0), ink: null });
    paint(ellPts(W * .2, H * .25, 620, 460, 26, 8, .4), { wash: c(1), washOp: 130, ink: null }); paint(ellPts(W * .85, H * .62, 560, 640, 26, 8), { wash: c(2), washOp: 130, ink: null });
    if (dim < .95) for (let i = 0; i < 46; i++) { const r = (3 + 6 * hash(i + 200)) * (.7 + .3 * Math.sin(t * (2 + 2 * hash(i)) + i)) * (1 - dim); paint(starPts(hash(i) * (W + 200) - 100, hash(i + 100) * (H + 100) - 50, r, .35, 4), { wash: '#EAF7D8', ink: null }); }
  }
  const ground = (y, col = '#1D4B43', edge = '#3C8A6A') => { boilSeed('ground'); paint([[-300, y + 14], [W * .3, y - 4], [W * .7, y + 4], [W + 300, y + 12], [W + 300, H + 300], [-300, H + 300]], { wash: col, ink: INK, sw: 2 }); inkLine([[-200, y + 34], [W / 2, y + 22], [W + 200, y + 32]], 1.4, edge, 'dry', .4); };

  // a little Earth with a worried face
  function earth(x, y, r, o = {}) {
    boilSeed('earth' + (o.id || 0)); const d = o.dim || 0, c = k => mixCol(k, '#0A0E18', d);
    if (d < .5) glow(x, y, r * 1.8, '#6EC6FF', .45);
    paint(ellPts(x, y, r, r, 34, r * .01), { wash: c('#3E8FD0'), ink: INK, sw: 1.8 });
    const s = o.flip ? -1 : 1;
    for (const [a, b, p, q, w] of [[-.42, -.5, .34, .2, .3], [.45, -.28, .3, .24, -.4], [-.5, .5, .24, .26, .3], [.35, .58, .36, .18, .1]]) paint(ellPts(x + s * a * r, y + b * r, p * r, q * r, 14, r * .03, w), { wash: c('#66B568'), ink: null });
    paint(ellPts(x, y, r, r, 34, r * .01), { ink: INK, sw: 1.8 });
    if (o.face) { push(); translate(x, y + r * .72); scale(.9); const u = r * .15; eyes(u, { eyes: o.face, lookX: o.lookX || 0, seed: o.id || 0 }, clamp(u / 15, .8, 2), [-1, 1]); mouth(u, o.mouth || 'wobble', clamp(u / 15, .8, 2)); pop(); }
  }
  // Battleworld: a planet stitched together from pieces of dead ones. k 0..1: the pieces fly in and lock together.
  const PATCH = ['#3E8FD0', '#66B568', '#D98B4A', '#8A63B0', '#D7C36A', '#4FA79C', '#B9505A', '#7F96A6', '#5B78C2', '#9BB85A'];
  function battleworld(x, y, r, k = 1, rot = 0) {
    boilSeed('bw'); if (k > .05) glow(x, y, r * 1.9, GREEN.aura, .7 * k);
    let n = 0; const piece = (a0, a1, r0, r1) => {
      const i = n++, q = easeOut(seg(k, hash(i) * .45, hash(i) * .45 + .55)), am = (a0 + a1) / 2 + rot, far = (1 - q) * (900 + 700 * hash(i + 5)), sp = (1 - q) * (4 * hash(i + 3) - 2);
      if (q <= 0) return; const pts = [], N = 6;
      for (let j = 0; j <= N; j++) pts.push([lerp(a0, a1, j / N), r1]); for (let j = N; j >= 0; j--) if (r0 > 0 || j === N) pts.push([lerp(a0, a1, j / N), r0]);
      const cx = Math.cos(am) * (r0 + r1) / 2 * r, cy = Math.sin(am) * (r0 + r1) / 2 * r, c = Math.cos(sp), s = Math.sin(sp);
      paint(pts.map(([a, rr]) => { const px = Math.cos(a + rot) * rr * r - cx, py = Math.sin(a + rot) * rr * r - cy; return [x + cx + px * c - py * s + Math.cos(am + .6) * far, y + cy + px * s + py * c + Math.sin(am + .6) * far]; }), { wash: PATCH[i % PATCH.length], ink: INK, sw: 1.7 });
    };
    const an = i => i * TAU / 8 + (hash(i % 8 + 70) - .5) * .45, rad = i => .34 + .3 * hash(i % 8 + 40);
    // rim: little towers and peaks of the swallowed worlds; then the core, then uneven outer plates
    if (k >= 1) for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + rot + .1, h = r * (.07 + .11 * hash(i + 11)), w = .05 + .03 * hash(i + 2), pt = (q, m) => [x + Math.cos(q) * m, y + Math.sin(q) * m]; paint(i % 3 ? [pt(a - w, r * .97), pt(a - w * .8, r + h), pt(a + w * .8, r + h), pt(a + w, r * .97)] : [pt(a - w * 1.6, r * .97), pt(a, r + h * 1.2), pt(a + w * 1.6, r * .97)], { wash: PATCH[(i * 3) % PATCH.length], ink: INK, sw: 1.1 }); }
    for (let i = 0; i < 3; i++) piece(i * TAU / 3 + .3, (i + 1) * TAU / 3 + .3, 0, .62);
    for (let i = 0; i < 8; i++) piece(an(i), an(i + 1), rad(i), 1);
    if (k >= 1) { const cr = []; for (let i = 0; i <= 14; i++) { const a = -.5 + i / 14 * 2.6; cr.push([x + Math.cos(a) * r, y + Math.sin(a) * r]); } for (let i = 14; i >= 0; i--) { const a = -.5 + i / 14 * 2.6; cr.push([x - r * .22 + Math.cos(a) * r * .86, y - r * .2 + Math.sin(a) * r * .86]); } paint(cr, { wash: '#06122A', washOp: 95, ink: null }); }
  }
  function throne(x, y, u) {
    boilSeed('throne'); const M = '#E4DED0', D = '#B8B2A6';
    paint(P(u, [[-8, 0], [-7, -19], [-4.5, -17], [-3, -23], [0, -19.5], [3, -23], [4.5, -17], [7, -19], [8, 0]]).map(([a, b]) => [x + a, y + b]), { wash: D, ink: INK, sw: 2.4 });
    paint(P(u, [[-5.6, 0], [-5.2, -14.5], [0, -17.5], [5.2, -14.5], [5.6, 0]]).map(([a, b]) => [x + a, y + b]), { wash: '#2C6B4C', ink: INK, sw: 1.8 });
    for (const s of [-1, 1]) { paint(rectPts(x + (s * 8 - 1.5) * u, y - 6 * u, 3 * u, 6.4 * u, 2), { wash: M, ink: INK, sw: 2 }); paint(ellPts(x + s * 8 * u, y - 6.4 * u, 2 * u, 1.2 * u, 16), { wash: '#E8B84A', ink: INK, sw: 1.6 }); }
    for (let i = 0; i < 3; i++) paint(rectPts(x - (11 + i * 3) * u, y + i * 1.5 * u, (22 + i * 6) * u, 1.6 * u, 2), { wash: i % 2 ? D : M, ink: INK, sw: 1.8 });
  }
  // escape ship, nose to the right. o.face draws the passenger in the window.
  function ship(x, y, s, rot = 0, o = {}) {
    push(); translate(x, y); rotate(rot); boilSeed('ship');
    if (o.fire !== 0) for (const [w, L, c] of [[1.5, 6, GREEN.edge], [1, 4.4, GREEN.mid], [.55, 3, GREEN.core]]) paint(ribbon([[-2.2 * s, 0], [(-2.2 - L * .5) * s, jit(.3 * s)], [(-2.2 - L) * s, jit(.7 * s)]], w * 1.5 * s, .1 * s), { wash: c, ink: null });
    for (const k of [-1, 1]) paint(P(s, [[-2.2, k * .9], [-3.4, k * 2.3], [-.4, k * 1.3]]), { wash: '#B23A3A', ink: INK, sw: 1.8 });
    paint(P(s, [[-2.5, -1], [-1, -1.6], [1.4, -1.5], [3, -.7], [3.6, 0], [3, .7], [1.4, 1.5], [-1, 1.6], [-2.5, 1]]), { wash: '#D9DEDD', ink: INK, sw: 2.2 });
    paint(P(s, [[-2.5, -1], [-1.6, -1.35], [-1.6, 1.35], [-2.5, 1]]), { wash: '#E8B84A', ink: INK, sw: 1.4 });
    paint(ellPts(.9 * s, -.1 * s, 1.15 * s, 1.05 * s, 20), { wash: '#12324A', ink: INK, sw: 1.8 });
    if (o.face) { push(); translate(.9 * s, .1 * s); rotate(-rot); flame(0, .72 * s, .135 * s, { ...flameFeel('scared', T, { emote: null }), mouth: 'wail', aL: 1.2 + .2 * wob(T, 4), aR: 1.2 - .2 * wob(T, 4), noAura: true, noShadow: true, noLegs: true, heat: { h: .75, w: .9, flick: 2, sparks: 0 }, boilKey: 'pilot' }); pop(); }
    paint(P(s, [[.2, -.75], [.7, -.95], [.35, -.2]]), { wash: '#FFFFFF', washOp: 150, ink: null });
    pop();
  }
  const puff = (x, y, r, a, id = 0) => { if (a <= 0 || r < 2) return; boilSeed('puff' + id); const b = []; for (let i = 0; i < 20; i++) { const q = i / 20 * TAU, m = 1 + .18 * Math.abs(Math.sin(q * 2.5)); b.push([x + Math.cos(q) * r * m, y + Math.sin(q) * r * .85 * m]); } paint(b, { wash: '#B9C9BE', washOp: 235 * clamp(a), ink: a > .5 ? INK : null, sw: 1.2 }); };
  function burst(x, y, k, R = 420) { if (k <= 0 || k >= 1) return; glow(x, y, R * 1.6, GREEN.aura, 1 - k); for (let i = 0; i < 14; i++) { const a = i / 14 * TAU + .2, r1 = R * easeOut(k) * (.8 + .4 * hash(i)), r0 = r1 * .55; paint(ribbon([[x + Math.cos(a) * r1, y + Math.sin(a) * r1], [x + Math.cos(a) * r0, y + Math.sin(a) * r0]], R * .09 * (1 - k), 2), { wash: i % 2 ? GREEN.core : GREEN.mid, ink: null }); } }

  // ---------- fire wipe: a wall of green fire rises over the frame (p 0..5), cut under it, then it burns off the top ----------
  function fireWipe(p) {
    if (p <= 0 || p >= 1) return;
    [[GREEN.edge, 0], [GREEN.mid, 170], [GREEN.core, 380]].forEach(([c, off], j) => {
      const edge = [], up = p < .5, k = up ? easeOut(p * 2) : easeIn((p - .5) * 2) * .6 + (p - .5) * .8, base = up ? lerp(H + 300, -900, k) : lerp(H + 900, -500, k);
      for (let i = 0; i <= 14; i++) edge.push([-80 + i / 14 * (W + 160), base + (up ? off : -off) + (i % 2 ? -1 : 1) * (110 + 90 * hash(i + j * 9)) + jit(16)]);
      boilSeed('wipe' + j); paint(up ? [...edge, [W + 200, H + 1400], [-200, H + 1400]] : [...edge, [W + 200, -1400], [-200, -1400]], { wash: c, ink: j ? null : INK, sw: 2 });
    });
  }
  // wrap a shot so it opens and closes on the wipe; pass 0 to skip an end
  const WD = .2, wiped = (fn, a = 1, b = 1) => (t, lt, dur) => { fn(t, lt, dur); if (a && lt < WD) fireWipe(.5 + lt / WD / 2); if (b && lt > dur - WD) fireWipe((lt - dur + WD) / WD / 2); };

  // ---------- captions: two or three words at a time, the spoken one lit ----------
  // words: [[text, start, end], ...]. A word ending in "|" closes its group.
  function captions(t, words) {
    const G = []; let g = [];
    for (const w of words) { g.push([w[0].replace('|', ''), w[1], w[2]]); if (g.length === 3 || /[|.!?,]$/.test(w[0])) { G.push(g); g = []; } } if (g.length) G.push(g);
    let i = G.findIndex((g, j) => t >= g[0][1] - .03 && t < (j + 1 < G.length ? Math.min(G[j + 1][0][1] - .03, g[g.length - 1][2] + .6) : g[g.length - 1][2] + .8)); if (i < 0) return;
    const c = letG.drawingContext; let size = 104; const txt = G[i].map(w => w[0].toUpperCase()), wid = s => { c.font = `${s}px "Permanent Marker"`; return txt.map(x => c.measureText(x).width); };
    let ws = wid(size), gap = () => size * .3, tot = () => ws.reduce((a, b) => a + b, 0) + gap() * (ws.length - 1); if (tot() > W - 130) { size *= (W - 130) / tot(); ws = wid(size); }
    let x = W / 2 - tot() / 2; const pop = .82 + clamp((t - G[i][0][1] + .03) * 7) * .5;
    G[i].forEach((w, j) => { const on = t >= w[1] - .02 && (j + 1 === G[i].length || t < G[i][j + 1][1] - .02); letter(txt[j], x + ws[j] / 2, 1490 + (on ? -6 : 0), size, on ? '#8CFF7A' : '#FFF9EA', { screen: true, ink: false, stroke: '#07140F', strokeW: .3, pop, rot: -.015 }); x += ws[j] + gap(); });
  }
  return { P, INK, goatee, doom, tony, thor, steve, reed, hammer, shield, space, ground, earth, battleworld, throne, ship, puff, burst, fireWipe, wiped, captions };
})();
