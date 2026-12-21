// flame.js: a little green flame with a green aura. It takes the same options as clawd() (see clawd.js), so feel(),
// emotions(), move(), jump(), take() and stroll() all drive it. `u` is the body unit: the flame is about 9u wide and 13u
// tall. (x, y) is the ground point between its feet.
//
//   flame(x, y, u, flameFeel('happy', t))                       one emotion, alive
//   flame(x, y, u, flameActs(t, [[0, 'sleepy'], [1, 'idea']]))  acted emotion changes
//   flame(x, y, u, flameMove('hop', t))                         a dance; the flame's tips drag behind the motion
//
// Extra options, on top of clawd()'s: heat { h, w, flick, aura, sparks } (see HEAT), lean (tips drag, in u),
//   heart 0..1 (morph into a heart), look (see FLAME_LOOKS), fade 0..1 (1 = burnt out: no body).

const GREEN = { edge: '#1FA558', mid: '#55D56A', core: '#C4F58A', line: '#0B3327', aura: '#2BFF7A', ember: '#A8FF8C', smoke: '#8FA79B' };

// How the fire itself feels each emotion. h: height of the tongues, w: body width, flick: how wild, aura: how bright,
// sparks: rising embers. Everything stays green; mood shifts it between dim teal and hot lime.
const HEAT = {
  neutral: {}, happy: { h: 1.1, aura: 1.1 }, excited: { h: 1.3, flick: 1.4, aura: 1.4, sparks: 7 }, laugh: { h: 1.1, flick: 1.5 },
  love: { h: 1.1, aura: 1.3, w: 1.03 }, shy: { h: .75, aura: .8, w: .94 }, proud: { h: 1.25, aura: 1.4, flick: .6 }, smug: { h: 1.05, flick: .7 },
  relieved: { h: .85, flick: .6 }, sad: { h: .45, aura: .45, flick: .5, sparks: 0, hot: -.6 }, cry: { h: .55, aura: .6, sparks: 0, hot: -.4 },
  angry: { h: 1.35, flick: 1.6, aura: 1.4, sparks: 7, hot: .5 }, furious: { h: 1.75, w: 1.1, flick: 2.3, aura: 1.9, sparks: 11, hot: 1 },
  scared: { h: .8, w: .86, flick: 2, aura: .7, hot: -.35 }, surprised: { h: 1.2, w: .92, aura: 1.3 }, confused: { flick: 1.3 },
  thinking: { h: .95, flick: .7 }, idea: { h: 1.4, aura: 1.6, sparks: 7 }, determined: { h: 1.3, aura: 1.4, hot: .3 },
  sleepy: { h: .55, aura: .55, flick: .4, sparks: 1, hot: -.2 }, bored: { h: .6, aura: .7, flick: .4, sparks: 1 }, nervous: { h: .85, flick: 1.7, hot: -.2 },
  suspicious: { h: .85, flick: .6 }, disgusted: { h: .8, flick: 1.3, hot: -.3 }, dizzy: { flick: 1.8 }, cool: { h: 1.15, aura: 1.2 },
  starstruck: { h: 1.4, aura: 1.7, sparks: 9 }, ko: { h: .25, aura: .3, flick: .3, sparks: 0, hot: -.7 }, playful: { h: 1.15, flick: 1.3 },
  mischief: { h: 1.2, flick: 1.3, aura: 1.2 }, hopeful: { h: 1.05, aura: 1.3 },
};
const heatOf = h => ({ h: 1, w: 1, flick: 1, aura: 1, sparks: 4, hot: 0, ...h });

