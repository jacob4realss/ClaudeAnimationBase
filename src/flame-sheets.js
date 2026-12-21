// flame-sheets.js: everything the green flame can do, as labelled reference loops (not part of a video).
//   studio.html?loop=flame_emotions1 | flame_emotions2 | flame_moves | flame_powers | flame_hats | flame_looks
(() => {
  const NIGHT = '#12262A', PANEL = '#1A3436';
  const label = (s, x, y, size = 24, col = '#D9F7C8') => letter(s, x, y, size, col, { ink: false });
  // cells: [name, (x, y, u, t) => draw]. y is the ground in that cell.
  function grid(cells, cols, rows, u, t) {
    paint(rectPts(-60, -60, W + 120, H + 120), { wash: NIGHT, ink: null });
    const cw = W / cols, ch = H / rows;
    const at = i => [cw * (i % cols), ch * Math.floor(i / cols)];
    cells.forEach((c, i) => { const [x, y] = at(i); boilSeed('p' + i); paint(rrPts(x + 7, y + 7, cw - 14, ch - 14, 18), { wash: PANEL, ink: null }); });
    cells.forEach(([name, f], i) => { const [x, y] = at(i); boilSeed('c' + i); f(x + cw / 2, y + ch - 58, u, t); label(name, x + cw / 2, y + ch - 27); });
  }
  const loop = (name, len, f) => { LOOPS[name] = f; LOOPS[name].len = len; };
  const E = Object.keys(EMO), emo = (n, i) => [n, (x, y, u, t) => flame(x, y, u, flameFeel(n, t, { seed: i + .5 }))];

  loop('flame_emotions1', 4, t => grid(E.slice(0, 18).map(emo), 6, 3, 14, t));
  const views = [['front', 'front'], ['3/4 view', 'q'], ['side view', 'side'], ['3/4 back', 'qback'], ['back', 'back']]
    .map(([n, v]) => [n, (x, y, u, t) => flame(x, y, u, flameFeel('neutral', t, { view: v }))]);
  loop('flame_emotions2', 4, t => grid([...E.slice(18).map(emo), ...views], 6, 3, 14, t));

  // ---------- moves ----------
  // each move is phased so its clearest pose lands at t = 1, the time the stills are taken
  const mv = (n, lab, over, ph = .25) => [lab || n, (x, y, u, t) => flame(x, y, u, flameMove(n, t + ph, over))];
  const base = { eyes: 'happy', mouth: 'smile' };
  const moves = [mv('idle', 'idle', { eyes: 'normal' }), mv('bounce'), mv('hop'), mv('roof', 'arms up'), mv('sway'), mv('spin', 'spin', { mouth: 'open' }, .68), mv('wave'),
    mv('walk', 'walk', { view: 'side', eyes: 'normal' }, .12), mv('run', 'run', { view: 'side', eyes: 'determined', mouth: 'open', lean: -3 }, .1), mv('stomp', 'stomp', { eyes: 'angry', mouth: 'teeth' }), mv('shimmy'),
    ['jump', (x, y, u, t) => { const k = t % 2; flame(x, y, u, { ...base, mouth: 'open', aL: 1, aR: 1, ...jump(k, .6, 1.3, 4) }); }],
    ['surprise take', (x, y, u, t) => { const k = t % 2; flame(x, y, u, { ...flameActs(k, [[0, 'neutral'], [.85, 'surprised']]) }); }],
    ['turn around', (x, y, u, t) => flame(x, y, u, { ...base, ...spinView(Math.floor((t % 2) * 4) / 8 + .125) })],
    ['dash', (x, y, u, t0) => { const t = t0 + 1.4, s = Math.sin(t * Math.PI); flame(x + 4 * u * -Math.cos(t * Math.PI), y, u * .9, { eyes: 'determined', mouth: 'grin', view: 'side', flip: s < 0, smear: Math.abs(s), smearDir: Math.sign(s) || 1 }); }],
    ['talk', (x, y, u, t) => flame(x, y, u, { ...flameMove('idle', t), eyes: 'normal', mouth: ['open', 'smile', 'O', 'flat', 'laugh', 'o'][Math.floor(t * 8) % 6], aR: .7 + .4 * Math.sin(t * TAU), aL: .1 })],
    ['squash + stretch', (x, y, u, t) => flame(x, y, u, { ...base, sq: .38 * Math.cos((t - 1) * TAU / 2 * 2) })],
    ['float', (x, y, u, t) => flame(x, y, u, { eyes: 'closed', mouth: 'smile', noLegs: true, dy: -2.4 - .8 * Math.sin(t * Math.PI), aL: -.2, aR: -.2, rot: .05 * Math.sin(t * Math.PI) })]];
  loop('flame_moves', 4, t => grid(moves, 6, 3, 14, t));

  // ---------- powers: 2 s each, phased so the key pose of every one lands at t = 1 ----------
  const ball = (x, y, r) => { glow(x, y, r * 3.5, GREEN.aura, .9); paint(ellPts(x, y, r, r, 16, r * .1), { wash: GREEN.mid, ink: GREEN.line, sw: .8 }); paint(ellPts(x, y, r * .5, r * .5, 12), { wash: GREEN.core, ink: null }); };
  const puff = (x, y, r, a) => paint(ellPts(x, y, r, r * .85, 18, r * .06), { wash: GREEN.smoke, washOp: 200 * clamp(a), ink: null });
  const tongue = (x0, y0, x1, y1, w0, w1, col) => paint(ribbon([[x0, y0], [lerp(x0, x1, .5), lerp(y0, y1, .5) + jit(w1 * .15)], [x1, y1]], w0, w1), { wash: col, ink: null });
  // a jet of fire: narrow at the mouth, licking out into five tips
  const jet = (x, y, L, w, col, ph) => {
    const pts = [[x, y - .25 * w * .4]]; for (let i = 1; i < 6; i++) pts.push([x + L * .62 * i / 5, y - w * (.15 + .85 * i / 5) - Math.sin(T * TAU * 3 - i * 1.4 + ph) * w * .12]);
    for (let i = 0; i <= 4; i++) { const v = -1 + i / 2, r = 1 - .28 * Math.abs(v) + .07 * Math.sin(T * TAU * 4 + i * 2 + ph); pts.push([x + L * r, y + v * w * .8]); if (i < 4) pts.push([x + L * .7, y + (v + .25) * w * .8]); }
    for (let i = 5; i > 0; i--) pts.push([x + L * .62 * i / 5, y + w * (.15 + .85 * i / 5) + Math.sin(T * TAU * 3 - i * 1.4 + ph + 1) * w * .12]);
    pts.push([x, y + .1 * w]); paint(pts, { wash: col, ink: ph ? null : GREEN.line, sw: .8 });
  };
  const P = {
    ignite: [.7, (x, y, u, k) => {
      const g = backOut(seg(k, .3, 1)); if (k < .45) paint(starPts(x, y - 2 * u, 2.5 * u * (1 - seg(k, .3, .45))), { wash: GREEN.core, ink: null });
      if (g > .02) flame(x, y, u, { eyes: 'shine', mouth: 'open', aL: 1, aR: 1, sx: g, sy: g, heat: { aura: 1.5 * g, h: 1.2 } });
      for (let i = 0; i < 9; i++) { const a = -i / 8 * Math.PI, d = (4 + 7 * easeOut(seg(k, .3, 1))) * u, r = 1 - seg(k, .7, 1.2); if (k > .3 && r > 0) tongue(x + Math.cos(a) * d, y - 5 * u + Math.sin(a) * d, x + Math.cos(a) * (d + 2 * u), y - 5 * u + Math.sin(a) * (d + 2 * u), .5 * u, .1 * u, GREEN.ember); } }],
    'snuffed out': [1.05, (x, y, u, k) => {
      const f = ease(seg(k, .3, 1)) * .55; flame(x, y, u, { eyes: 'x', mouth: 'wobble', aL: -.8, aR: -.8, sx: 1 - f, sy: 1 - f, heat: { h: lerp(1, .2, f * 1.8), aura: 1 - f * 1.6, sparks: 0, hot: -f * 1.5 } });
      if (k > .5) for (let i = 0; i < 5; i++) { const q = clamp((k - .5) * 1.3 - i * .12); if (q > 0) puff(x + Math.sin(i * 1.9 + k * 2) * 1.4 * u, y - (7 + i * 1.9 * q + q * 2) * u, (1.3 + i * .4) * u * q, 1.1 - i * .17); } }],
    'power up': [1.2, (x, y, u, k) => {
      const p = ease(seg(k, .2, .9)); for (let i = 0; i < 12; i++) { const q = frac(k * 2 + hash(i)), sx = (hash(i + 5) - .5) * 20 * u; tongue(x + sx, y - q * 9 * u, x + sx, y - (q * 9 + 3.5) * u, .45 * u * p, .05 * u, i % 2 ? GREEN.ember : GREEN.edge); }
      paint(ellPts(x, y + .2 * u, (6 + 4 * p) * u, 1.2 * u, 24), { wash: GREEN.aura, washOp: 90 * p, ink: null });
      flame(x + Math.sin(k * 90) * .15 * u * p, y, u, { eyes: 'angry', mouth: 'maw', aL: -.5, aR: -.5, heat: { h: 1 + .55 * p, w: 1 + .12 * p, flick: 1 + p, aura: 1 + p, sparks: 9, hot: p } }); }],
    fireball: [1.15, (x, y, u, k) => {
      const w = ease(seg(k, .2, .6)), th = easeOut(seg(k, .7, .85)), fx = x - 7 * u, q = seg(k, .78, 1.6);
      flame(fx, y, u, { view: 'q', eyes: 'determined', mouth: 'open', rot: lerp(-.16 * w, .14, th), aL: .1, aR: lerp(1.5 * w, .15, th), lean: -2 * th });
      if (q <= 0) ball(fx + 5.5 * u, y - (7 + w * 2) * u, 1.6 * u * w); else if (q < 1) { const bx = fx + lerp(6, 24, q) * u; tongue(bx, y - 5 * u, bx - 6 * u, y - 5 * u, 3 * u, .2 * u, GREEN.edge); ball(bx, y - 5 * u, 1.9 * u); } }],
    'fire breath': [1.1, (x, y, u, k) => {
      const p = easeOut(seg(k, .55, .85)) * (1 - seg(k, 1.6, 1.8)), inh = ease(seg(k, .1, .5)) * (1 - seg(k, .5, .6)), fx = x - 8 * u, mx = fx + 3 * u, my = y - 3.4 * u;
      flame(fx, y, u, { view: 'q', eyes: 'squeeze', mouth: 'O', rot: -.12 * inh + .08 * p, sq: -.12 * inh, heat: { w: 1 + .15 * inh } });
      if (p > .03) { glow(mx + 8 * u * p, my, 9 * u * p, GREEN.aura, .8); const L = 15.5 * u * p; [[1, 1, GREEN.edge], [.82, .66, GREEN.mid], [.6, .34, GREEN.core]].forEach(([l, wd, c], i) => jet(mx, my, L * l, 3.6 * u * p * wd, c, i)); } }],
    comet: [1, (x, y, u, k) => {
      const q = k / 2, cx = x + lerp(-9, 9, q) * u, cy = y - (2 + 26 * q * (1 - q)) * u + 1.5 * u, a = Math.atan2(-(26 * (1 - 2 * q)), 18);
      const B = d => [cx - Math.cos(a) * d * u, cy - 3.2 * u - Math.sin(a) * d * u + d * d * .03 * u + Math.sin(k * TAU * 2 - d * .6) * d * .05 * u];
      [[7, 13, GREEN.edge], [5, 10.5, GREEN.mid], [2.6, 8, GREEN.core]].forEach(([w, L, c]) => paint(ribbon([B(0), B(L * .35), B(L * .7), B(L)], w * u, .1 * u), { wash: c, ink: null }));
      flame(cx, cy, u * .75, { view: 'q', eyes: 'happy', mouth: 'laugh', noLegs: true, noShadow: true, rot: a * .35, aL: 1, aR: .4, lean: -4 }); }],
    teleport: [.84, (x, y, u, k) => {
      const out = ease(seg(k, .4, 1)), inn = backOut(seg(k, .8, 1.3)), a = x - 7 * u, b = x + 7 * u;
      if (out < .97) flame(a, y, u, { eyes: 'closed', mouth: 'smile', sx: 1 - out, sy: 1 - out, heat: { aura: 1 - out, sparks: 0 } });
      for (let i = 0; i < 26; i++) { const q = seg(k, .4 + hash(i) * .25, 1 + hash(i) * .25); if (q <= 0 || q >= 1) continue; const p = arcPt([a + (hash(i + 3) - .5) * 8 * u, y - hash(i + 7) * 11 * u], [b + (hash(i + 5) - .5) * 7 * u, y - hash(i + 2) * 11 * u], (2 + 3 * hash(i)) * u, q); paint(ellPts(...p, .42 * u, .42 * u, 8), { wash: i % 2 ? GREEN.ember : GREEN.aura, ink: null }); }
      if (inn > .02) flame(b, y, u, { eyes: 'wide', mouth: 'grin', sx: inn, sy: inn, heat: { aura: inn }, aL: .9, aR: .9 }); }],
    tornado: [1, (x, y, u, k) => {
      glow(x, y - 7 * u, 13 * u, GREEN.aura, .7);
      const cx = h => x + Math.sin(k * TAU + h * 4) * 1.3 * u * (1 - h * .4), hw = h => (1 + 6.4 * Math.pow(h, 1.3)) * u, hy = h => y - h * 16 * u, F = [];
      for (let i = 0; i <= 12; i++) F.push([cx(i / 12) + hw(i / 12), hy(i / 12)]); for (let i = 12; i >= 0; i--) F.push([cx(i / 12) - hw(i / 12), hy(i / 12)]);
      paint(F, { wash: GREEN.mid, ink: GREEN.line, sw: 1 });
      paint(ellPts(cx(1), hy(1), hw(1), 1.5 * u, 26), { wash: GREEN.edge, ink: GREEN.line, sw: .9 }); paint(ellPts(cx(1), hy(1) + .2 * u, hw(1) * .6, .8 * u, 22), { wash: '#0F4A30', ink: null });
      // bands of wind wrap the front of the funnel and climb it
      for (let i = 0; i < 6; i++) { const h = frac(i / 6 + k / 2) * .86 + .04, L = []; for (let j = 0; j <= 8; j++) { const v = -1 + j / 4; L.push([cx(h) + v * hw(h) * .97, hy(h) + (1 - v * v) * 1.1 * u - v * .5 * u]); } const C = through(L, 3), wd = (.25 + .5 * h) * u; paint(C.map(([a, b]) => [a, b - wd * .5]).concat(C.reverse().map(([a, b]) => [a, b + wd * .5])), { wash: i % 2 ? GREEN.core : GREEN.edge, ink: null }); }
      push(); translate(cx(.65), y - 4.6 * u); scale(.95); eyes(u, { eyes: 'swirl' }, 1.2, [-1, 1]); mouth(u, 'open', 1); pop();
      embers(x, y, u, 9, 9); }],
    split: [1.1, (x, y, u, k) => {
      const s = backOut(seg(k, .4, .95)); [-1, 1].forEach((d, i) => flame(x + d * 8.5 * u * s, y, u * lerp(.95, .62, clamp(s)), { eyes: i ? 'happy' : 'wink', mouth: i ? 'laugh' : 'tongue', seed: i, aL: .8, aR: .3, dy: -1.5 * Math.sin(clamp(s) * Math.PI) }));
      flame(x, y, u * .8, { eyes: 'shine', mouth: 'grin', aL: .8, aR: .8, dy: -2 * Math.sin(clamp(s) * Math.PI) }); }],
    melt: [1.1, (x, y, u, k) => { const m = ease(seg(k, .2, .9)) * (1 - backOut(seg(k, 1.5, 1.9))); flame(x, y, u, { eyes: 'sleepy', mouth: 'wobble', sq: .62 * m, aL: -.6, aR: -.6, heat: { h: 1 - .6 * m, w: 1 + .3 * m, aura: 1 - .3 * m, flick: .5 } }); }],
    'heart shape': [1.1, (x, y, u, k) => { const m = backOut(seg(k, .3, .8)) * (1 - ease(seg(k, 1.6, 1.9))); flame(x, y - 1 * u * m, u, { eyes: 'happy', mouth: 'cat', blush: .5, heart: m, emote: m > .5 ? 'hearts' : null, emoteAge: k, heat: { aura: 1.5 } }); }],
    fireworks: [1.15, (x, y, u, k) => {
      flame(x, y, u * .7, { eyes: 'spark', mouth: 'open', aL: 1.2, aR: 1.2, heat: { h: 1.2 } });
      [[-9, -13, .55], [9, -14, .7], [0, -16.5, .85]].forEach(([bx, by, t0], j) => { const q = seg(k, t0, t0 + .75), cx = x + bx * u, cy = y + by * u; if (q <= 0 || q >= 1) return; glow(cx, cy, 6 * u, GREEN.aura, 1 - q); for (let i = 0; i < 10; i++) { const a = i / 10 * TAU + j, r0 = 4 * u * easeOut(q) * .55, r1 = 4 * u * easeOut(q); tongue(cx + Math.cos(a) * r1, cy + Math.sin(a) * r1, cx + Math.cos(a) * r0, cy + Math.sin(a) * r0, .75 * u * (1 - q), .1 * u, i % 2 ? GREEN.core : GREEN.mid); } }); }],
  };
  loop('flame_powers', 2, t => grid(Object.entries(P).map(([n, [peak, f]]) => [n, (x, y, u) => f(x, y, u, frac((t - 1 + peak) / 2) * 2)]), 4, 3, 13.5, t));

  // ---------- costumes ----------
  const hats = ['party', 'hard', 'crown', 'halo', 'wizard', 'top', 'fedora', 'band', 'beanie', 'bow', 'flower', 'headphones', 'cat', 'masq', 'bowtie'];
  loop('flame_hats', 4, t => grid(hats.map((h, i) => [({ hard: 'hard hat', top: 'top hat', band: 'headband', cat: 'cat ears', masq: 'mask', bowtie: 'bow tie' })[h] || h, (x, y, u) => flame(x, y, u, { ...flameFeel(i % 2 ? 'happy' : 'neutral', t, { seed: i }), hat: h })]), 5, 3, 14, t));

  // ---------- looks: the same flame in eight art styles ----------
  const LK = [['storybook', '#1A3436'], ['neon', '#070B14'], ['watercolour', '#EEF2DF'], ['sticker', '#7CC4B4'], ['sketch', '#F3EBDC'], ['spirit', '#0D1A22'], ['pixel', '#1B1F3B'], ['chalk', '#2B3A36']];
  loop('flame_looks', 4, t => {
    paint(rectPts(-60, -60, W + 120, H + 120), { wash: '#12262A', ink: null });
    LK.forEach(([n, bg], i) => { const x = 480 * (i % 4), y = 540 * Math.floor(i / 4); paint([[x + 8, y + 8], [x + 472, y + 8], [x + 472, y + 532], [x + 8, y + 532]], { wash: bg, ink: null }); });
    LK.forEach(([n, bg], i) => { const x = 480 * (i % 4) + 240, y = 540 * Math.floor(i / 4), light = [2, 3, 4].includes(i);
      flame(x, y + 435, 23, { ...flameFeel('happy', t + i * .13, { seed: i, eyes: 'normal' }), look: n }); label(n, x, y + 498, 32, light ? '#20493A' : '#D9F7C8'); });
  });
})();
