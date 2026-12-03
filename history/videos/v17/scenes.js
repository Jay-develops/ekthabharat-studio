// @common2
// ---------------- video 17 - Baji Prabhu Deshpande, Pavan Khind (1660) ----------------
// Hero-first: Baji is the biggest, brightest figure in almost every scene; the enemy stays small and faceless.
Object.assign(PAL, { khind: ['#ffe9b0', '#e2793a', '#3a0f0a'], storm: ['#c4d0ee', '#44558e', '#090c20'], gold: ['#fff2c4', '#f0a63c', '#4a1c08'], rise: ['#ffe8c6', '#f29a5c', '#40162e'] });
const BAJI = { hat: 'pagdi', moustache: true, cloth: '#ff8a1e' };
const SHIV = { hat: 'pagdi', beard: true, cloth: '#f2c230' };
// the pass: two rock walls with a gap in the middle
function khind(gap = 320, cx = 540, top = 180, gy = 1240) {
  ctx.save(); ctx.fillStyle = INK;
  for (const d of [-1, 1]) {
    const e = cx + d * gap / 2;
    ctx.beginPath(); ctx.moveTo(cx + d * 700, gy + 300); ctx.lineTo(cx + d * 700, top - 60); ctx.lineTo(e + d * 210, top); ctx.lineTo(e + d * 120, top + 250);
    ctx.lineTo(e + d * 150, top + 470); ctx.lineTo(e + d * 50, top + 700); ctx.lineTo(e + d * 70, top + 880); ctx.lineTo(e, gy); ctx.lineTo(e - d * 20, gy + 300); ctx.fill();
  }
  ctx.strokeStyle = 'rgba(255,200,140,0.10)'; ctx.lineWidth = 3;
  for (const d of [-1, 1]) for (let i = 0; i < 6; i++) { const x = cx + d * (gap / 2 + 150 + i * 60); ctx.beginPath(); ctx.moveTo(x, top + 120 + i * 30); ctx.lineTo(x - d * 40, gy - 120); ctx.stroke(); }
  ctx.restore();
}
// Baji with a sword in each hand. swing -1..1 moves the two blades against each other
function baji(x, y, s, t, o = {}) {
  const k = 0.5 + 0.5 * (o.swing == null ? Math.sin(t * 7) : o.swing);
  const p = { ...BAJI, face: o.face || 1, fa: [lerp(1.25, 2.9, k), 0.15], sh: [lerp(2.75, 1.1, k), 0.2], wpn: 'sword', lean: o.lean == null ? 0.07 : o.lean, eye2: 1, ph: 1, still: o.still, ...(o.extra || {}) };
  actor(x, y, s, t, p);
  if (o.one) return p;
  const yy = y - (p.still ? 0 : Math.sin(t * 2.3 + 1) * 1.6 * s);
  inFrame(x, yy, s, { ...p, lean: p.lean + (p.still ? 0 : Math.sin(t * 1.1 + 1) * 0.012) }, (oo) => {
    const [hx, hy, a] = backHandLocal(p, oo), dx = Math.sin(a), dy = Math.cos(a);
    ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(hx + dx * 120, hy + dy * 120); ctx.stroke();
    ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(hx + dy * 16, hy - dx * 16); ctx.lineTo(hx - dy * 16, hy + dx * 16); ctx.stroke();
  });
  return p;
}
// a wave of faceless attackers running in from one side
function wave(t, x0, x1, y, n, s, face, seed = 0) {
  for (let i = 0; i < n; i++) { const x = lerp(x0, x1, i / Math.max(1, n - 1));
    actor(x, y + (i % 2) * 14, s, t, { hat: 'helmet', face, walk: t * 9 + i + seed, wpn: i % 2 ? 'sword' : 'spear', fa: i % 2 ? [2.5, 0.3] : [1.5, -0.2], spearA: -1.4, lean: 0.2, ph: i + seed, shadow: false }); }
}
function slash(x, y, r, a0, k, col = '255,236,190') { if (k <= 0 || k >= 1) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(${col},${0.9 * (1 - k)})`; ctx.lineWidth = 14 * (1 - k) + 2; ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(x, y, r, a0 + k * 0.6, a0 + 1.5 + k * 0.9); ctx.stroke(); ctx.restore(); }

// ---------- HOOK: one man in the gap ----------
S.hook_khind = (t) => {
  const c1 = cue(1)[0], c2 = cue(2)[0], near = prog(t, 0, c1);
  cam(t, { z: lerp(1.0, 1.22, ss(prog(t, 0, D))), fx: 540, fy: 1000, shake: 2 + hit(t, c1, 0.6, 16) });
  bg(PAL.khind, noise1(t * 3), 540, 760); rays(540, 760, t, 0.1); sun(540, 760, 190, 0.95);
  // the army pours toward the gap, seen through it
  for (let r = 0; r < 3; r++) for (let i = 0; i < 7; i++) actor(300 + i * 80 + r * 30, lerp(1020, 1090, near) + r * 26, 0.34 + r * 0.05, t, { hat: 'helmet', face: 1, walk: t * 8 + i + r, wpn: 'spear', fa: [0.5, -1.3], spearA: -0.05, ph: i, shadow: false, still: true });
  dust(t, 0.35, 5, 950, 1150);
  khind(330); ground(1240);
  for (const [x, f, ph] of [[150, 1, 0], [930, -1, 2]]) actor(x, 1300, 0.9, t, { hat: 'pagdi', face: f, ...POSE.guard, wpn: 'sword', ph });
  baji(540, 1330, lerp(1.55, 1.9, ss(prog(t, c1 - 0.3, c1 + 0.6))), t, { swing: lerp(-1, 1, pulse(t, 0.45)), lean: 0.02 });
  embers(t, 30, 171, 0.7);
  slam('300 बनाम हज़ारों', 250, t, 0.1, 100, { until: c1 });
  slam('“यहाँ से कोई नहीं गुज़रेगा”', 250, t, at(2, 0.55), 70, { maxW: 980 });
  chip('घोड़खिंड  ·  13 जुलाई 1660', 540, 400, 42, prog(t, 0.5, 1.0) * (1 - prog(t, c1 - 0.3, c1)));
};

// ---------- TITLE ----------
S.title = (t) => {
  cam(t, { z: lerp(1.12, 1, easeOut(prog(t, 0, 1.2))), shake: hit(t, 0, 0.6, 14) });
  bg(PAL.fire, noise1(t * 3), 540, 880); rays(540, 880, t, 0.1); sun(540, 880, 200, 0.95);
  khind(420, 540, 520); ground(1240);
  baji(540, 1250, 1.7, t, { swing: 0.2 + 0.3 * Math.sin(t * 2), lean: 0 });
  title2(t, 'बाजी प्रभु देशपांडे', 'पावनखिंड  ·  1660', { y: 220, size: 100 });
  embers(t, 24, 172, 0.6);
};

// ---------- PANHALA: the siege and the night escape ----------
S.panhala = (t) => {
  const c1 = cue(1)[0], c2 = cue(2)[0], night = prog(t, c1 - 0.4, c1 + 0.3), chase = prog(t, c2 - 0.2, c2 + 0.4);
  cam(t, { z: lerp(1, 1.1, prog(t, 0, D)), shake: chase > 0 ? 4 : 0 });
  bg(mixPal(PAL.dusk2, PAL.storm, night), noise1(t * 3), 540, 600);
  if (chase < 1) { cliffFort(540, 1180, 0.62, t); ground(1180); }
  if (night < 1) { ctx.save(); ctx.globalAlpha = 1 - night;
    for (const x of [120, 330, 760, 960]) tent(x, 1250, 1.1, 0.5);
    for (let i = 0; i < 9; i++) actor(60 + i * 122, 1290, 0.5, t, { hat: 'helmet', wpn: 'spear', ...POSE.spearUp, spearA: -0.05, ph: i, shadow: false });
    fireRow(100, 1000, 1310, t, 0.5, 7, 0.8); ctx.restore();
    slam('1660  ·  पन्हाला', 230, t, 0.15, 96, { until: c1 }); chip('बीजापुर की सेना का घेरा', 540, 360, 44, prog(t, at(0, 0.5), at(0, 0.65)) * (1 - night)); }
  if (night > 0 && chase < 1) { ctx.save(); ctx.globalAlpha = night * (1 - chase);
    const go = prog(t, c1, c2);
    rider(lerp(250, 760, go), 1260, 0.95, t, { ...SHIV, hat: 'pagdi', wpn: 'sword', fa: [1.2, -0.3] });
    for (let i = 0; i < 5; i++) actor(lerp(120, 640, go) - i * 95, 1300, 0.62, t, { hat: 'pagdi', walk: t * 8 + i, wpn: 'sword', lean: 0.15, ph: i, shadow: false });
    ctx.restore(); chip('छह सौ साथी  ·  आधी रात', 540, 240, 46, prog(t, at(1, 0.45), at(1, 0.6)) * (1 - chase)); }
  if (chase > 0) { ctx.save(); ctx.globalAlpha = chase; hills(980, 240, 1701, 0.5); ground(1240);
    for (let r = 0; r < 3; r++) for (let i = 0; i < 6; i++) rider(-250 + i * 230 + (t - c2) * 170 + r * 90, 1180 + r * 55, 0.5 + r * 0.14, t * 1.5, { hat: 'helmet', wpn: 'spear', fa: [1.9, -0.5], spearA: -1.3, ph: i + r });
    dust(t, 0.4, 9); ctx.restore();
    mapCard(t, chase, [[250, 420, 'पन्हाला', 0, -24], [820, 520, 'विशालगढ़', 0, 46]], prog(t, c2 + 0.2, D - 0.3), { x: 140, y: 290, w: 800, h: 330 }); }
  if (night > 0) { rain(t, 0.55 * night); if (noise1(t * 9) > 0.86) flash(0.25 * night, '200,215,255'); grade('night', t, 0.35 * night); }
};

// ---------- THE VOW ----------
S.vow = (t) => {
  const c1 = cue(1)[0], c2 = cue(2)[0], turn = prog(t, c1 - 0.2, c1 + 0.5), leave = prog(t, at(1, 0.55), c2 + 1.5);
  cam(t, { z: lerp(1, 1.16, ss(prog(t, 0, D))), fx: 540, fy: 1040 });
  bg(mixPal(PAL.storm, PAL.rise, prog(t, 0, D)), noise1(t * 2), 540, 760); sun(540, 780, 150, 0.5 + 0.4 * prog(t, 0, D));
  hills(1000, 180, 1711, 0.4); khind(300); ground(1240);
  rain(t, 0.3 * (1 - prog(t, 0, c1)));
  // Shivaji Maharaj rides on through the gap, growing smaller
  if (leave < 1) { ctx.save(); ctx.globalAlpha = 1 - prog(t, c2 + 0.8, c2 + 1.5);
    rider(lerp(700, 560, leave), lerp(1260, 1120, leave), lerp(0.95, 0.42, leave), t * (leave > 0 ? 1 : 0.15), { ...SHIV, hat: 'pagdi', wpn: null, fa: [0.9, -0.6], still: leave <= 0 }); ctx.restore(); }
  // Baji plants himself in the mouth of the pass
  const bp = { ...BAJI, ...poseMix(POSE.idle, POSE.fist, prog(t, c2 + 0.2, c2 + 0.9)), wpn: 'sword', face: turn < 0.5 ? 1 : -1, eye2: 1, ph: 1 };
  actor(lerp(330, 430, turn), 1310, lerp(1.25, 1.6, ss(prog(t, c1, D))), t, bp);
  for (let i = 0; i < 4; i++) actor(70 + i * 70, 1330 + (i % 2) * 14, 0.72, t, { hat: 'pagdi', wpn: i % 2 ? 'sword' : 'spear', ...POSE.spearUp, spearA: -0.05, ph: i + 3 });
  chip('घोड़खिंड', 540, 230, 54, prog(t, 0.2, 0.7) * (1 - prog(t, c1 - 0.3, c1)));
  quoteCard('“ये घाटी मेरी ज़िम्मेदारी”', 300, prog(t, at(1, 0.6), at(1, 0.75)) * (1 - prog(t, c2 - 0.2, c2 + 0.1)), 62);
  legendTag(t, prog(t, c2, c2 + 0.4));
  quoteCard('“पहुँचते ही तोप दाग़ दीजिएगा”', 300, prog(t, at(2, 0.3), at(2, 0.45)), 58);
};

// ---------- THE STAND ----------
S.stand = (t) => {
  const c1 = cue(1)[0], c2 = cue(2)[0], tired = prog(t, c1, c2 + 1), hush = prog(t, c2 - 0.2, c2 + 0.6);
  cam(t, { z: lerp(1.05, 1.3, ss(prog(t, 0, D))), fx: 540, fy: 1020, shake: (1 - hush) * (6 + hit(t, 0.3, 0.6, 16)) });
  bg(mixPal(PAL.battle, PAL.dusk2, tired), noise1(t * 3), 540, 760); sun(540, 760, 180, 0.9 - 0.3 * tired);
  khind(620); dust(t, 0.4 * (1 - hush), 8); ground(1240);
  for (let i = 0; i < 4; i++) fallen(190 + i * 220, 1250 + (i % 2) * 20, 0.55, i % 2 ? 1 : -1, i);
  // waves from both mouths of the pass
  const w = (t * 0.45) % 1;
  if (hush < 1) { ctx.save(); ctx.globalAlpha = 1 - hush;
    ctx.globalAlpha = (1 - hush) * Math.min(1, Math.sin(Math.PI * w) * 3);
    wave(t, lerp(900, 700, w), lerp(1140, 940, w), 1290, 4, 0.8, -1, 0);
    wave(t, lerp(180, 380, w), lerp(20, 220, w), 1300, 3, 0.8, 1, 4);
    ctx.restore(); }
  const sw = Math.sin(t * lerp(9, 3, tired));
  baji(540, 1330, 1.75, t, { swing: sw, lean: lerp(0.08, -0.03, hush), face: Math.sin(t * 1.3) > -0.2 ? 1 : -1 });
  if (hush < 1) { for (let k = 0; k < 3; k++) { const ph = (t * 1.6 + k / 3) % 1; slash(540 + (k % 2 ? 150 : -150), 930, 150 + k * 20, k % 2 ? 2.4 : -0.6, ph); }
    sparks(700, 950, t, 0.5); sparks(390, 980, t, at(0, 0.6), 14, 3); sparks(690, 930, t, c1 + 0.4, 14, 5); }
  // wounds: red marks on him as the fight wears on
  if (tired > 0) { ctx.save(); ctx.strokeStyle = `rgba(210,30,22,${0.9 * Math.min(1, tired * 2)})`; ctx.lineWidth = 6; ctx.lineCap = 'round';
    for (const [a, b, c, d] of [[520, 900, 560, 925], [566, 968, 532, 990], [512, 1040, 548, 1052]].slice(0, 1 + Math.floor(tired * 2.9))) { ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(c, d); ctx.stroke(); } ctx.restore(); }
  embers(t, 30, 173, 0.6);
  slam('300  बनाम  हज़ारों', 230, t, 0.15, 96, { until: at(0, 0.5) });
  stamp('एक क़दम पीछे नहीं', 540, 300, t, at(1, 0.6), { size: 68 });
  if (hush > 0) { overlay(() => { for (let k = 0; k < 3; k++) { const p = (t * 0.8 + k / 3) % 1; ctx.save(); ctx.globalAlpha = hush * (1 - p) * 0.7; ctx.strokeStyle = '#ffe7b0'; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(900, 420, 40 + p * 130, 2.2, 4.1); ctx.stroke(); ctx.restore(); } }); chip('तोप की आवाज़…?', 620, 420, 46, hush); }
  grade('blood', t, 0.2 + 0.15 * tired);
};

// ---------- THE CANNON ----------
S.cannon = (t) => {
  const c0 = cue(0)[0], fire = at(0, 0.62), c1 = cue(1)[0], rest = prog(t, at(1, 0.55), at(1, 0.9));
  const far = t < c1 - 0.2;
  cam(t, { z: far ? lerp(1, 1.1, prog(t, 0, c1)) + bump(t, fire, 0.5, 0.08) : lerp(1.1, 1.28, ss(prog(t, c1, D))), fx: 540, fy: 1020, shake: hit(t, fire, 0.8, 26) });
  if (far) {
    bg(PAL.rise, 0, 540, 700); rays(540, 700, t, 0.07); sun(540, 700, 130, 0.8);
    hills(1010, 200, 1721, 0.4); cliffFort(600, 1200, 0.72, t); ground(1200);
    cannon(575, 556, 0.8, -1, t > fire ? 1 - prog(t, fire, fire + 0.3) : 0);
    boom(400, 470, t, fire, 0.7, 4); muzzle(450, 480, t, fire, -1, 1.6);
    bhagwa(740, 556, 190, t);
    if (t > fire) flash(0.7 * (1 - prog(t, fire, fire + 0.5)));
    chip('विशालगढ़', 600, 1280, 46, prog(t, 0.2, 0.7));
    slam('धड़ाम!', 250, t, fire, 150, { until: c1 - 0.1 });
  } else {
    bg(mixPal(PAL.rise, PAL.gold, rest), 0, 540, 760); rays(540, 760, t, 0.08 + 0.08 * rest); sun(540, 760, 170 + 60 * rest, 0.9);
    khind(340); ground(1240);
    for (let i = 0; i < 3; i++) fallen(160 + i * 330, 1255, 0.55, i % 2 ? 1 : -1, i + 2);
    // he hears it, smiles, lowers his swords and sinks to one knee
    const p = { ...BAJI, ...poseMix(POSE.raise, POSE.mourn, rest), wpn: 'sword', lean: lerp(-0.04, 0.2, rest), eye2: 1 - rest, ph: 1, seated: rest > 0.6 };
    actor(540, lerp(1330, 1300, rest), 1.7, t * (1 - rest * 0.8), p);
    glow(540, 880, 320 + 120 * rest, '255,224,150', 0.25 + 0.35 * rest);
    embers(t, 40, 174, 0.5 + 0.4 * rest, [200, 500, 680, 800]);
    chip('महाराज सुरक्षित', 540, 240, 52, prog(t, c1 + 0.1, c1 + 0.6) * (1 - prog(t, at(1, 0.4), at(1, 0.5))), { color: '#b8ffa8' });
    legendTag(t, prog(t, at(1, 0.3), at(1, 0.4)) * (1 - rest));
  }
};

// ---------- LEGACY ----------
S.legacy = (t) => {
  const c1 = cue(1)[0], what = prog(t, c1 - 0.2, c1 + 0.5);
  cam(t, { z: lerp(1, 1.1, prog(t, 0, D)), fy: 1000 });
  bg(PAL.gold, 0, 540, 720); rays(540, 720, t, 0.1); sun(540, 720, 210, 0.95);
  hills(1040, 160, 1731, 0.35); khind(360); ground(1240);
  bhagwa(540, 1240, 520, t);
  // his two swords crossed in the ground
  ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 10; ctx.lineCap = 'round';
  for (const d of [-1, 1]) { ctx.beginPath(); ctx.moveTo(540 + d * 110, 1010); ctx.lineTo(540 - d * 60, 1250); ctx.stroke(); ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(540 + d * 60, 1040); ctx.lineTo(540 + d * 120, 1065); ctx.stroke(); ctx.lineWidth = 10; }
  ctx.restore();
  actor(250, 1290, 1.15, t, { ...SHIV, ...POSE.pray, face: 1, ph: 2 });
  slam('पावनखिंड', 230, t, at(0, 0.6), 130, { until: c1 - 0.1 });
  chip('पवित्र घाटी', 540, 380, 50, prog(t, at(0, 0.85), at(0, 0.95)) * (1 - what));
  quoteCard('वो घाटी टूटती… तो स्वराज की कहानी वहीं ख़त्म', 300, what, 54);
  embers(t, 24, 175, 0.5);
};

S.end = (t) => endCard(t, 'जय बाजी प्रभु!', { send: 'ये कहानी एक दोस्त को भेजिए' });