function flameFeel(name, t, over = {}) {
  const f = feel(name, t), fix = name === 'furious' ? { eyes: 'angry', mouth: 'maw', lid: 0 } : {};
  return { ...f, ...fix, heat: heatOf(HEAT[name]), ...over };
}
function flameActs(t, keys, o = {}) {
  const f = emotions(t, keys, o); let i = 0; while (i + 1 < keys.length && t >= keys[i + 1][0]) i++;
  const b = heatOf(HEAT[keys[i][1]]), a = i ? heatOf(HEAT[keys[i - 1][1]]) : b, k = backOut(seg(t - keys[i][0], 0, .5)), heat = {};
  for (const n in b) heat[n] = lerp(a[n], b[n], k);
  return { ...f, ...(keys[i][1] === 'furious' ? { eyes: 'angry', mouth: 'maw' } : {}), lid: 0, heat };
}
function flameMove(style, t, over = {}) {
  const a = move(style, t), b = move(style, t - .07);
  return { eyes: 'happy', mouth: 'smile', ...a, lean: clamp((b.dx - a.dx) * 2.2, -4, 4), ...over };
}

// The five drawn views. cx, fw: where the face sits and how narrow it gets; sides: which eyes show.
const FLAME_VIEWS = {
  front: { w: 1, cx: 0, fw: 1, sides: [-1, 1], arms: [[-1, 'L', 0], [1, 'R', 0]] },
  q: { w: .97, cx: 1.1, fw: .8, sides: [-1, 1], arms: [[1, 'R', 0], [-1, 'L', 1]] },
  side: { w: .84, cx: 1, fw: .6, sides: [1], arms: [[-.28, 'L', 1, 1]] },
  qback: { w: .97, back: true, arms: [[-1, 'R', 0], [1, 'L', 1]] },
  back: { w: 1, back: true, arms: [[-1, 'R', 0], [1, 'L', 0]] },
};

// Ways to paint it. ink: outline colour (null = none), face: colour of the features, body: draw the solid layers.
const FLAME_LOOKS = {
  storybook: {}, neon: { cols: ['#062A1C', '#0A4029', null], ink: '#5CFF9A', face: '#D9FFC9', sw: 1.2, aura: 1.5 },
  watercolour: { soft: true, ink: null }, sticker: { flat: true, border: '#FFF5E2', sw: .8 },
  sketch: { cols: ['#CDEBC2', null, null], hatch: true, sw: .8 }, spirit: { cols: ['#07130F', '#0B1D16', null], ink: null, face: '#7DFFA8', aura: 2.3 },
  pixel: { pixel: true }, chalk: { cols: ['#2F5142', null, null], ink: '#9CF5AE', face: '#E9FFE4', chalk: true, aura: .8 },
};

// Outline of the fire: a round bowl with three tongues. s insets it, ph offsets its flicker, heart morphs it.
function flameShape(u, H0, lean, s = 1, ph = 0, heart = 0) {
  const { h, w, flick } = H0, tip = (k, a) => Math.sin(T * TAU * k + ph + a) * .5 * flick;
  const up = y => y < -7 ? -7 + (y + 7) * h : y;      // only the tongues grow; the face stays put
  const S = [[[0, 0], [3, 0], [4.7, -1.8], [4.6, -4.4]], [[4.6, -4.4], [4.5, -6.6], [3.2, -7.4], [4.2, -10.4 - tip(1.5, 1)]],
    [[4.2, -10.4 - tip(1.5, 1)], [2.6, -9.8], [2.2, -9.2], [2, -8.3]], [[2, -8.3], [2.3, -10], [.2, -11], [1, -14 - tip(1, 0)]],
    [[1, -14 - tip(1, 0)], [-1.6, -12.6], [-2.2, -10.6], [-1.9, -8.6]], [[-1.9, -8.6], [-2.4, -9.2], [-2.8, -9.8], [-3.9, -10 - tip(2, 2)]],
    [[-3.9, -10 - tip(2, 2)], [-3.4, -7.8], [-4.6, -6.6], [-4.6, -4.4]], [[-4.6, -4.4], [-4.7, -1.8], [-3, 0], [0, 0]]];
  const out = [], n = 6, N = S.length * n;
  S.forEach((c, i) => { for (let j = 0; j < n; j++) {
    const k = j / n, m = 1 - k, B = [m * m * m, 3 * m * m * k, 3 * m * k * k, k * k * k];
    let [x, y] = [0, 1].map(d => c.reduce((a, p, q) => a + p[d] * B[q], 0)); y = up(y) * s; x *= s * w;
    const a = Math.min(1.35, Math.max(0, -y - 5) / 7);
    x += (Math.sin(T * TAU * 1.5 + y * .55 + ph) * .6 * flick) * a + lean * Math.pow(a, 1.4);
    y -= (1 - s) * 1.1;
    if (heart > 0) { const q = Math.PI - (i * n + j) / N * TAU, r = 5.7 * s / 16;
      x = lerp(x, 16 * Math.pow(Math.sin(q), 3) * r, heart);
      y = lerp(y, -5.6 - (13 * Math.cos(q) - 5 * Math.cos(2 * q) - 2 * Math.cos(3 * q) - Math.cos(4 * q)) * r, heart); }
    out.push([x * u + jit(u * .05), y * u + jit(u * .05)]);
  } });
  return out;
}

