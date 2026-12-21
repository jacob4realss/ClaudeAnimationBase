// doom1.js: reel 1, "Doom replaced everything". Vertical 1080×1920. Shot times follow the voiceover.
(() => {
  if (VIDEO !== 'doom1') return;
  const { P, INK, doom, thor, steve, tony, reed, space, ground, earth, battleworld, throne, ship, puff, burst, fireWipe, wiped, captions, shield } = REEL;
  const WORDS = [['Doomsday', .28, .74], ['spoilers!', .77, 1.3], ['Doom', 1.79, 2.1], ['didn\'t', 2.15, 2.38], ['just', 2.4, 2.6], ['win.', 2.64, 2.84], ['He', 3.33, 3.48], ['replaced', 3.5, 4], ['everything.', 4.02, 4.63],
    ['At', 5, 5.18], ['the', 5.2, 5.34], ['end,', 5.36, 5.7], ['there', 5.85, 6], ['are', 6.01, 6.12], ['only|', 6.14, 6.4], ['two', 6.42, 6.7], ['Earths', 6.75, 7.1], ['left.', 7.11, 7.31], ['And', 7.76, 8], ['they\'re', 8.21, 8.4], ['about|', 8.41, 8.64], ['to', 8.66, 8.8], ['collide.', 8.82, 9.14],
    ['That\'s', 9.67, 9.98], ['exactly', 10, 10.5], ['what|', 10.57, 10.7], ['Doom', 10.73, 10.95], ['is', 10.97, 11.03], ['waiting|', 11.05, 11.32], ['for.', 11.34, 11.5], ['He', 11.86, 12.05], ['needs|', 12.07, 12.29], ['two', 12.31, 12.53], ['things.', 12.55, 12.8],
    ['The', 13.41, 13.55], ['heart', 13.57, 13.75], ['of', 13.77, 13.87], ['the', 13.89, 13.96], ['multiverse,', 13.98, 14.42], ['and', 14.75, 15.05], ['innocent|', 15.11, 15.58], ['blood.', 15.6, 15.8], ['So', 16.41, 16.8], ['he', 16.9, 17.08], ['takes|', 17.1, 17.4], ['Steve', 17.43, 17.73], ['Rogers\'|', 17.75, 18.1], ['son.', 18.16, 18.41],
    ['And', 18.77, 19.04], ['every', 19.06, 19.45], ['universe|', 19.5, 20], ['goes', 20.03, 20.34], ['dark.', 20.36, 20.56], ['Then,', 21.09, 21.5], ['from', 21.7, 21.84], ['the', 21.86, 21.96], ['pieces,', 21.98, 22.4], ['he', 22.59, 22.8], ['builds|', 22.83, 23.05], ['one', 23.08, 23.45], ['new', 23.48, 23.7], ['world.', 23.73, 23.93], ['His!', 24.46, 24.7],
    ['White', 25.57, 25.88], ['armor.', 25.9, 26.18], ['Giant', 26.63, 27.1], ['throne.', 27.12, 27.44], ['Reed', 27.89, 28.2], ['Richards|', 28.22, 28.64], ['preaching', 28.66, 29.1], ['for', 29.11, 29.33], ['him.', 29.35, 29.43], ['The', 29.88, 29.98], ['Avengers|', 30, 30.43], ['didn\'t', 30.45, 30.7], ['lose', 30.73, 30.92], ['a|', 30.94, 31.04], ['fight.', 31.06, 31.26], ['They', 31.79, 31.9], ['lost|', 31.91, 32.2], ['reality.', 32.28, 32.52],
    ['So', 33.05, 33.5], ['who\'s', 33.78, 34.1], ['left|', 34.15, 34.37], ['to', 34.39, 34.45], ['stop', 34.47, 34.82], ['him?', 34.84, 34.98]];

  function hook(t, lt) {
    const hit = seg(t, 3.95, 4.25), z = 1 + .04 * wob(t, .25) + .1 * ease(seg(t, 1.7, 2.7)) + .16 * easeOut(hit), [sx, sy] = shakeXY(t, 26 * (1 - seg(t, 4.02, 4.6)) * (t > 4.02 ? 1 : 0));
    space(t); camBegin(W / 2 + sx, 900 + sy, z);
    // little worlds drift behind; each turns into Doom's green when he powers up
    for (let i = 0; i < 6; i++) { const a = i / 6 * TAU + t * .25, x = W / 2 + Math.cos(a) * 430, y = 640 + Math.sin(a) * 430, k = backOut(seg(t, 4.02 + i * .05, 4.35 + i * .05)); if (k > .02) glow(x, y, 150 * k, GREEN.aura, .8); boilSeed('orb' + i); paint(ellPts(x, y, 62, 62, 20, 1), { wash: k > .3 ? GREEN.edge : ['#3E8FD0', '#D98B4A', '#8A63B0', '#D7C36A', '#B9505A', '#4FA79C'][i], ink: INK, sw: 1.5 }); if (k > .3) { paint(ellPts(x - 17, y - 5, 11, 7, 10), { wash: '#E9FFE4', ink: null }); paint(ellPts(x + 17, y - 5, 11, 7, 10), { wash: '#E9FFE4', ink: null }); } }
    burst(W / 2, 760, seg(t, 4.02, 4.6), 620);
    ground(1330);
    const inn = backOut(seg(lt, 0, .32)), up = ease(seg(t, 3.3, 4.02));
    doom(W / 2, 1335, 62 * (.55 + .45 * inn), { eyes: 'narrow', sq: .06 * wob(t, .7) + .2 * up * (1 - hit) + spring(t, 4.02, 6, 20) * .16, aL: lerp(.1, 1.35, easeOut(hit)), aR: lerp(.1, 1.35, easeOut(hit)), lookX: t < 1.7 ? wob(t, .5) : 0, wide: hit > .1, heat: { h: 1.2 + .7 * hit, aura: 1.4 + .9 * hit, sparks: 8, flick: 1 + hit } });
    camEnd();
  }
  function collide(t, lt, dur) {
    const k = seg(t, 4.85, 9.5), near = easeIn(seg(t, 7.6, 9.45)), [sx, sy] = shakeXY(t, 20 * near), sep = lerp(lerp(470, 330, ease(k * 1.3)), 205, near);
    space(t, ['#0D1430', '#3A1A3F', '#4A1E2C']); camBegin(W / 2 + sx, H / 2 + sy, 1 + .12 * near, .03 * wob(t, .2));
    const red = .35 + .65 * near; glow(W / 2, 800, 620 * red, '#FF5A4A', red); glow(W / 2, 800, 320 * red, '#FFE08A', near);
    const face = t < 6.4 ? 'normal' : 'scared', m = t < 6.4 ? 'smile' : t < 8.6 ? 'wobble' : 'wail', p1 = backOut(seg(lt, .1, .5)), p2 = backOut(seg(lt, .3, .75)), tw = near > .1 ? jit(6 * near) : 0;
    earth(W / 2 - sep * .5 + tw, 800 - sep * 1.02 + 16 * wob(t, .5), 290 * p1, { id: 1, face, mouth: m, lookX: 1 }); earth(W / 2 + sep * .5, 800 + sep * 1.02 + 16 * wob(t, .5, .5), 290 * p2, { id: 2, flip: 1, face, mouth: m, lookX: -1 });
    if (near > .15) for (let i = 0; i < 10; i++) { const a = hash(i) * TAU, q = frac(t * 1.6 + hash(i + 7)), r = 60 + 460 * q; paint(starPts(W / 2 + Math.cos(a) * r, 800 + Math.sin(a) * r, 26 * near * (1 - q) + 3, .4, 4, t * 3), { wash: i % 2 ? '#FFE08A' : '#FF7A5A', ink: null }); }
    camEnd();
  }
  function waiting(t, lt, dur) {
    space(t, ['#1A1230', '#3A1A3F', '#4A1E2C']); camBegin(W / 2, 960, 1.02 + .1 * ease(lt / dur));
    glow(W / 2, 480, 420, '#FF7A4A', .8);
    const s = 260 - 40 * ease(lt / dur); earth(W / 2 - s, 480, 175, { id: 1, face: 'scared', lookX: 1 }); earth(W / 2 + s, 480, 175, { id: 2, flip: 1, face: 'scared', lookX: -1 });
    ground(1330, '#231B3A', '#5B3F6A');
    // he taps a foot and checks an hourglass
    const tap = Math.abs(Math.sin(t * TAU * 1.5));
    doom(W / 2 - 90, 1335, 50, { sq: .05 * tap, rot: .03 * wob(t, .75), aL: .1, aR: .75, lookX: lt < 1 ? 1.4 : -.6, heat: { h: 1.15, aura: 1.3 } });
    push(); translate(815, 940 + 10 * wob(t, .7)); rotate(TAU / 2 * ease(seg(lt, .5, .95))); boilSeed('hg'); const q = seg(lt, .95, dur);
    glow(0, 0, 190, GREEN.aura, .8); paint([[-70, -105], [70, -105], [14, 0], [70, 105], [-70, 105], [-14, 0]], { wash: '#CDEFE8', ink: INK, sw: 2 });
    paint([[-48, -72], [48, -72], [10, -8], [-10, -8]], { wash: GREEN.mid, ink: null }); paint([[-lerp(10, 54, 1 - q), 100], [lerp(10, 54, 1 - q), 100], [0, 60]], { wash: GREEN.mid, ink: null });
    for (const y of [-118, 118]) paint(rectPts(-88, y - 15, 176, 30, 2), { wash: '#E8B84A', ink: INK, sw: 1.8 }); pop();
    camEnd();
  }
  function twoThings(t, lt, dur) {
    space(t, ['#0C1D2B', '#14443A', '#1A2A55']); camBegin(W / 2, 960, 1 + .05 * ease(lt / dur));
    const a = backOut(seg(t, 13.45, 13.85)), b = backOut(seg(t, 14.95, 15.35)), q = seg(t, 12.25, 12.6);
    ground(1330);
    doom(W / 2, 1335, 40, { aL: lerp(.2, 1.25, ease(q)), aR: lerp(.2, 1.25, ease(q)), sq: .04 * wob(t, .8), lookX: b > .5 ? 1.3 : a > .5 ? -1.3 : 0, wide: a > .5, heat: { h: 1.1, aura: 1.5 } });
    // empty slots appear first, then each item lands in its slot
    for (const [x, k, c] of [[285, a, GREEN.aura], [795, b, '#FF5A5A']]) { boilSeed('slot' + x); const y = 540 + 14 * wob(t, .5, x); if (q > .05) for (let i = 0; i < 12; i++) { const an = i / 12 * TAU + t * .4, r = 205 * backOut(q); paint(ellPts(x + Math.cos(an) * r, y + Math.sin(an) * r, 11, 11, 10), { wash: k > .5 ? c : '#5F7D8C', ink: null }); } if (k > .02) glow(x, y, 330 * k, c, .9); }
    if (a > .02) { // the world heart: a glowing green heart with roots
      const x = 285, y = 540 + 14 * wob(t, .5, 285), s = 125 * a * (1 + .1 * pulse(t, 4)); boilSeed('wh');
      for (const [p, q2] of [[-.9, 1.25], [-.35, 1.5], [.35, 1.5], [.9, 1.25]]) paint(ribbon([[x + p * .3 * s, y + .4 * s], [x + p * .7 * s, y + .9 * s], [x + p * s, y + q2 * s * .98]], .2 * s, 4), { wash: '#8A6A3A', ink: INK, sw: 1.2 });
      paint(heartPts(x, y, s), { wash: GREEN.mid, ink: INK, sw: 2.4 }); paint(heartPts(x, y, s * .58), { wash: GREEN.core, ink: null });
    }
    if (b > .02) { const x = 795, y = 540 + 14 * wob(t, .5, 795), s = 118 * b * (1 + .08 * pulse(t, 4)); boilSeed('bd');
      paint([[0, -1.45], [.35, -.75], [.8, 0], [.85, .5], [.5, .95], [0, 1.1], [-.5, .95], [-.85, .5], [-.8, 0], [-.35, -.75]].map(([p, r]) => [x + p * s, y + r * s]), { wash: '#C9303C', ink: INK, sw: 2.4, curv: .4 }); paint(ellPts(x - .38 * s, y + .3 * s, .14 * s, .3 * s, 12, 0, .3), { wash: '#FFC9C2', ink: null }); }
    camEnd();
  }
  function taken(t, lt, dur) {
    // the little one plays with a shield; a shadow falls; he is lifted away
    const sh = ease(seg(t, 16.45, 17.05)), up = easeIn(seg(t, 17.45, 18.55)), grab = seg(t, 17.1, 17.4);
    space(t, ['#20406A', '#3A6A8A', '#2F7A66'], sh * .6); camBegin(W / 2, 960 - 60 * up, 1.06);
    if (sh > 0) { const s = 92; doom(W / 2, 1560, s * (.8 + .2 * sh), { fade: 0, noShadow: true, aL: .9 * grab, aR: .9 * grab, wide: grab > .2, sq: spring(t, 17.1, 6, 16) * .05, dy: (1 - sh) * 14, heat: { h: 1.1, aura: 1 } }); }
    ground(1290, mixCol('#3E8A5A', '#163A34', sh)); const y = 1330 - 620 * up;
    if (grab > 0) { glow(W / 2, y - 130, 380 * grab, GREEN.aura, 1); boilSeed('ring'); for (let i = 0; i < 3; i++) paint(ellPts(W / 2, y - 40 - i * 95 + 12 * wob(t, 2, i * .3), 210 * grab, 44 * grab, 26), { ink: GREEN.core, sw: 3 }); }
    const f = sh < .5 ? { ...flameFeel('happy', t), ...jump(t, 16.25, 16.6, 2) } : flameFeel('scared', t);
    flame(W / 2, y, 26 * (1 - .25 * up), { ...f, rot: up * .5 * wob(t, 1), noShadow: up > .05, noAura: false, ...(grab > 0 ? { mouth: 'wail', aL: 1.2, aR: 1.2 } : {}), armL: grab > .3 ? null : (u, sw) => shield(u, sw, 2.9) });
    if (grab > .3) { push(); translate(lerp(W / 2 - 110, 250, easeOut(seg(t, 17.2, 17.8))), 1310 - 260 * 4 * seg(t, 17.2, 17.8) * (1 - seg(t, 17.2, 17.8))); rotate(t < 17.8 ? t * 9 : 160.2); scale(1, .75); shield(27, 1.3, 2.9); pop(); }
    camEnd();
  }
  function dark(t, lt, dur) {
    // universes blink out from the edges inwards; the last thing lit is Doom's eyes
    const d = seg(t, 19.3, 20.1); space(t, undefined, d);
    const C = ['#3E8FD0', '#D98B4A', '#8A63B0', '#D7C36A', '#B9505A', '#4FA79C', '#9BB85A', '#5B78C2']; let n = 0;
    for (let r = 0; r < 5; r++) for (let c = 0; c < 3; c++) { const i = n++, x = 200 + c * 340 + (r % 2 ? 40 : -40), y = 270 + r * 245, off = 18.95 + hash(i + 3) * 1.05, on = t < off, k = backOut(seg(lt, i * .02, .3 + i * .02));
      if (on) glow(x, y, 190 * k, C[i % 8], .7); const R = 88 * k * (on ? 1 + .04 * wob(t, 1, hash(i)) : Math.max(0, 1 - seg(t, off, off + .3)));
      boilSeed('uni' + i); if (R > 3) { paint(ellPts(x, y, R, R, 24, 2), { wash: on ? C[i % 8] : '#1A2028', ink: INK, sw: 1.8 }); if (on) { inkLine([[x - R * .18, y + R * .32], [x, y + R * (t > off - .4 ? .22 : .42)], [x + R * .18, y + R * .32]], 1.1, INK, 'ink', .5); paint(ellPts(x - R * .32, y - R * .05, R * .1, R * .16, 10), { wash: INK, ink: null }); paint(ellPts(x + R * .32, y - R * .05, R * .1, R * .16, 10), { wash: INK, ink: null }); } }
      if (!on) puff(x, y - 90 * seg(t, off, off + .7), 40 + 40 * seg(t, off, off + .7), .7 * (1 - seg(t, off + .05, off + .4)), i); }
    const e = backOut(seg(t, 20.3, 20.5)); if (e > .02) for (const s of [-1, 1]) { glow(W / 2 + s * 130, 800, 230 * e, GREEN.aura, 1); boilSeed('ey' + s); paint([[s * 45, 830], [s * 215, 760], [s * 205, 850], [s * 70, 868]].map(([a, b]) => [W / 2 + a, 815 + (b - 815) * e]), { wash: '#B9FFC9', ink: null }); }
  }
  function rebuild(t, lt, dur) {
    const his = seg(t, 24.42, 24.65), k = seg(t, 21.5, 23.95), [sx, sy] = shakeXY(t, t > 24.45 ? 30 * (1 - seg(t, 24.45, 24.95)) : 9 * k * (1 - seg(t, 23.7, 24)));
    space(t, ['#0D1430', '#123F3C', '#1A2A55'], 1 - seg(t, 20.95, 21.6)); camBegin(W / 2 + sx, 960 + sy, 1 + .1 * k + .1 * easeOut(his));
    battleworld(W / 2, 640, 330 * (1 + .12 * spring(t, 23.85, 6, 20)), Math.max(.02, k), t * .12);
    burst(W / 2, 640, seg(t, 23.8, 24.35), 560); burst(W / 2, 900, seg(t, 24.45, 25), 760);
    const ig = backOut(seg(t, 20.98, 21.3));
    doom(W / 2, lerp(1390, 1420, his), 38 * ig + 34 * backOut(his), { aL: lerp(1.15, .5, his) + .08 * wob(t, 3), aR: lerp(1.15, .5, his) - .08 * wob(t, 3), noShadow: true, wide: true, sq: spring(t, 24.45, 6, 18) * .12, heat: { h: 1.3 + .3 * his, aura: 1.7, sparks: 9, flick: 1.5 } });
    camEnd();
  }
  function marble(t) { boilSeed('hall'); paint(rectPts(-300, -300, W + 600, H + 600), { wash: '#23483F', ink: null }); for (let i = 0; i < 5; i++) { const x = -80 + i * 310; paint(rectPts(x - 62, -200, 124, 1700, 2), { wash: '#CFC8B8', ink: INK, sw: 1.8 }); for (const a of [-26, 14]) paint(rectPts(x + a, -200, 12, 1700), { wash: '#A9A294', ink: null }); } glow(W / 2, 620, 800, '#FFE9A8', .75); }
  function crowned(t, lt, dur) {
    // close on the white robe, then the camera drops back to show how big the chair is
    const out = ease(seg(t, 26.4, 27.05)); marble(t); camBegin(W / 2, lerp(1165, 830, out), lerp(2.05, .98, out));
    throne(W / 2, 1300, 41); const w = easeOut(seg(t, 25.5, 26.05));
    doom(W / 2, 1230, 33, { white: w > .15, noShadow: true, noLegs: true, aL: .15, aR: .15 + .5 * seg(t, 27.1, 27.4), sq: .03 * wob(t, .6) + spring(t, 25.6, 6, 18) * .08, heat: { h: 1.35, aura: 1.7, sparks: 8, flick: .7 } });
    if (w > 0 && w < 1) for (let i = 0; i < 12; i++) { const a = i / 12 * TAU, r = 60 + 330 * w; paint(starPts(W / 2 + Math.cos(a) * r, 1080 + Math.sin(a) * r, 26 * (1 - w), .3, 4), { wash: '#FFFBEA', ink: null }); }
    camEnd();
  }
  function sermon(t, lt, dur) {
    marble(t); camBegin(W / 2, 960, 1.02 + .05 * ease(lt / dur)); throne(W / 2, 1000, 27);
    doom(W / 2, 950, 21, { white: true, noShadow: true, noLegs: true, heat: { h: 1.3, aura: 1.4, sparks: 5 } });
    ground(1130, '#8E8878', '#5E5A50'); const talk = Math.sin(t * 22) > 0;
    reed(W / 2 - 215, 1240, 27, { mouth: talk ? 'open' : 'o', aL: 1 + .25 * wob(t, 1.5), aR: .9 + .3 * wob(t, 1.5, .4), sq: .05 * wob(t, 3), lookX: 1 });
    // the crowd bows in time
    for (let i = 0; i < 5; i++) { const b = Math.max(0, wob(t, 1, i * .04)); flame(120 + i * 215, 1400 + (i % 2) * 24, 15, { view: 'back', sq: .3 * b, heat: { h: .7, aura: .5, sparks: 0 }, aL: .2 + b, aR: .2 + b, seed: i }); }
    camEnd();
  }
  function lost(t, lt, dur) {
    // ready to fight; then the ground they stand on breaks into pieces and falls away
    const br = seg(t, 31.75, 31.95), f = easeIn(seg(t, 31.8, 32.95)), [sx, sy] = shakeXY(t, 26 * br * (1 - f));
    space(t, ['#2A1B45', '#5A2A4A', '#1A2A55']); camBegin(W / 2 + sx, 960 + sy, 1.04 + .05 * ease(lt / dur));
    if (br > 0) glow(W / 2, 1350, 720, GREEN.aura, br);
    const C = [[262, .1], [570, 0], [885, .2]], y0 = 1230;
    for (let i = 0; i < 7; i++) { boilSeed('slab' + i); const x = -40 + i * 193, dy = f * (500 + 700 * hash(i + 2)), r = f * (hash(i) * 2 - 1) * 1.6, w = 193, g = br * 8, c = Math.cos(r), s = Math.sin(r);
      paint([[-w / 2 + g, -4 + 12 * hash(i)], [w / 2 - g, -4 + 12 * hash(i + 1)], [w / 2 - g + 20 * br, 900], [-w / 2 + g - 14 * br, 900]].map(([a, b]) => [x + a * c - (b - 100) * s, y0 + 100 + dy + a * s + (b - 100) * c]), { wash: '#4B5D7A', ink: INK, sw: 1.8 }); }
    [steve, thor, tony].forEach((who, i) => { const [x, d] = C[i], fall = easeIn(seg(t, 31.95 + d * .5, 33)), inn = backOut(seg(lt, .06 + i * .12, .4 + i * .12)), scared = br > .3;
      const o = scared ? { ...flameFeel('scared', t), mouth: 'wail', aL: 1.2 + .2 * wob(t, 6), aR: 1.2 - .2 * wob(t, 6) } : { ...flameFeel('determined', t), aL: .3, aR: i === 1 ? .9 : .4, sq: .05 * wob(t, 2, i * .2) };
      who(x, y0 + 8 + fall * 900 + (1 - inn) * 500, i === 1 ? 31 : 26, { ...o, rot: fall * (i - 1.2) * .9, noShadow: scared }); });
    if (br > 0) for (let i = 0; i < 9; i++) { boilSeed('cr' + i); const a = i / 9 * TAU + .3, L = 900 * easeOut(br), pts = [0, .25, .5, .75, 1].map((q, j) => [W / 2 + Math.cos(a) * L * q + (j ? (hash(i * 5 + j) - .5) * 90 : 0), 620 + Math.sin(a) * L * q + (j ? (hash(i * 7 + j) - .5) * 90 : 0)]); const nx = -Math.sin(a), ny = Math.cos(a); paint([...pts.map(([p, q], j) => [p + nx * (11 - 2 * j), q + ny * (11 - 2 * j)]), ...pts.map(([p, q], j) => [p - nx * (11 - 2 * j), q - ny * (11 - 2 * j)]).reverse()], { wash: '#C8FFD6', ink: INK, sw: .8 }); }
    camEnd();
  }
  function tease(t, lt, dur) {
    // his world, his mask over it... and one small light falling towards it
    const k = seg(t, 34.7, 35.75), hit = seg(t, 35.75, 36.2), a = [1010, 180], b = [735, 1225], [sx, sy] = shakeXY(t, t > 35.75 ? 16 * (1 - hit) : 0);
    space(t); camBegin(W / 2 + sx, 960 + sy, 1.02 + .06 * ease(lt / dur));
    doom(W / 2, 1180, 66, { white: true, noShadow: true, noLegs: true, aL: .3, aR: .3, wide: t > 35.8, lookX: t > 34.9 ? lerp(1.6, .9, k) : wob(t, .35), sq: .03 * wob(t, .6), heat: { h: 1.2, aura: 1.6 } });
    battleworld(W / 2, 1440, 320, 1, t * .1);
    if (k > 0 && k < 1) { const q = easeIn(k) * .4 + k * .6, x = lerp(a[0], b[0], q), y = lerp(a[1], b[1], q); glow(x, y, 170, '#FFE9A8', 1); boilSeed('fall'); paint(ribbon([[x + 95, y - 330], [x + 40, y - 140], [x, y]], 4, 42), { wash: '#FFD36A', ink: null }); ship(x, y, 22, Math.atan2(b[1] - a[1], b[0] - a[0]), { fire: 0 }); }
    if (t > 35.75) { burst(b[0], b[1], hit, 260); puff(b[0] + 10, b[1] - 60 - 60 * hit, 42 + 16 * hit, 1, 1); puff(b[0] - 26, b[1] - 16, 34, 1, 2); }
    camEnd();
  }
  const cap = fn => (t, lt, dur) => { fn(t, lt, dur); captions(t, WORDS); };
  shots([[0, cap(wiped(hook, 0, 1))], [4.8, cap(wiped(collide, 1, 0))], [9.5, cap(waiting)], [11.72, cap(wiped(twoThings, 0, 1))], [16.15, cap(wiped(taken, 1, 0))], [18.62, cap(dark)], [20.95, cap(wiped(rebuild, 0, 1))], [25.2, cap(wiped(crowned, 1, 0))], [27.72, cap(wiped(sermon, 0, 1))], [29.68, cap(wiped(lost, 1, 0))], [32.95, cap(tease)]]);
})();
