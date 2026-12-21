// doom3.js: reel 3, "Red Hulks riding dinosaurs". Vertical 1080×1920. Shot times follow the voiceover.
(() => {
  if (VIDEO !== 'doom3') return;
  const { P, INK, RED, withFire, hulk, dino, gladiator, doom, space, ground, battleworld, throne, puff, burst, wiped, captions } = REEL;
  const WORDS = [['Doomsday', .28, .77], ['spoilers!', .85, 1.3], ['Red', 1.71, 1.99], ['Hulks|', 2.03, 2.32], ['riding', 2.68, 2.97], ['dinosaurs!', 3.09, 3.7], ['And', 3.98, 4.35], ['you|', 4.51, 4.63], ['probably', 4.67, 4.92], ['missed', 5.16, 5.28], ['it.', 5.36, 5.49],
    ['The', 5.93, 6.01], ['post-credits|', 6.06, 6.58], ['scene', 6.66, 6.83], ['only', 6.95, 7.15], ['plays|', 7.36, 7.6], ['in', 7.76, 7.84], ['Infinity', 7.88, 8.29], ['Vision|', 8.37, 8.57], ['theaters.', 8.7, 9.02],
    ['One', 9.51, 9.71], ['Red', 9.79, 9.96], ['Hulk,', 10, 10.24], ['in', 10.44, 10.69], ['armor,', 10.77, 11.09], ['on', 11.26, 11.5], ['a', 11.54, 11.58], ['giant|', 11.62, 12.07], ['red', 12.15, 12.31], ['dinosaur.', 12.39, 12.88], ['Then', 13.31, 13.51], ['a', 13.55, 13.63], ['whole|', 13.67, 13.84], ['army', 13.96, 14.28], ['charges|', 14.45, 14.77], ['in', 14.81, 14.89], ['behind', 14.93, 15.06], ['him!', 15.3, 15.5],
    ['Random?', 15.99, 16.4], ['Not', 16.8, 17.05], ['even', 17.09, 17.17], ['close.', 17.29, 17.66], ['In', 18.14, 18.43], ['the', 18.47, 18.55], ['comics,', 18.59, 18.92], ['Doom\'s', 19.16, 19.61], ['world', 19.65, 19.77], ['has|', 19.93, 20.05], ['a', 20.09, 20.13], ['land', 20.18, 20.38], ['overrun|', 20.5, 20.95], ['by', 20.99, 21.11], ['Hulks.', 21.15, 21.44], ['Greenland.', 22, 22.49], ['And', 22.78, 22.86], ['its', 22.9, 22.94], ['ruler?', 23.06, 23.35], ['The', 23.75, 23.87], ['Red', 23.91, 24.12], ['King.', 24.28, 24.48],
    ['Now', 25.33, 25.61], ['here\'s', 25.66, 25.94], ['the|', 25.98, 26.1], ['crazy', 26.14, 26.35], ['part.', 26.55, 26.71], ['Doom', 27.16, 27.44], ['sends', 27.56, 27.73], ['a|', 27.81, 27.89], ['gladiator', 27.93, 28.42], ['there|', 28.54, 28.66], ['to', 28.7, 28.78], ['kill', 28.82, 29.03], ['him.', 29.11, 29.23], ['And', 29.52, 29.76], ['that|', 29.8, 29.92], ['gladiator', 29.96, 30.41], ['is...|', 30.53, 30.69], ['Steve', 31.06, 31.38], ['Rogers!', 31.51, 31.91],
    ['So', 32.48, 32.68], ['where', 32.81, 33.17], ['did|', 33.21, 33.33], ['Doomsday', 33.38, 33.82], ['leave|', 33.9, 34.11], ['Steve?', 34.19, 34.39], ['In', 35.04, 35.12], ['the', 35.16, 35.24], ['fighting|', 35.29, 35.49], ['pits.', 35.65, 35.81], ['Did', 36.71, 36.87], ['Marvel', 36.91, 37.24], ['just|', 37.32, 37.44], ['show', 37.48, 37.68], ['us', 37.72, 37.8], ['his|', 37.85, 37.93], ['next', 37.97, 38.17], ['fight?', 38.33, 38.54], ['Team', 39.1, 39.31], ['Steve,', 39.39, 39.63], ['or', 40, 40.2], ['Team|', 40.36, 40.69], ['Red', 40.77, 40.93], ['Hulk?', 41.01, 41.22]];

  // a green field under a green sky, sliding past at `v` px/s
  function field(t, v, y = 1330) {
    boilSeed('fsky'); paint(rectPts(-400, -400, W + 800, H + 800), { wash: '#2C6A66', ink: null }); paint(ellPts(W / 2, 1050, 1200, 720, 26), { wash: '#6FB58A', washOp: 150, ink: null }); glow(820, 420, 380, '#FFE9A8', .8); paint(ellPts(820, 420, 95, 95, 24), { wash: '#FFF0B8', ink: INK, sw: 1.6 });
    for (let l = 0; l < 2; l++) for (let i = 0; i < 4; i++) { const w = 640, x = ((i * w - t * v * (.12 + .2 * l)) % (w * 4) + w * 4) % (w * 4) - w; boilSeed(`mt${l}${i}`); const h = 170 + 130 * hash(i + l * 7), yy = y - 90 + l * 70; paint([[x - 420, yy + 300], [x - 180, yy - h * .55], [x - 20, yy - h], [x + 150, yy - h * .5], [x + 420, yy + 300]], { wash: l ? '#3F8F5C' : '#4E8F87', ink: INK, sw: 1.5 }); }
    ground(y, '#4FA25A', '#2C6B45');
    for (let i = 0; i < 12; i++) { const q = 1300, x = ((hash(i) * q - t * v) % q + q) % q - 110, yy = y + 40 + 460 * hash(i + 20); boilSeed('gr' + i); paint(P(26 + 16 * hash(i), [[-1, 0], [-.9, -1.3], [-.3, -.4], [0, -1.9], [.35, -.4], [.95, -1.2], [1, 0]]).map(([a, b]) => [x + a, yy + b]), { wash: '#2F7A48', ink: INK, sw: 1 }); }
  }
  // a Hulk on a dinosaur, at full gallop. s: dino unit
  const rider = (x, y, s, t, o = {}) => dino(x, y, s, { run: t * 2 + (o.id || 0) * .23, jaw: o.jaw ?? .5 + .4 * wob(t, 1, (o.id || 0) * .3), ...o, rider: q => hulk(-.9 * q, -5.6 * q, q * .5, { noLegs: true, noShadow: true, aL: .7, aR: 1.1 + .25 * wob(t, 2, (o.id || 0) * .2), mouth: 'teeth', boilKey: 'rh' + (o.id || 0), seed: o.id || 0, heat: { sparks: o.far ? 0 : 4 } }) });
  const dust = (x, y, t, n = 4, r = 48) => { for (let i = 0; i < n; i++) { const q = frac(t * 1.7 + i / n); puff(x - q * 260 - i * 30, y - 10 - q * 70, r * (.5 + q), .9 * (1 - q), 'd' + i); } };

  function hook(t, lt) {
    // the roar comes first, close enough to smell; then the camera drops back and there's somebody riding it
    const inn = easeOut(seg(lt, -.12, .3)), out = ease(seg(t, 1.45, 1.95)), [sx, sy] = shakeXY(t, t < 1.3 ? 14 : 8), z = lerp(1.75, 1, out), more = easeOut(seg(t, 2.6, 3.2));
    field(t, 900); camBegin(lerp(760, W / 2, out) + sx, lerp(720, 960, out) + sy, z);
    if (more > 0) { rider(lerp(-500, 200, more), 1210, 27, t, { id: 1, far: 1, dark: .22 }); rider(lerp(1700, 940, more), 1190, 24, t, { id: 2, far: 1, dark: .3 }); }
    dust(260, 1400, t); rider(lerp(-250, 470, inn), 1385, 62, t, { jaw: t < 1.4 ? .75 + .25 * wob(t, 7) : t > 3 && t < 3.9 ? 1 : .35 + .3 * wob(t, 1) });
    if (t < 1.35) sfx('ROAR!', 770, 440, 150, '#FFE08A', t - .1, { life: 1.25, stroke: '#7A1420', ink: false });
    camEnd();
  }
  function seat(x, y, s, c = '#7A2A34') { paint(rrPts(x - 1.5 * s, y - 2.6 * s, 3 * s, 3.4 * s, .6 * s), { wash: c, ink: INK, sw: 1.6 }); }
  const popcorn = (u, sw) => { for (let i = 0; i < 5; i++) paint(ellPts((-1 + i * .5) * u, (-2.4 - .4 * (i % 2)) * u, .55 * u, .5 * u, 9), { wash: '#FFF0B8', ink: INK, sw: sw * .5 }); paint(P(u, [[-1.3, -2.1], [1.3, -2.1], [1, .8], [-1, .8]]), { wash: '#F1EBDD', ink: INK, sw: sw * .7 }); for (const a of [-.65, .35]) paint(P(u, [[a, -2.05], [a + .45, -2.05], [a + .38, .75], [a + .05, .75]]), { wash: '#C9414B', ink: null }); };
  function missed(t, lt, dur) {
    // the credits roll on a small screen; our flame has already left
    boilSeed('cin'); paint(rectPts(-200, -200, W + 400, H + 400), { wash: '#1B1430', ink: null }); glow(W / 2, 560, 560, '#9FB8E8', .5);
    paint(rectPts(210, 330, 660, 420, 3), { wash: '#0A0D18', ink: '#5B6A9A', sw: 3 }); for (let i = 0; i < 7; i++) { const y = 380 + ((i * 62 - t * 90) % 372 + 372) % 372, w = 120 + 150 * hash(i); boilSeed('cr' + i); paint(rectPts(W / 2 - w / 2, y, w, 16), { wash: '#C9D4F0', ink: null }); }
    for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) { boilSeed('se' + r + i); seat(90 + i * 180 + r * 60 - 30, 1040 + r * 130, 54, r ? '#7A2A34' : '#5A2030'); }
    ground(1330, '#2A2140', '#5B4F80'); const go = seg(t, 5.0, 5.8), stop = t < 5.05;
    flame(lerp(430, 1250, easeIn(go)), 1370, 40, { ...flameFeel(stop ? 'happy' : 'relieved', t, { emote: null }), view: stop ? 'front' : 'side', eyes: 'happy', mouth: 'smile', walk: stop ? null : t * 2.6, aR: .9, armR: popcorn, sq: .05 * wob(t, 2) });
  }
  function vision(t, lt, dur) {
    // the wide screen: the only place it plays
    const on = backOut(seg(t, 6.0, 6.5)), inf = backOut(seg(t, 7.8, 8.15)), [sx, sy] = shakeXY(t, t > 8.7 ? 9 : 0);
    boilSeed('iv'); paint(rectPts(-200, -200, W + 400, H + 400), { wash: '#140E26', ink: null }); camBegin(W / 2 + sx, 960 + sy, 1 + .06 * ease(lt / dur)); glow(W / 2, 760, 820 * on, '#FFB25E', .8);
    const h = 330 * on, y = 780; paint(rectPts(30, y - h, 1020, h * 2, 3), { wash: '#6FB58A', ink: INK, sw: 4 });
    if (on > .7) { paint(rectPts(34, y + 130, 1012, 196, 2), { wash: '#4FA25A', ink: null }); paint(ellPts(850, y - 170, 62, 62, 20), { wash: '#FFF0B8', ink: INK, sw: 1.4 }); dust(330, y + 270, t, 3, 30); rider(430, y + 280, 36, t, { jaw: t > 8.7 ? 1 : .3 }); paint(rectPts(30, y - h, 1020, h * 2, 3), { ink: '#E8B84A', sw: 5 }); }
    if (inf > .02) { glow(W / 2, 300, 330 * inf, '#FFD36A', 1); const q = []; for (let i = 0; i <= 40; i++) { const a = i / 40 * TAU, d = 1 + Math.sin(a) ** 2; q.push([W / 2 + 190 * inf * Math.cos(a) / d, 300 + 210 * inf * Math.sin(a) * Math.cos(a) / d]); } boilSeed('inf'); paint(ribbon(q, 46 * inf), { wash: INK, ink: null }); paint(ribbon(q, 30 * inf), { wash: '#FFE08A', ink: null }); }
    for (let i = 0; i < 5; i++) { const j = Math.max(0, wob(t, 2, i * .23)) * (t > 8.6 ? 1 : .15); flame(110 + i * 215, 1400 - j * 60, 19, { view: 'back', aL: .3 + j, aR: .3 + j, noShadow: true, seed: i, heat: { h: .8, aura: .5, sparks: 0 } }); boilSeed('sv' + i); seat(110 + i * 215, 1405, 52); }
    camEnd();
  }
  function armor(t, lt, dur) {
    // iron slams on; then the camera drops and he's standing on something alive
    const a = backOut(seg(t, 10.6, 10.84)), dn = ease(seg(t, 11.25, 11.95)), hit = t > 10.8, ro = t > 12.35, [sx, sy] = shakeXY(t, (hit ? 26 * (1 - seg(t, 10.8, 11.2)) : 0) + (ro ? 11 : 0));
    field(t, 60); camBegin(lerp(410, W / 2, dn) + sx, lerp(620, 940, dn) + sy, lerp(1.9, 1, dn));
    dino(420, 1390, 72, { jaw: ro ? .85 + .15 * wob(t, 8) : .06, id: 5, rider: q => hulk(-.9 * q, -5.7 * q, q * .46, { armor: a, noLegs: true, noShadow: true, aL: hit ? .9 : .3, aR: hit ? .9 : .3, sq: spring(t, 10.8, 6, 20) * .14 + .03 * wob(t, .8), mouth: hit ? 'teeth' : 'flat', boilKey: 'rh5', heat: { h: 1.1 + .4 * seg(t, 10.8, 11), aura: 1.2 } }) });
    if (hit) withFire(RED, () => burst(355, 830, seg(t, 10.8, 11.25), 360));
    if (ro) sfx('ROAR!', 640, 420, 170, '#FFE08A', t - 12.38, { life: .95, stroke: '#7A1420', ink: false }); camEnd();
  }
  function army(t, lt, dur) {
    const [sx, sy] = shakeXY(t, 16), k = ease(lt / dur); field(t, 1200, 1180); camBegin(W / 2 + sx, 960 + sy, 1.12 - .1 * k);
    [[930, 1130, 17, 11, .5, .1], [610, 1120, 16, 12, .5, .2], [250, 1140, 18, 13, .5, .15], [800, 1210, 26, 14, .28, .35], [280, 1230, 28, 15, .28, .45], [930, 1330, 36, 16, .1, .6]].forEach(([x, y, s, id, dark, d]) => { const q = easeOut(seg(lt, d, d + .6)); if (q > 0) rider(x - (1 - q) * 1300, y, s, t, { id, dark, far: 1 }); });
    dust(150, 1440, t, 5, 60); rider(400 + 30 * wob(t, .7), 1435, 54, t, { id: 0, jaw: .8 }); camEnd();
  }
  function book(x, y, s, open, draw) { boilSeed('book'); push(); translate(x, y); scale(s); paint([[-330 * open - 20, -190], [0, -165], [330 * open + 20, -190], [330 * open + 20, 200], [0, 225], [-330 * open - 20, 200]], { wash: '#B9303A', ink: INK, sw: 2.4 }); if (open > .3) { paint([[-310 * open, -178], [-4, -150], [-4, 205], [-310 * open, 180]], { wash: '#FFF5E2', ink: INK, sw: 1.6 }); paint([[310 * open, -178], [4, -150], [4, 205], [310 * open, 180]], { wash: '#FFF5E2', ink: INK, sw: 1.6 }); if (open > .9) draw(); } pop(); }
  function clue(t, lt, dur) {
    space(t, ['#10231F', '#143A30', '#1A2A55']); camBegin(W / 2, 960, 1 + .07 * ease(lt / dur)); ground(1330);
    const op = backOut(seg(t, 16.75, 17.1)), no = t > 16.8;
    book(W / 2, 560 + 12 * wob(t, .6), backOut(seg(lt, .05, .4)) * 1.25, clamp(op, .12, 1.05), () => { for (const [x, y, w, h, c] of [[-290, -150, 130, 150, '#6FB58A'], [-145, -140, 125, 145, '#E8B84A'], [-290, 20, 270, 150, '#8A63B0'], [20, -140, 270, 180, '#6FB58A'], [20, 60, 130, 120, '#3E8FD0'], [165, 55, 125, 118, '#D98B4A']]) paint(rectPts(x, y, w, h, 2), { wash: c, ink: INK, sw: 1.4 }); dino(125, 32, 14, { id: 7, jaw: .7 }); hulk(-155, 165, 9.5, { noShadow: true, noAura: true, heat: { sparks: 0 } }); });
    flame(W / 2, 1340, 40, { ...flameFeel(no ? 'mischief' : 'confused', t, { emote: null }), rot: no ? .06 * wob(t, 4) * (1 - seg(t, 16.8, 17.6)) : -.06, lookY: -1, aL: no ? 1.1 : .3, aR: .95, sq: .04 * wob(t, 1.5), armR: (u, sw) => { paint(ribbon([[0, .4 * u], [0, -1.6 * u]], .6 * u), { wash: '#8A5B3A', ink: INK, sw: sw * .7 }); paint(ellPts(0, -3.2 * u, 1.8 * u, 1.8 * u, 20), { wash: '#CDEFFF', washOp: 170, ink: INK, sw: sw * 1.6 }); } });
    camEnd();
  }
  function land(t, lt, dur) {
    // Doom's patchwork planet, then down onto one patch of it: the hills are full of Hulks
    if (t < 20.3) { const z = easeIn(seg(t, 19.85, 20.3)); space(t); camBegin(lerp(W / 2, 720, z), lerp(960, 960, z), 1 + 3.2 * z);
      doom(W / 2, 1010, 52, { noShadow: true, noLegs: true, aL: .9, aR: .9, sq: .03 * wob(t, .8), wide: t > 19.16 }); battleworld(W / 2, 1090, 330 * backOut(seg(lt, .05, .5)), 1, .25 * lt);
      const g = pulse(t, 3); if (t > 19.6) glow(720, 960, 170 + 60 * g, '#6BFF7A', 1); camEnd(); return; }
    const nm = backOut(seg(t, 21.98, 22.25)), [sx, sy] = shakeXY(t, t > 22 ? 16 * (1 - seg(t, 22, 22.4)) : 0);
    field(t, 0, 1180); camBegin(W / 2 + sx, 960 + sy, 1.12 - .1 * ease(seg(t, 20.3, 21)));
    [[190, 1020, 15], [850, 1010, 16], [520, 1060, 19], [270, 1230, 25], [800, 1240, 26], [540, 1400, 36]].forEach(([x, y, u], i) => { const t0 = 20.6 + i * .11, k = backOut(seg(t, t0, t0 + .28)); if (k > .02) hulk(x, y + (1 - k) * 60, u * k, { ...jump(t, t0 + .5 + .1 * i, t0 + .9 + .1 * i, 2), seed: i, boilKey: 'lh' + i, aL: .6 + .5 * Math.max(0, wob(t, 2, i * .2)), aR: .6 + .5 * Math.max(0, wob(t, 2, i * .2 + .5)), heat: { sparks: 2 } }); });
    if (nm > .02) { push(); translate(W / 2, 560); scale(nm); rotate(-.03); boilSeed('sign'); for (const s of [-1, 1]) paint(rectPts(s * 300 - 22, 60, 44, 300, 3), { wash: '#6B4630', ink: INK, sw: 1.8 }); paint(rectPts(-440, -110, 880, 220, 6), { wash: '#8A5B3A', ink: INK, sw: 2.6 }); pop(); if (nm > .5) letter('GREENLAND', W / 2, 562, 140, '#8CFF7A', { stroke: INK, ink: false, rot: -.03, strokeW: .2 }); }
    camEnd();
  }
  function lair() { boilSeed('lair'); paint(rectPts(-300, -300, W + 600, H + 600), { wash: '#2A0F18', ink: null }); glow(W / 2, 700, 860, '#FF5A3A', .55); for (let i = 0; i < 5; i++) { const x = i * 270; paint([[x - 90, 1350], [x - 50, 300 + 170 * hash(i)], [x + 10, 170 + 200 * hash(i + 3)], [x + 60, 420], [x + 100, 1350]], { wash: '#43161F', ink: INK, sw: 1.6 }); } }
  function king(t, lt, dur) {
    const on = t > 23.9, b = backOut(seg(t, 23.9, 24.15)), [sx, sy] = shakeXY(t, on ? 24 * (1 - seg(t, 23.9, 24.5)) : 0);
    lair(); camBegin(W / 2 + sx, 900 + sy, 1 + .12 * easeOut(seg(t, 23.9, 24.2)) + .04 * ease(lt / dur)); ground(1280, '#3A1620', '#7A2F3A'); throne(W / 2, 1250, 34);
    if (on) { withFire(RED, () => burst(W / 2, 880, seg(t, 23.9, 24.5), 680)); hulk(W / 2, 1200, 47 * b, { crown: true, noLegs: true, noShadow: true, aL: .95, aR: .95, sq: spring(t, 23.95, 6, 18) * .14, mouth: 'teeth', heat: { h: 1.6, aura: 1.7, sparks: 9 } }); }
    else for (const s of [-1, 1]) { glow(W / 2 + s * 70, 900, 130, '#FF5A3A', 1); boilSeed('re' + s); paint([[s * 25, 915], [s * 125, 868], [s * 118, 925], [s * 40, 938]].map(([a, q]) => [W / 2 + a, q]), { wash: '#FFC27A', ink: null }); }
    camEnd();
  }
  function sent(t, lt, dur) {
    // Doom points; a black shape marches out from under his throne
    const pt = backOut(seg(t, 27.15, 27.4)), w = seg(t, 27.8, 29.4), [sx, sy] = shakeXY(t, t > 27.2 ? 12 * (1 - seg(t, 27.2, 27.6)) : 0);
    space(t, ['#16302B', '#23483F', '#143A30']); camBegin(W / 2 + sx, 960 + sy, 1.02 + .04 * ease(lt / dur)); throne(W / 2, 950, 31); glow(W / 2, 700, 600, '#FFE9A8', .4);
    doom(W / 2, 900, 26, { white: true, noShadow: true, noLegs: true, aL: .2, aR: lerp(.2, 1.35, pt), wide: t > 27.15, lookX: t > 27.15 ? .8 : wob(t, .6), sq: .03 * wob(t, .8), heat: { h: 1.3, aura: 1.5 } });
    ground(1130, '#1D3B36', '#3C8A6A'); if (w > 0) { const k = easeOut(seg(t, 27.8, 28.1)); glow(lerp(250, 800, w), 1200, 330 * k, '#FF7A5A', .7); gladiator(lerp(250, 800, w), 1400, 31 * k, { black: 1, walk: t * 1.6, sq: .05 * Math.abs(wob(t, 1.6)), aL: .4, aR: .9, noAura: true, heat: { sparks: 0 } }); }
    else flame(230, 1390, 24, { ...flameFeel('excited', t, { emote: null }), aL: 1.1, aR: 1.1, sq: .08 * wob(t, 2) });
    camEnd();
  }
  function itsHim(t, lt, dur) {
    const k = seg(t, 31.03, 31.12), z = ease(seg(t, 29.5, 30.9)), [sx, sy] = shakeXY(t, k ? 30 * (1 - seg(t, 31.05, 31.7)) : 3 * z);
    space(t, k ? ['#1A2A55', '#33589E', '#7A2A34'] : ['#05070E', '#0C1430', '#0A1420']); camBegin(W / 2 + sx, lerp(960, 900, z) + sy, 1 + .22 * z - .1 * easeOut(k)); glow(W / 2, 800, 660, k ? '#FFE9A8' : '#5E86D8', k ? .9 : .5); if (k) burst(W / 2, 800, seg(t, 31.05, 31.7), 720);
    ground(1330, k ? '#24406E' : '#0A0F1C', '#53658F'); gladiator(W / 2, 1340, 52, { black: 1 - k, aL: k ? .8 : .3, aR: k ? 1.3 : .5, sq: k ? spring(t, 31.05, 6, 18) * .16 + .03 * wob(t, 1.5) : .02 * wob(t, 1), noAura: !k, heat: { h: 1.2 + .3 * k, aura: 1.6, sparks: k ? 9 : 0 } }); camEnd();
  }
  // the pits: a ring wall full of spectators, a gate in the middle. gate 0..1 raises it
  function arena(t, gate = 0, cheer = .4) {
    boilSeed('ar'); paint(rectPts(-300, -300, W + 600, H + 600), { wash: '#3A2440', ink: null }); glow(W / 2, 350, 760, '#FFB25E', .6);
    for (let r = 0; r < 3; r++) { const y = 420 + r * 135; boilSeed('row' + r); paint(rectPts(-200, y, W + 400, 150, 4), { wash: ['#6A4A4A', '#7C5852', '#8E675B'][r], ink: INK, sw: 1.8 }); for (let i = 0; i < 9; i++) { const x = 40 + i * 125 + (r % 2) * 50, j = Math.max(0, wob(t, 2, hash(i + r * 9))) * cheer * 34; boilSeed('sp' + r + i); paint(P(27, [[-1.2, 0], [-1.4, -1.6], [-.7, -2.4], [0, -3.6], [.7, -2.4], [1.4, -1.6], [1.2, 0]]).map(([a, b]) => [x + a, y + 8 - j + b]), { wash: (i + r) % 3 ? '#1D7F48' : '#B3202A', ink: INK, sw: 1.2 }); for (const s of [-1, 1]) paint(ellPts(x + s * 11, y - 28 - j, 4, 6, 8), { wash: '#FFF9EA', ink: null }); } }
    boilSeed('wall'); paint(rectPts(-200, 800, W + 400, 330, 4), { wash: '#B08A66', ink: INK, sw: 2.2 }); for (let i = 0; i < 9; i++) inkLine([[i * 135 + 20, 810], [i * 135 + 14, 1120]], .8, '#7A5A44', 'dry', .2);
    paint([[310, 1140], [310, 860], [400, 730], [540, 690], [680, 730], [770, 860], [770, 1140]], { wash: '#120A12', ink: INK, sw: 3 });
    ground(1125, '#D9B27A', '#A97F4E'); return () => { if (gate < 1) { boilSeed('bars'); const y0 = 1125 - gate * 420; for (let i = 0; i < 6; i++) { const top = Math.max(y0 - 395, [812, 728, 704, 704, 728, 812][i]); if (y0 - top > 8) paint(rectPts(340 + i * 76, top, 20, y0 - top, 2), { wash: '#4A4F5C', ink: INK, sw: 1.2 }); } for (const q of [-120, -230]) if (y0 + q > 850) paint(rectPts(318, y0 + q, 446, 18, 2), { wash: '#4A4F5C', ink: INK, sw: 1.2 }); } };
  }
  function pits(t, lt, dur) {
    const z = ease(seg(t, 34.6, 35.3)); camBegin(W / 2, lerp(900, 1010, z), 1 + .22 * z); const bars = arena(t, 0, t > 35 ? 1 : .4); bars();
    const p = seg(t, 32.4, 34.4), walk = p > 0 && p < 1; gladiator(lerp(-140, W / 2, ease(p)), 1390, 34, { ...(walk ? { walk: t * 2 } : {}), lookX: walk ? 1 : wob(t, .7) * 1.3, aL: .5, aR: t > 35 ? 1.2 : .6, sq: walk ? .05 * Math.abs(wob(t, 2)) : .04 * wob(t, 1.2) }); camEnd();
  }
  function next(t, lt, dur) {
    // the gate goes up behind him, and the thing from the credits comes out
    const g = ease(seg(t, 36.95, 37.7)), c = easeOut(seg(t, 37.75, 38.35)), ro = t > 38.1, [sx, sy] = shakeXY(t, g > 0 && g < 1 ? 7 : ro ? 18 : 0);
    camBegin(W / 2 + sx, 990 + sy, 1.08 + .06 * ease(lt / dur)); const bars = arena(t, g, ro ? 1 : .2);
    if (g > .1 && c < .05) for (const s of [-1, 1]) { glow(W / 2 + s * 62, 890, 110 * g, '#FF5A3A', 1); boilSeed('ge' + s); paint([[s * 25, 900], [s * 105, 862], [s * 98, 908]].map(([a, q]) => [W / 2 + a, q]), { wash: '#FFC27A', ink: null }); }
    if (c >= .05) rider(lerp(480, 400, c), lerp(1125, 1270, c), lerp(22, 45, c), t, { id: 21, jaw: ro ? 1 : .2 }); bars();
    gladiator(800, 1420, 27, { ...(c > .2 ? { ...flameFeel('surprised', t, { emote: null }) } : {}), lookX: c > .2 ? -1.5 : 0, aL: .8, aR: c > .2 ? 1.3 : .5, rot: .08 * c, sq: c > .2 ? spring(t, 38.1, 6, 18) * .15 : .03 * wob(t, 1) }); camEnd();
  }
  function versus(t, lt, dur) {
    const a = backOut(seg(t, 38.98, 39.3)), b = backOut(seg(t, 40.25, 40.6)), cl = t > 41.2 ? Math.exp(-(t - 41.2) * 4) : 0, v = backOut(seg(t, 39.95, 40.2)), [sx, sy] = shakeXY(t, 26 * cl + (t > 40.3 ? 14 * (1 - seg(t, 40.3, 40.7)) : 0));
    boilSeed('vs'); paint(rectPts(-200, -200, W + 400, H + 400), { wash: '#24406E', ink: null }); camBegin(W / 2 + sx, 960 + sy, 1);
    paint([[W + 300, -200], [W + 300, H + 300], [330 + 1100 * (1 - b), H + 300], [750 + 1100 * (1 - b), -200]], { wash: '#8E2230', ink: null }); glow(250, 900, 480, '#8FC4FF', .6); if (b > .1) glow(830, 800, 520, '#FF7A4A', .7);
    ground(1370, '#1B1430', '#5B4F80');
    gladiator(270 - (1 - a) * 700 + 40 * cl, 1390, 34, { lookX: 1.2, aL: .7, aR: 1.15 + .15 * wob(t, 2), sq: .05 * wob(t, 2), heat: { h: 1.2, aura: 1.3 } });
    if (b > .02) { dino(905 + (1 - b) * 900, 1110, 45, { flip: 1, id: 9, jaw: .55 + .4 * wob(t, 1.3) }); hulk(805 + (1 - b) * 900 - 40 * cl, 1390, 34, { lookX: -1.2, aL: .8, aR: 1 + .2 * wob(t, 2), sq: .05 * wob(t, 2, .5) }); }
    if (v > .02) { boilSeed('bolt'); paint(starPts(W / 2, 430, 210 * v * (1 + .06 * pulse(t, 4)), .62, 11, t * .4), { wash: '#FFE08A', ink: INK, sw: 2.4 }); if (v > .4) letter('VS', W / 2, 435, 170, '#C9303C', { stroke: INK, strokeW: .16, ink: false, rot: -.08 + .03 * wob(t, 2) }); }
    if (t > 41.5) { const k = backOut(seg(t, 41.5, 41.8)); push(); translate(285, 730 + 10 * wob(t, 1.5)); scale(k); boilSeed('cb'); paint([[-40, 60], [10, 125], [50, 60]], { wash: '#FFF9EA', ink: INK, sw: 2 }); paint(rrPts(-170, -75, 340, 150, 60), { wash: '#FFF9EA', ink: INK, sw: 2.4 }); for (let i = 0; i < 3; i++) paint(ellPts(-80 + i * 80, -14 * Math.max(0, wob(t, 1.6, -i * .15)), 19, 19, 14), { wash: GREEN.edge, ink: null }); pop(); }
    camEnd();
  }
  const cap = fn => (t, lt, dur) => { fn(t, lt, dur); captions(t, WORDS); };
  shots([[0, cap(wiped(hook, 0, 1))], [4.35, cap(wiped(missed, 1, 0))], [5.85, cap(wiped(vision, 0, 1))], [9.4, cap(wiped(armor, 1, 0))], [13.25, cap(wiped(army, 0, 1))], [15.85, cap(wiped(clue, 1, 1))], [18.1, cap(wiped(land, 1, 0))], [22.72, cap(king)], [25.2, cap(wiped(sent, 1, 0))], [29.45, cap(wiped(itsHim, 0, 1))], [32.3, cap(wiped(pits, 1, 0))], [36.55, cap(next)], [38.95, cap(wiped(versus, 1, 0))]]);
})();