// draw fn with another colour standing in for ink (light features on a dark body, light marks on a dark ground)
function withInk(col, fn) { const k = PAL.ink; PAL.ink = col || k; try { fn(); } finally { PAL.ink = k; } }

// Rising embers. They loop every 2 s, and hash() keeps each on its own path.
function embers(x, y, u, n, spread = 5.5, h = 15, seed = 0) {
  for (let i = 0; i < n; i++) {
    const p = frac(T * .5 + hash(i + seed * 13)), side = i % 2 ? 1 : -1, r = u * (.2 + .22 * hash(i + 40)) * Math.sin(p * Math.PI);
    if (r < u * .06) continue;
    const ex = x + side * u * (spread * (.55 + .5 * hash(i + 9)) + Math.sin(p * 7 + i) * .6), ey = y - u * (2 + p * h);
    paint([[ex, ey - r * 1.6], [ex + r, ey], [ex, ey + r * 1.2], [ex - r, ey]], { wash: i % 3 ? GREEN.ember : GREEN.aura, ink: null });
  }
}

function flame(x, y, u, o = {}) {
  const id = o.boilKey ?? ++CLAWD_N, rs = part => boilSeed(`flame ${id} ${part}`);
  const V = FLAME_VIEWS[o.view] || FLAME_VIEWS.front, K = FLAME_LOOKS[o.look] || {}, H0 = heatOf(o.heat), sm = clamp(o.smear || 0);
  H0.w *= V.w; H0.h *= 1 + Math.max(0, -(o.dy || 0)) * .03;
  x += (o.dx || 0) * u;
  const dy = (o.dy || 0) * u, sq = (o.sq || 0) + (o.take || 0), sw = clamp(u / 15, .45, 2.4) * (K.sw || 1) * (o.swMul || 1);
  const dir = o.flip ? -1 : 1, lean = ((o.lean || 0) - (o.smearDir ?? dir) * sm * 5) * dir - (o.rot || 0) * 5 * dir;
  const hot = c => mixCol(c, H0.hot > 0 ? '#EBFF6E' : '#2C7F7C', Math.min(.55, Math.abs(H0.hot) * .5));
  const line = K.ink === undefined ? GREEN.line : K.ink, fade = o.fade || 0;

  // the aura: two halos of real light that breathe, and one painted veil in the flame's own shape
  rs('aura');
  const A = H0.aura * (K.aura || 1) * (1 - fade), br = 1 + .06 * Math.sin(T * TAU);
  if (A > .02 && !o.noAura) {
    glow(x, y + dy - 6 * u * (1 - sq), 13.5 * u * br * (.75 + .25 * A), GREEN.aura, Math.min(1, .5 * A));
    glow(x, y + dy - 6 * u * (1 - sq), 8 * u * br, GREEN.ember, Math.min(1, .55 * A));
  }
  if (!o.noShadow) paint(ellPts(x, y + u * .2, u * 5 * H0.w * (1 - Math.min(.5, Math.abs(o.dy || 0) * .06)), u * .8, 20), { wash: K.soft || K.flat ? '#4F8F66' : '#0A2A1E', washOp: 120, ink: null });
  if (fade >= 1) return;
  if (sm > .05) for (const s of (o.smearDir === 0 ? [-1, 1] : [-(o.smearDir ?? dir)])) for (let i = 0; i < 4; i++) {
    const yy = y + dy - (8 - i * 2) * u, len = (4 + 4 * hash(i)) * u * sm, x0 = x + s * 4 * u;
    paint([[x0, yy - .55 * u], [x0 + s * len, yy + jit(u * .2)], [x0, yy + .55 * u]], { wash: i % 2 ? GREEN.mid : GREEN.edge, ink: null });
  }

  push(); translate(x, y + dy); if (o.rot) rotate(o.rot);
  scale(dir * (o.sx ?? 1) * (1 + sq * .6) * (1 + sm * .25) * (1 - fade), (o.sy ?? 1) * (1 - sq) * (1 - fade));
  const [cE, cM, cC] = (K.cols || [GREEN.edge, GREEN.mid, GREEN.core]).map(c => c && hot(c));

  // veil
  if (!o.noAura && !K.pixel) {
    rs('veil');
    if (K.border) { const B = flameShape(u, H0, lean, 1, 0, o.heart); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; paint(B.map(([p, q]) => [p + Math.cos(a) * .75 * u, q + Math.sin(a) * .75 * u]), { wash: K.border, ink: null }); } }
    else { push(); translate(0, .7 * u); scale(1.2, 1.14); paint(flameShape(u, H0, lean, 1, -.35, o.heart), { wash: GREEN.aura, washOp: K.soft ? 45 : 60 * Math.min(1.3, A), ink: null }); pop(); }
  }
  if (o.back) { rs('back'); o.back(u, sw); }   // things worn behind the body: capes, hoods
  const arm = ([d, which, , low]) => {   // low: the side view's near arm hangs on the hip, clear of the face
    rs('arm' + which);
    const a = (which === 'L' ? o.aL : o.aR) ?? .2, hook = which === 'L' ? o.armL : o.armR, s = low ? 1 : Math.sign(d);
    const up = low ? 0 : clamp((a - .5) / .6);   // a raised arm slides out past the body's edge, so it isn't hidden
    push(); translate((d * 3.9 * H0.w + s * up * 1.1) * u, (low ? -2.3 : -4 - up) * u); scale(low ? .8 : s, low ? .8 : 1); rotate(low ? 1.2 - a : -a);
    const w = Math.sin(T * TAU * 2 + d) * .25;
    paint([[-.7, -.1], [-.3, -.7], [.5, -.9], [1.5, -.7], [2.3, -.85], [3.1, -1.4 + w], [2.8, -.3], [2, .45], [.9, .85], [-.1, .75], [-.6, .4]].map(([a, b]) => [a * u, b * u]), { wash: cM || cE, ink: line, sw: sw * .8, br: K.chalk ? 'dry' : 'ink' });
    if (hook) { translate(2.6 * u, -.5 * u); hook(u, sw); }
    pop();
  };
  const big = (o.heart || 0) < .5;
  if (big && !K.pixel) V.arms.filter(a => !a[2]).forEach(arm);
  if (!o.noLegs && big) [-1.7, 1.7].forEach((lx, i) => {
    rs('foot' + i); let lift = 0, sx = 0;
    if (o.walk != null) { const p = (o.walk + i * .5) * TAU; lift = Math.max(0, Math.cos(p)) * 1; sx = Math.sin(p) * (o.view === 'side' || o.view === 'q' ? 1.2 : .2); }
    paint(ellPts((lx * V.w * (o.view === 'side' ? .5 : 1) + sx) * u, (-.15 - lift) * u, 1.15 * u, .75 * u, 12), { wash: cE, ink: K.pixel ? null : line, sw: sw * .7, br: K.chalk ? 'dry' : 'ink' });
  });

  rs('body');
  const body = flameShape(u, H0, lean, 1, 0, o.heart);
  if (K.pixel) {     // blocks sampled from the same shape
    const c = u * .95, inside = (P, px, py) => { let r = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > py) !== (P[j][1] > py) && px < (P[j][0] - P[i][0]) * (py - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) r = !r; return r; };
    const M = flameShape(u, H0, lean, .76, .8), C = flameShape(u, H0, lean, .52, 1.6);
    for (let r = 0; r < 18; r++) for (let q = -6; q <= 6; q++) { const px = q * c, py = -(r + .5) * c;
      if (inside(body, px, py)) paint([[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b]) => [px + a * (c / 2 + .8), py + b * (c / 2 + .8)]), { wash: inside(C, px, py) ? cC : inside(M, px, py) ? cM : cE, ink: null }); }
  } else {
    if (K.soft) paint(body, { wash: '#A9E8A6', washOp: 210, fill: cM, fillOp: 190, bleed: .12, tex: .9, border: .8, ink: null });
    else if (cE) paint(body, { wash: cE, ink: null });
    if (K.hatch) paint(body, { hatch: { d: u * .45, a: 45, o: { rand: .25 }, b: 'HB', c: GREEN.edge, w: 1 }, ink: null });
    if (cM && !K.soft) paint(flameShape(u, H0, lean, .8, .8, o.heart), { wash: cM, ink: null });
    if (cC) paint(flameShape(u, H0, lean, .56, 1.6, o.heart), K.soft ? { fill: cC, fillOp: 170, bleed: .15, tex: .7, ink: null } : { wash: cC, washOp: V.back ? 130 : 255, ink: null });
    if (line) paint(body, { ink: line, sw, br: K.chalk ? 'dry' : 'ink' });
  }

  // face: Clawd's eyes and mouths, moved onto the flame's belly
  if (!V.back) withInk(K.face, () => {
    push(); translate(V.cx * u, (.5 - 1.7 * (o.heart || 0)) * u); scale(V.fw * .74, .82);
    if (o.blush) for (const s of V.sides) paint(ellPts(s * 3.9 * u, -4.5 * u, .95 * u, .5 * u, 14), { wash: K.face ? '#3F9C6A' : mixCol('#CFE59A', '#F59AA6', o.blush * .6 + .45), ink: null });
    rs('eyes'); eyes(u, o, sw * 1.15, V.sides, 0); rs('mouth');
    translate((V.fw < 1 ? .5 : 0) * u, 0);
    if (o.mouth === 'maw') {
      paint([[-2.2, -4.6], [0, -4.3], [2.2, -4.6], [1.7, -2.4], [0, -1.9], [-1.7, -2.4]].map(p => p.map(v => v * u)), { wash: '#0B2A1E', ink: PAL.ink, sw });
      for (let i = 0; i < 4; i++) { const tx = -1.6 + i * .85; paint([[tx, -4.42], [tx + .7, -4.42], [tx + .35, -3.6]].map(p => p.map(v => v * u)), { wash: PAL.cream, ink: null }); if (i < 3) paint([[tx + .5, -2.2], [tx + 1.1, -2.2], [tx + .8, -2.9]].map(p => p.map(v => v * u)), { wash: PAL.cream, ink: null }); }
    } else mouth(u, o.mouth, sw * 1.15);
    if (['cat', 'masq', 'bowtie'].includes(o.hat)) faceHat(u, o.hat, sw, V.sides);
    pop();
  });
  if (o.hat) { rs('hat'); push(); translate((V.cx || 0) * .4 * u, (o.hat === 'halo' ? -6.5 * H0.h : .2) * u); scale(.86 * V.w, .86); const clay = PAL.clay; PAL.clay = GREEN.mid; hat(u, o.hat, sw); PAL.clay = clay; pop(); }
  if (big && !K.pixel) V.arms.filter(a => a[2]).forEach(arm);
  if (o.draw) o.draw(u, sw);
  pop();

  rs('embers'); if (!o.noAura) embers(x, y + dy, u, Math.round(H0.sparks), 5.5, 15, o.seed || 0);
  rs('emote');
  if (o.emote) {
    const top = EMOTE_TOP.includes(o.emote), ty = -(8.4 + 7 * H0.h) * (1 - sq);
    withInk(['dots', 'music', 'scribble'].includes(o.emote) && !K.border && !K.soft && !K.hatch ? PAL.cream : null, () =>
      emote(o.emote, x + (top ? 0 : dir * 5.6 * u), y + dy + (top ? Math.min(ty, -11 * u / u) : -10.5 * (1 - sq)) * u, u * .95, o.emoteK ?? 1, o.emoteAge ?? T));
  }
  rs('after');
}
