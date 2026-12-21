// doom2.js: reel 2, "Tony Stark, twice". Vertical 1080×1920. Shot times follow the voiceover.
(() => {
  if (VIDEO !== 'doom2') return;
  const { P, INK, goatee, doom, thor, tony, hammer, space, ground, earth, battleworld, throne, ship, puff, burst, wiped, captions } = REEL;
  const WORDS = [['Doomsday', .28, .8], ['spoilers!', .85, 1.34], ['The', 1.87, 1.97], ['ending', 1.99, 2.34], ['gives|', 2.36, 2.54], ['you', 2.56, 2.66], ['Tony', 2.68, 2.98], ['Stark|', 3.01, 3.38], ['twice.', 3.41, 3.74],
    ['First,', 4.39, 4.8], ['Thor', 5.04, 5.4], ['asks', 5.45, 5.72], ['Doom|', 5.77, 6.1], ['if', 6.14, 6.2], ['he\'s', 6.22, 6.4], ['Tony.', 6.42, 6.62], ['Doom', 7.15, 7.45], ['says', 7.48, 7.72], ['he\'s|', 7.76, 7.94], ['killed', 7.96, 8.18], ['countless|', 8.21, 8.74], ['Tony', 8.78, 9], ['Starks.', 9.02, 9.35], ['Then', 9.92, 10.4], ['he', 10.81, 11.1], ['kills|', 11.13, 11.5], ['Thor.', 11.54, 11.74],
    ['Now,', 12.54, 12.85], ['remember', 13.07, 13.38], ['the', 13.4, 13.5], ['ship|', 13.52, 13.74], ['in', 13.76, 13.82], ['the', 13.84, 13.94], ['very|', 13.96, 14.3], ['first', 14.33, 14.58], ['scene?', 14.61, 14.78], ['Someone', 15.31, 15.6], ['screaming|', 15.63, 16.15], ['for', 16.2, 16.34], ['help?', 16.36, 16.52], ['It', 16.97, 17.15], ['crashes', 17.17, 17.65], ['on|', 17.7, 17.85], ['Doom\'s', 17.87, 18.2], ['brand', 18.23, 18.55], ['new|', 18.6, 18.78], ['world.', 18.8, 19],
    ['And', 19.49, 19.63], ['inside,', 19.65, 20.1], ['is', 20.34, 20.48], ['Tony', 20.51, 20.83], ['Stark!', 20.87, 21.2], ['Not', 21.73, 21.98], ['our', 22.01, 22.3], ['Tony.', 22.34, 22.54], ['Ours', 23.07, 23.44], ['died', 23.47, 23.77], ['in|', 23.8, 23.86], ['Endgame.', 23.88, 24.29], ['This', 24.77, 24.92], ['one|', 24.94, 25.15], ['got', 25.18, 25.4], ['away.', 25.42, 25.55],
    ['So', 26.18, 26.5], ['the', 26.62, 26.85], ['guy|', 26.87, 27.1], ['who', 27.15, 27.3], ['hunts|', 27.32, 27.57], ['Tony', 27.6, 27.86], ['Starks,', 27.88, 28.3], ['just', 28.58, 28.84], ['had', 28.86, 29], ['one|', 29.02, 29.4], ['land', 29.43, 29.7], ['in', 29.75, 29.81], ['his|', 29.83, 29.94], ['backyard.', 29.96, 30.4], ['My', 30.85, 31.07], ['theory?', 31.09, 31.3], ['He\'s', 31.74, 32], ['the', 32.03, 32.13], ['one|', 32.15, 32.45], ['thing', 32.48, 32.74], ['Doom|', 32.76, 33.02], ['didn\'t', 33.04, 33.27], ['plan', 33.29, 33.55], ['for.', 33.57, 33.69],
    ['But', 34.14, 34.36], ['why', 34.39, 34.7], ['do|', 34.75, 34.81], ['they', 34.83, 34.98], ['have', 35, 35.1], ['the|', 35.12, 35.22], ['same', 35.24, 35.42], ['face?', 35.44, 35.69], ['Tell', 36.3, 36.48], ['me', 36.5, 36.6], ['what|', 36.62, 36.68], ['you', 36.7, 36.76], ['think.', 36.78, 36.95]];
  const under = goatee;

  function twice(t, lt, dur) {
    const hit = seg(t, 3.38, 3.7), inT = backOut(seg(lt, 0, .3)), inD = backOut(seg(t, 1.75, 2.1)), [sx, sy] = shakeXY(t, t > 3.4 ? 22 * (1 - seg(t, 3.4, 3.9)) : 0);
    space(t, ['#1A1230', '#1A2A55', '#123F3C']); camBegin(W / 2 + sx, 960 + sy, 1.02 + .05 * ease(seg(t, 1.5, 3.3)) + .06 * easeOut(hit));
    burst(W / 2, 800, seg(t, 3.4, 3.95), 640); ground(1330);
    const slide = ease(seg(t, 1.65, 2.1)), shock = t > 3.45;
    tony(lerp(W / 2, 285, slide), 1335, lerp(56, 39, slide) * (.4 + .6 * inT), { ...flameFeel(shock ? 'surprised' : 'smug', t), aL: .3, aR: t < 1.5 ? 1 + .25 * wob(t, 3) : .3, lookX: slide > .5 ? 1.4 : 0, sq: .05 * wob(t, 2) + (shock ? spring(t, 3.45, 6, 18) * .12 : 0) });
    // Doom steps in; on "twice" the mask flips up, and it is the same face
    if (inD > .02) doom(790, 1335 + (1 - inD) * 900, 41, { eyes: 'smug', mouth: 'smirk', lookX: -1.3, lift: .8 * backOut(hit), under, aL: .2, aR: lerp(.2, 1.2, hit), sq: .04 * wob(t, 1) + spring(t, 3.4, 6, 18) * .1, heat: { h: 1.15, aura: 1.4 } });
    camEnd();
  }
  function bubble(x, y, r, k, tail, draw, s = 1) { if (k <= .02) return; boilSeed('bub' + x); push(); translate(x, y); scale(k); paint([[tail * r * .1, r * .6], [tail * r * .95, r * 1.45], [tail * r * .6, r * .5]], { wash: '#FFF9EA', ink: INK, sw: 2 }); paint(ellPts(0, 0, r * 1.15, r * .88, 28, 2), { wash: '#FFF9EA', ink: INK, sw: 2 }); paint(ellPts(0, 0, r * 1.08, r * .81, 28, 2), { wash: '#FFF9EA', ink: null }); draw(r); pop(); }
  function ask(t, lt, dur) {
    space(t, ['#2A1B45', '#3A2A5A', '#1A2A55']); camBegin(W / 2, 960, 1 + .06 * ease(lt / dur)); ground(1330, '#3A3558', '#6A5F8A');
    if (hash(Math.floor(t * 3)) > .72) { boilSeed('lt'); paint(ribbon([[200, -40], [260, 160], [190, 250], [280, 430]], 20, 3), { wash: '#DDF3FF', ink: null }); glow(230, 200, 400, '#BFE4FF', .7); }
    const talk = t > 5 && t < 6.6;
    thor(300, 1335, 40, { ...flameFeel('suspicious', t), lookX: 1.3, mouth: talk ? (Math.sin(t * 24) > 0 ? 'open' : 'o') : 'flat', aL: .2, aR: talk ? .9 + .1 * wob(t, 2) : .3, sq: .04 * wob(t, 2), emote: null });
    doom(800, 1335, 43, { lookX: -1.4, sq: .03 * wob(t, .7), rot: .05 * ease(seg(t, 6.45, 6.7)), wide: t > 6.45, heat: { h: 1.15, aura: 1.4 } });
    bubble(420, 480, 205, backOut(seg(t, 5.7, 6.05)), -.6, r => { tony(-50, 105, 13.5, { noShadow: true, noAura: true, heat: { h: 1, sparks: 0 } }); });
    if (t > 6.15) letter('?', 520, 490, 190, GREEN.edge, { pop: (t - 6.15) * 5, ink: false, rot: .1 + .04 * wob(t, 1.5) });
    camEnd();
  }
  function countless(t, lt, dur) {
    space(t, ['#10231F', '#143A30', '#0D1430']); camBegin(W / 2, 960, 1.02); let n = 0;
    // rows of Tonys, put out one after another
    for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) { const i = n++, x = 165 + c * 250, y = 520 + r * 250 - 40, inn = backOut(seg(lt, .05 + i * .025, .3 + i * .025)), off = 7.9 + (c + r * 4) * .105, k = seg(t, off, off + .16);
      if (k < 1) tony(x, y + (1 - inn) * 200, 14.5 * Math.max(.05, inn), { ...flameFeel(t > off - .35 ? 'scared' : 'happy', t), sq: k * .55, noLegs: true, seed: i, noShadow: true, heat: { h: 1 - .8 * k, aura: .6, sparks: 0 } });
      else { const q = seg(t, off + .1, off + .8); puff(x, y - 60 - 90 * q, 34 + 34 * q, 1 - q, i); boilSeed('ash' + i); paint(ellPts(x, y, 46, 11, 14), { wash: '#26352F', ink: INK, sw: 1.2 }); } }
    ground(1330, '#16332B'); const sw = t > 7.85 ? wob(t, 2.4) : 0;
    doom(W / 2, 1385, 30, { aL: t > 7.85 ? 1 + .3 * sw : .2, aR: t > 7.85 ? 1 - .3 * sw : .2, wide: t > 7.85, lookX: sw * 1.4, sq: .04 * wob(t, 1), heat: { h: 1.2, aura: 1.6 } });
    camEnd();
  }
  function thorFalls(t, lt, dur) {
    const ch = ease(seg(t, 10.0, 10.75)), fire = seg(t, 11.1, 11.22), end = seg(t, 11.45, 11.75), out = seg(t, 11.5, 11.8), [sx, sy] = shakeXY(t, t > 11.1 ? 28 * (1 - seg(t, 11.1, 11.7)) : 0);
    space(t, ['#2A1B45', '#3A2A5A', '#1A2A55'], .5 * out); camBegin(W / 2 + sx, 960 + sy, 1 + .07 * ch); ground(1330, '#3A3558', '#6A5F8A');
    const [jx, jy] = arcPt([285, 1335], [330, 1240], 90, ch);
    if (out < 1) thor(jx, jy, 40, { ...flameFeel(fire > 0 ? 'surprised' : 'furious', t), lookX: 1, aL: .4, aR: lerp(.3, 1.4, ch), rot: fire > 0 ? -.25 * fire : .12 * ch, sq: out * .6, noShadow: false, emote: null, noHammer: fire > .5, heat: { h: 1.3 * (1 - .8 * out), aura: 1.5 * (1 - out), hot: .5 } });
    doom(800, 1335, 43, { lookX: -1.4, aL: lerp(.2, 1, ch), aR: .2, wide: fire > 0, sq: spring(t, 11.1, 6, 18) * .08, heat: { h: 1.25 + .3 * ch, aura: 1.5 + .6 * ch, sparks: 9 } });
    const hx = 585, hy = 1115; if (ch > .1 && t < 11.1) { glow(hx, hy, 190 * ch, GREEN.aura, 1); boilSeed('ch'); paint(starPts(hx, hy, 62 * ch * (1 + .15 * wob(t, 8)), .5, 8, t * 5), { wash: GREEN.core, ink: null }); }
    if (fire > 0 && end < 1) { boilSeed('beam'); const x1 = lerp(hx, 60, fire); glow((hx + x1) / 2, hy, 420, GREEN.aura, 1 - end); [[125, GREEN.edge], [82, GREEN.mid], [38, '#F1FFE0']].forEach(([w, c]) => paint(ribbon([[hx + 30, hy], [(hx + x1) / 2, hy + jit(10)], [x1, hy + jit(14)]], w * .7 * (1 - end), w * 1.3 * (1 - end)), { wash: c, ink: null })); }
    if (out > 0) { const q = seg(t, 11.6, 12.4); for (let i = 0; i < 4; i++) puff(330 + (i - 1.5) * 75, 1240 - i % 2 * 70 - 150 * q, 58 + 40 * q, 1 - q * .7, i); }
    if (fire > .5) { const q = seg(t, 11.16, 11.7), [x, y] = arcPt([420, 1000], [480, 1290], 220, q); push(); translate(x, y); rotate(q < 1 ? q * 9.4 : 3.3); boilSeed('ham'); hammer(30, 1.3); pop(); }
    camEnd();
  }
  function firstScene(t, lt, dur) {
    // the ship runs from the red edge of a dying universe
    const cl = ease(seg(t, 14.95, 15.4)), [sx, sy] = shakeXY(t, 5 + 9 * cl); space(t + 40, ['#0D1430', '#3A1A3F', '#1A2A55']); camBegin(W / 2 + sx, 960 + sy, 1, .02 * wob(t, .4));
    boilSeed('inc'); const e = []; for (let i = 0; i <= 12; i++) e.push([-300 + 330 * ease(seg(lt, 0, 2.5)) + (i % 2 ? 120 : 0) + jit(24) + 60 * wob(t, .8, i * .2), -100 + i * 180]); paint([...e, [-700, 2100], [-700, -100]], { wash: '#C9303C', ink: null }); paint([...e.map(([a, b]) => [a - 110, b]), [-800, 2100], [-800, -100]], { wash: '#FF9A5A', ink: null }); glow(0, 900, 700, '#FF5A4A', .9);
    for (let i = 0; i < 16; i++) { boilSeed('sp' + i); const x = W + 200 - frac(t * (1 + hash(i)) + hash(i + 30)) * (W + 600), y = 100 + hash(i + 60) * 1400; paint(rectPts(x, y, 190 + 120 * hash(i), 5), { wash: '#DDEBFF', washOp: 170, ink: null }); }
    const go = backOut(seg(lt, .05, .65)); ship(lerp(-400, W / 2 - 40, go) + 20 * wob(t, .6) - 105 * cl, 800 + 36 * wob(t, .8), lerp(92, 178, cl), -.08 + .06 * wob(t, .9), { face: t > 14.9 || true });
    if (t > 15.6) sfx('HELP!', 640, 330, 210, '#FFE08A', t - 15.62, { life: 1.3, stroke: '#7A1420', ink: false });
    camEnd();
  }
  // Battleworld from the ground: patchwork hills
  function hills(y, gone = 0) { ['#8A63B0', '#D98B4A', '#3E8FD0', '#66B568', '#D7C36A', '#4FA79C'].forEach((c, i) => { boilSeed('hill' + i); const x = (i % 3) * 420 + (i > 2 ? 40 : -60), yy = y + (i > 2 ? 90 : 0); paint([[x - 330, yy + 1500], [x - 280, yy + 60], [x - 90, yy - 45 - 40 * hash(i)], [x + 130, yy - 20], [x + 300, yy + 70], [x + 340, yy + 1500]], { wash: c, ink: INK, sw: 1.8 }); inkLine([[x - 200, yy + 60], [x - 60, yy + 20], [x + 120, yy + 40]], 1.2, INK, 'dry', .5); }); }
  function sky(t) { boilSeed('sky'); paint(rectPts(-300, -300, W + 600, H + 600), { wash: '#245048', ink: null }); paint(ellPts(W / 2, 1100, 1100, 700, 26), { wash: '#3C7F62', washOp: 170, ink: null }); // Doom's face stands in the sky like a moon
    glow(790, 330, 330, GREEN.aura, .8); paint(ellPts(790, 330, 135, 135, 26), { wash: '#D5E3DA', ink: INK, sw: 1.8 }); for (const s of [-1, 1]) paint([[790 + s * 18, 325], [790 + s * 85, 290], [790 + s * 80, 345], [790 + s * 30, 352]], { wash: INK, ink: null }); paint(rectPts(748, 390, 84, 22), { wash: INK, ink: null }); }
  const wreck = (x, y, s, t, smoke = 1) => { boilSeed('crater'); paint(ellPts(x, y + s * .9, s * 4, s * .8, 26), { wash: '#2B2A2A', ink: INK, sw: 1.8 }); ship(x, y, s, .42, { fire: 0 }); for (let i = 0; i < 4 * smoke; i++) { const q = frac(t * .5 + i / 4); puff(x - s * 2 + s * wob(i + q, .3), y - s * 1.2 - q * s * 4.5, s * (.5 + q * .8), 1 - q, i); } };
  function crash(t, lt, dur) {
    const p = seg(t, 16.75, 17.17), hit = t >= 17.17, [sx, sy] = shakeXY(t, hit ? 46 * (1 - seg(t, 17.17, 18)) : 6);
    sky(t); camBegin(W / 2 + sx, 960 + sy, 1.03 + .1 * easeOut(seg(t, 17.17, 17.4)) - .1 * ease(seg(t, 17.7, 18.6))); hills(1150);
    if (!hit) { const x = lerp(-60, 540, p), y = lerp(80, 1130, p); boilSeed('trail'); paint(ribbon([[x - 380, y - 660], [x - 170, y - 300], [x, y]], 8, 130), { wash: '#FF9A4A', ink: null }); paint(ribbon([[x - 230, y - 400], [x - 100, y - 180], [x, y]], 4, 70), { wash: '#FFE08A', ink: null }); glow(x, y, 330, '#FFC766', 1); ship(x, y, 62, 1.05, { fire: 0, face: 1 }); }
    else { wreck(540, 1150, 74, t); burst(540, 1120, seg(t, 17.17, 17.8), 780); for (let i = 0; i < 10; i++) { const q = seg(t, 17.17, 18.3), a = -Math.PI * (.1 + .8 * hash(i)), v = 600 + 500 * hash(i + 4); boilSeed('deb' + i); if (q < 1) paint(rectPts(540 + Math.cos(a) * v * q, 1120 + Math.sin(a) * v * q * 1.5 + 1500 * q * q, 34, 34, 8), { wash: ['#D98B4A', '#8A63B0', '#B9C9BE'][i % 3], ink: INK, sw: 1.2 }); } }
    if (hit) flash(.85 * (1 - seg(t, 17.17, 17.32)), '#F4FFE0'); camEnd();
  }
  function reveal(t, lt, dur) {
    // close on the hull: the hatch rattles, blows open, and up he comes
    const open = seg(t, 20.3, 20.5), up = backOut(seg(t, 20.42, 20.8)), rat = t > 19.6 && t < 20.3 ? jit(7) : 0;
    sky(t); camBegin(W / 2, 960, 1 + .08 * ease(seg(t, 19.3, 21.4))); hills(1060);
    for (let i = 0; i < 3; i++) { const z = frac(t * .6 + i / 3); puff(150 + i * 370, 1080 - z * 360, 45 + 50 * z, .8 * (1 - z), i); }
    if (open > 0) { glow(W / 2, 1000, 620, '#8FE9FF', .8 * open); boilSeed('hole'); paint(ellPts(W / 2, 1150, 270, 62, 26), { wash: '#12201F', ink: INK, sw: 2 }); }
    if (up > .02) tony(W / 2, 1180 + (1 - up) * 640, 46, { ...flameFeel('starstruck', t, { eyes: t < 20.9 ? 'wide' : 'normal', mouth: t < 20.9 ? 'O' : 'grin', emote: null }), aL: .9 + .15 * wob(t, 2), aR: t > 20.85 ? 1.3 + .2 * wob(t, 3) : .9, noLegs: true, noShadow: true, lookX: t > 20.6 && t < 21 ? wob(t, 2.5) * 1.5 : 0, sq: spring(t, 20.5, 6, 18) * .1 });
    boilSeed('hull'); paint([[-300, 1330], [70, 1190], [260, 1160], [820, 1160], [1010, 1190], [1400, 1330], [1400, 2100], [-300, 2100]], { wash: '#D9DEDD', ink: INK, sw: 2.6 }); paint([[-300, 1440], [120, 1290], [960, 1290], [1400, 1440], [1400, 1500], [960, 1345], [120, 1345], [-300, 1500]], { wash: '#B23A3A', ink: INK, sw: 1.6 }); for (let i = 0; i < 6; i++) paint(ellPts(200 + i * 136, 1240, 13, 13, 12), { wash: '#8C9694', ink: INK, sw: 1 });
    const q = seg(t, 20.3, 20.9); push(); translate(W / 2 + rat + 760 * q, 1140 + rat - 900 * q + 500 * q * q); rotate(q * 5); boilSeed('lid'); paint(ellPts(0, 0, 285, 72, 28), { wash: '#E8B84A', ink: INK, sw: 2.4 }); paint(rectPts(-70, -30, 140, 30, 2), { wash: '#B23A3A', ink: INK, sw: 1.6 }); pop();
    camEnd();
  }
  function twoTonys(t, lt, dur) {
    // left: ours, gone (a quiet ghost with a halo). right: this one, sprinting off
    const g = seg(t, 23.4, 24.3), run = easeIn(seg(t, 24.9, 25.75));
    boilSeed('split'); paint(rectPts(-200, -200, 760, H + 400), { wash: '#1A2348', ink: null }); paint(rectPts(540, -200, 760, H + 400), { wash: '#2F6B55', ink: null });
    glow(280, 700, 460, '#BFD8FF', .55 + .2 * wob(t, .4)); glow(810, 800, 460, GREEN.aura, .5);
    ground(1330, '#24324F', '#53658F'); boilSeed('gr2'); paint([[540, 1330], [W + 100, 1335], [W + 100, H + 100], [540, H + 100]], { wash: '#66B568', ink: null });
    paint(ribbon([[555, -50], [530, 500], [552, 1000], [535, H + 50]], 16), { wash: '#FFF9EA', ink: INK, sw: 1.6 });
    const y = 1330 - 230 * ease(g) + 14 * wob(t, .5), a = backOut(seg(lt, .05, .4)), b = backOut(seg(lt, .3, .65));
    tony(280, y, 32 * a, { ...flameFeel(g > .1 ? 'relieved' : 'sad', t, { emote: null }), eyes: g > .1 ? 'closed' : 'normal', mouth: 'smile', noShadow: g > .1, aL: .2, aR: .2, heat: { h: .9, aura: .8, sparks: 3, hot: -1, flick: .5 } });
    if (g > .02) { const k = backOut(g * 2), hy = y - 32 * 13.6; glow(280, hy, 200 * k, '#FFE9A8', .9); boilSeed('halo'); paint(ellPts(280, hy, 125 * k, 32 * k, 28), { ink: '#FFD36A', sw: 6 }); for (const s of [-1, 1]) for (let f = 2; f >= 0; f--) { const L = (4.4 - f * .9) * 27 * k, an = -.75 + f * .42 + .12 * wob(t, 1), x0 = 280 + s * 142, y0 = y - 150 + f * 14; paint(ellPts(x0 + s * Math.cos(an) * L * .42, y0 + Math.sin(an) * L * .42, L * .55, 24 * k, 16, 0, s * an), { wash: '#EAF1FF', ink: INK, sw: 1.5 }); } }
    const st = run > 0 ? { ...flameFeel('playful', t, { emote: null }), walk: t * 3.4, view: 'side', smear: .7 * run, lean: -3 } : { ...flameFeel(t < 22.7 ? 'confused' : t < 24.8 ? 'sad' : 'mischief', t, { emote: null }), lookX: t < 24.6 ? -1.4 : 1.3 };
    tony(810 + 700 * run, 1335, 32 * b, { ...st, sq: .05 * wob(t, 2) }); if (run > .05) for (let i = 0; i < 3; i++) puff(760 + i * 60, 1310, 40 * (1 - run) + 20, 1 - run, i);
  }
  function backyard(t, lt, dur) {
    // Doom at ease on his throne; the wreck lands small and smoking behind him; he slowly turns
    const inc = seg(t, 28.85, 29.43), hit = t > 29.43, tn = ease(seg(t, 29.6, 29.95)), [sx, sy] = shakeXY(t, hit ? 24 * (1 - seg(t, 29.43, 29.95)) : 0);
    sky(t); camBegin(W / 2 + sx, 960 + sy, 1.03 + .04 * ease(lt / dur)); hills(900);
    if (inc > 0 && !hit) { const x = lerp(-80, 190, inc), y = lerp(60, 850, inc); glow(x, y, 220, '#FFC766', 1); boilSeed('tr2'); paint(ribbon([[x - 130, y - 390], [x - 60, y - 190], [x, y]], 4, 60), { wash: '#FF9A4A', ink: null }); ship(x, y, 28, 1.2, { fire: 0 }); }
    if (hit) { wreck(190, 860, 34, t); burst(190, 840, seg(t, 29.43, 29.95), 330); }
    throne(660, 1370, 31);
    if (t > 29.95) tony(345, 905, 9.5, { ...flameFeel('nervous', t, { emote: null }), aR: 1 + .3 * wob(t, 3), noShadow: true, ...jump(t, 29.95, 30.25, 2) });
    const drum = wob(t, 2);
    doom(660, 1310, 25, { white: true, noShadow: true, noLegs: true, aL: .25 + .1 * Math.max(0, drum), aR: .3, lookX: hit ? lerp(0, -1.8, tn) : wob(t, .4) * .6, wide: hit, rot: -.1 * tn, sq: hit ? spring(t, 29.43, 6, 18) * .15 : .03 * wob(t, .7), heat: { h: 1.25 + .25 * tn, aura: 1.5, flick: hit ? 1.8 : .7 } });
    if (hit) sfx('!', 660, 560, 230, '#FFE08A', t - 29.7, { life: 1.1, stroke: INK, ink: false });
    camEnd();
  }
  function plan(t, lt, dur) {
    // Doom's plan: three neat ticks. Then somebody comes through the paper
    const rip = seg(t, 32.45, 32.7), [sx, sy] = shakeXY(t, t > 32.45 ? 24 * (1 - seg(t, 32.45, 33)) : 0);
    space(t, ['#123F3C', '#1A2A55', '#14443A']); camBegin(W / 2 + sx, 960 + sy, 1.02 + .05 * ease(lt / dur)); boilSeed('paper');
    paint(rectPts(110, 190, 860, 860, 5), { wash: '#27508C', ink: INK, sw: 2.4 }); for (let i = 1; i < 8; i++) { inkLine([[110 + i * 107, 200], [110 + i * 107, 1040]], .5, '#7FA6DA', 'inkfine', 0); inkLine([[120, 190 + i * 107], [960, 190 + i * 107]], .5, '#7FA6DA', 'inkfine', 0); }
    for (let i = 0; i < 3; i++) { const y = 345 + i * 270, k = backOut(seg(t, 30.95 + i * .22, 31.2 + i * .22)); boilSeed('ic' + i);
      if (i === 0) { paint(heartPts(300, y, 78), { wash: GREEN.mid, ink: '#EAF1FF', sw: 2 }); } else if (i === 1) { push(); translate(0, 0); battleworld(300, y, 88, 1, .3); pop(); } else paint([[205, y + 60], [195, y - 50], [250, y], [300, y - 75], [350, y], [405, y - 50], [395, y + 60]], { wash: '#E8B84A', ink: '#EAF1FF', sw: 2 });
      paint(rectPts(700, y - 65, 130, 130, 3), { ink: '#EAF1FF', sw: 2.4 }); if (k > .05) paint(ribbon([[715, y - 5], [755, y + 48 * k], [765 + 95 * k, y + 40 - 145 * k]], 26, 18), { wash: '#8CFF7A', ink: null }); }
    if (rip > 0) { const k = backOut(rip), R = 340 * k; boilSeed('rip'); const e = []; for (let i = 0; i < 22; i++) { const a = i / 22 * TAU, r = R * (i % 2 ? 1.12 : .82 + .1 * hash(i)); e.push([540 + Math.cos(a) * r, 640 + Math.sin(a) * r]); } paint(e, { wash: '#FFF9EA', ink: INK, sw: 2 }); paint(e.map(([a, b]) => [540 + (a - 540) * .86, 640 + (b - 640) * .86]), { wash: '#0D1E22', ink: null });
      tony(540, 640 + 210 + 60 * (1 - k), 31 * k, { ...flameFeel('excited', t, { emote: null, eyes: 'normal', mouth: 'grin' }), aL: 1.25 + .15 * wob(t, 3), aR: 1.25 - .15 * wob(t, 3), noShadow: true, sq: spring(t, 32.5, 6, 18) * .16 });
      for (let i = 0; i < 9; i++) { const q = seg(t, 32.45, 33.7), a = i / 9 * TAU, v = 700 + 400 * hash(i); boilSeed('sc' + i); if (q < 1) paint([[0, -28], [30, 6], [-20, 26]].map(([p, r]) => [540 + Math.cos(a) * v * easeOut(q) + p, 640 + Math.sin(a) * v * easeOut(q) + 700 * q * q + r]), { wash: '#27508C', ink: INK, sw: 1 }); } }
    ground(1330); const sh = t > 32.5;
    doom(sh ? 210 : 230, 1420, 27, { white: true, lookX: 1, wide: sh, aL: sh ? 1.2 : .2, aR: sh ? 1.2 : 1 + .1 * wob(t, 2), sq: sh ? spring(t, 32.5, 5, 16) * .25 : .03 * wob(t, 1), rot: sh ? -.14 : 0, heat: { h: sh ? 1.7 : 1.2, flick: sh ? 2 : .8, aura: 1.4 } });
    camEnd();
  }
  function sameFace(t, lt, dur) {
    const l = backOut(seg(lt, 0, .35)), r = backOut(seg(lt, .12, .47)), m = backOut(seg(t, 35.2, 35.5)), look = t > 36.2 ? 0 : 1.4, nod = t > 36.25 ? spring(t, 36.3, 5, 16) * .1 : 0;
    boilSeed('sp2'); paint(rectPts(-200, -200, 742, H + 400), { wash: '#7A2A34', ink: null }); paint(rectPts(540, -200, 760, H + 400), { wash: '#174A36', ink: null }); glow(270, 850, 520, '#FFB36A', .55); glow(810, 850, 520, GREEN.aura, .55);
    ground(1330, '#2B2230', '#6A5F8A');
    tony(275 - (1 - l) * 600, 1335, 43, { ...flameFeel(t > 36.2 ? 'happy' : 'suspicious', t, { emote: null, eyes: m > .5 && t < 36.2 ? 'wide' : 'normal', mouth: t > 36.2 ? 'grin' : 'flat' }), lookX: look, aL: .25, aR: t > 36.2 ? 1.1 + .2 * wob(t, 2.5) : .25, sq: .04 * wob(t, 1) + nod });
    doom(808 + (1 - r) * 600, 1335, 42, { eyes: t < 36.2 ? 'wide' : 'normal', mouth: t > 36.2 ? 'smirk' : 'flat', lift: .8 * m, under, lookX: -look, aL: .25, aR: t > 36.2 ? .9 + .15 * wob(t, 2.5) : .25, sq: .04 * wob(t, 1, .5) + nod, heat: { h: 1.1, aura: 1.3 } });
    boilSeed('div'); paint(ribbon([[560, -60], [520, 460], [562, 900], [526, 1400], [550, H + 60]], 18), { wash: '#FFF9EA', ink: INK, sw: 1.8 });
    if (t > 34.35) letter('?', W / 2, 400, 330, '#8CFF7A', { pop: (t - 34.38) * 4, ink: false, stroke: '#07140F', rot: .08 * wob(t, .8), screen: true });
    if (t > 36.4) { const k = backOut(seg(t, 36.4, 36.7)); boilSeed('cb'); push(); translate(W / 2, 1290 + 10 * wob(t, 1.5)); scale(k); paint([[-40, 60], [10, 125], [50, 60]], { wash: '#FFF9EA', ink: INK, sw: 2 }); paint(rrPts(-180, -75, 360, 150, 60), { wash: '#FFF9EA', ink: INK, sw: 2.4 }); for (let i = 0; i < 3; i++) paint(ellPts(-85 + i * 85, -14 * Math.max(0, wob(t, 1.6, -i * .15)), 20, 20, 14), { wash: GREEN.edge, ink: null }); pop(); }
  }
  const cap = fn => (t, lt, dur) => { fn(t, lt, dur); captions(t, WORDS); };
  shots([[0, cap(wiped(twice, 0, 1))], [4.15, cap(wiped(ask, 1, 0))], [6.95, cap(countless)], [9.6, cap(wiped(thorFalls, 0, 1))], [12.25, cap(wiped(firstScene, 1, 0))], [16.75, cap(crash)], [19.3, cap(wiped(reveal, 0, 1))], [21.5, cap(wiped(twoTonys, 1, 1))], [25.95, cap(wiped(backyard, 1, 0))], [30.7, cap(wiped(plan, 0, 1))], [33.95, cap(wiped(sameFace, 1, 0))]]);
})();
