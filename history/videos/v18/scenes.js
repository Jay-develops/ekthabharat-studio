// @common2
// ---------------- video 18 - Banda Singh Bahadur, Sirhind (1710) ----------------
// Hero-first: Banda Singh is the biggest, brightest figure; Guru Gobind Singh Ji is shown only as light, never as a figure.
Object.assign(PAL, { punjab: ['#fff0c0', '#eaa63a', '#4a2408'], river: ['#d8f0e8', '#3f9a8c', '#0a2a2c'], steel: ['#dfe8ff', '#4a63b8', '#0a1030'], gold: ['#fff2c4', '#f0a63c', '#4a1c08'] });
const BLUE = '#1f4fb0';
const BANDA = { hat: 'turban', beard: true, cloth: BLUE };
const SADHU = { hat: 'none', hat2: 'bun', beard: true, cloth: '#ff8a1e' };
function nishan(x, y, h, t) { bhagwa(x, y, h, t, '#f5b400'); }
function banda(x, y, s, t, o = {}) { actor(x, y, s, t, { ...BANDA, wpn: 'sword', eye2: 1, ph: 1, ...o }); }
function cityWall(y, a = 1) {   // Sirhind on the horizon: wall, gate and domes
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = INK; ctx.fillRect(-40, y - 150, W + 80, 190);
  for (let x = -20; x < W; x += 64) ctx.fillRect(x, y - 180, 36, 34);
  for (const [x, r] of [[250, 70], [540, 110], [830, 70]]) { ctx.beginPath(); ctx.arc(x, y - 190, r, Math.PI, 0); ctx.fill(); ctx.fillRect(x - 4, y - 190 - r - 46, 8, 50); }
  ctx.fillStyle = 'rgba(255,190,110,0.5)'; ctx.beginPath(); ctx.moveTo(490, y + 40); ctx.lineTo(490, y - 70); ctx.quadraticCurveTo(540, y - 130, 590, y - 70); ctx.lineTo(590, y + 40); ctx.fill();
  ctx.restore();
}
function brickWall(x, y, w, rows, k) {   // a wall rising brick by brick (k 0..1)
  const bh = 44, n = Math.round(rows * 6 * k);
  ctx.save();
  for (let i = 0; i < n; i++) { const r = Math.floor(i / 6), c = i % 6, bw = w / 6; ctx.fillStyle = r % 2 ? '#3a1a0c' : '#4a2210'; ctx.fillRect(x - w / 2 + c * bw + (r % 2 ? bw / 2 : 0) - (r % 2 ? bw / 2 : 0) + 2, y - (r + 1) * bh + 2, bw - 4, bh - 4); }
  ctx.restore();
}

// ---------- HOOK: the ascetic and the charge ----------
S.hook_charge = (t) => {
  const c1 = cue(1)[0], c2 = cue(2)[0], war = prog(t, c1 - 0.25, c1 + 0.15);
  if (war < 1) {
    cam(t, { z: lerp(1.25, 1.4, prog(t, 0, c1)), fx: 540, fy: 1000 });
    bg(PAL.river, 0, 540, 760); rays(540, 760, t, 0.08); sun(540, 760, 170, 0.9);
    hills(1010, 150, 1801, 0.35); water(1130, t, 0.4); ground(1240);
    tree(180, 1240, 1.5, t, 3);
    actor(540, 1250, 1.9, t, { ...SADHU, seated: true, ...POSE.pray, ph: 1 });
    glow(540, 980, 300, '255,230,160', 0.35);
    slam('ये आदमी एक साधु था', 250, t, 0.1, 84, { until: c1 - 0.2, maxW: 980 });
  }
  if (war > 0) { ctx.save(); ctx.globalAlpha = war;
    const run = t - c1;
    cam(t, { z: lerp(1.0, 1.2, ss(prog(t, c1, D))), fx: 540, fy: 1020, shake: 4 + hit(t, c1, 0.6, 22) + hit(t, c2, 0.6, 16) });
    bg(PAL.battle, noise1(t * 3), 540, 760); rays(540, 760, t, 0.1); sun(540, 760, 190, 0.95);
    cityWall(1080, 0.85); dust(t, 0.4, 6); ground(1240);
    for (let i = 0; i < 7; i++) actor(-40 + i * 80 + run * 22, 1300 + (i % 2) * 16, 0.72, t, { hat: 'turban', beard: true, walk: t * 10 + i, wpn: i % 2 ? 'sword' : 'spear', fa: i % 2 ? [2.6, 0.2] : [1.5, -0.2], spearA: -1.4, lean: 0.22, ph: i, shadow: false });
    banda(lerp(430, 600, prog(t, c1, D)), 1340, 1.85, t, { walk: t * 10, fa: [2.75, 0.15], lean: 0.2 });
    nishan(200 + run * 22, 1300, 620, t);
    embers(t, 36, 181, 0.8); ctx.restore();
    if (t > c1 && t < c1 + 0.4) flash(0.6 * (1 - prog(t, c1, c1 + 0.4)));
    slam('सरहिंद', 250, t, c2, 150);
    chip('1710', 540, 400, 50, prog(t, c2 + 0.4, c2 + 0.8));
    grade('blood', t, 0.2 * war); }
};

// ---------- TITLE ----------
S.title = (t) => {
  cam(t, { z: lerp(1.12, 1, easeOut(prog(t, 0, 1.2))), shake: hit(t, 0, 0.6, 14) });
  bg(PAL.fire, noise1(t * 3), 540, 880); rays(540, 880, t, 0.1); sun(540, 880, 200, 0.95);
  hills(1100, 160, 1811, 0.5); ground(1240);
  nishan(830, 1240, 640, t);
  banda(520, 1250, 1.75, t, { ...POSE.raise });
  title2(t, 'बंदा सिंह बहादुर', 'साधु, जो सेनापति बन गया', { y: 220, size: 104 });
  embers(t, 24, 182, 0.6);
};

// ---------- THE ASHRAM ----------
S.ashram = (t) => {
  const turn = prog(t, at(0, 0.42), at(0, 0.55));
  cam(t, { z: lerp(1, 1.14, prog(t, 0, D)), fy: 1020 });
  bg(mixPal(PAL.day, PAL.river, turn), 0, 540, 740); sun(760, 620, 120, 0.8);
  hills(1000, 170, 1821, 0.4);
  if (turn < 1) { ctx.save(); ctx.globalAlpha = 1 - turn; ground(1240);
    for (const [x, s, sd] of [[120, 1.4, 5], [960, 1.6, 6]]) tree(x, 1240, s, t, sd);
    // the hunter lowers his bow; the doe lies still (no blood, only a shape and a small light)
    actor(330, 1250, 1.5, t, { hat: 'pagdi', cloth: '#7a5a1e', ...poseMix(POSE.point, POSE.mourn, prog(t, at(0, 0.2), at(0, 0.4))), ph: 1 });
    ctx.fillStyle = INK; ctx.beginPath(); ctx.ellipse(780, 1225, 95, 28, 0, 0, 7); ctx.fill(); ctx.beginPath(); ctx.ellipse(870, 1205, 30, 18, -0.4, 0, 7); ctx.fill();
    glow(790, 1190, 120, '255,236,190', 0.35 * prog(t, at(0, 0.2), at(0, 0.35)));
    ctx.restore(); legendTag(t, prog(t, 0.1, 0.5) * (1 - turn)); }
  if (turn > 0) { ctx.save(); ctx.globalAlpha = turn; water(1150, t, 0.5); ground(1250);
    ctx.fillStyle = INK; ctx.beginPath(); ctx.moveTo(620, 1250); ctx.lineTo(650, 1010); ctx.lineTo(800, 900); ctx.lineTo(950, 1010); ctx.lineTo(980, 1250); ctx.fill();   // the hut
    ctx.fillStyle = 'rgba(255,200,120,0.7)'; ctx.beginPath(); ctx.moveTo(760, 1250); ctx.lineTo(760, 1120); ctx.quadraticCurveTo(800, 1080, 840, 1120); ctx.lineTo(840, 1250); ctx.fill();
    tree(140, 1250, 1.7, t, 8);
    actor(380, 1260, 1.7, t, { ...SADHU, seated: true, ...POSE.pray, ph: 1 }); glow(380, 1010, 260, '255,230,160', 0.3);
    ctx.restore();
    chip('माधो दास बैरागी', 380, 720, 46, prog(t, at(0, 0.6), at(0, 0.7)));
    chip('नांदेड़  ·  गोदावरी किनारे', 540, 230, 46, prog(t, at(0, 0.72), at(0, 0.82))); }
};

// ---------- THE MEETING: only light ----------
S.guru = (t) => {
  const c1 = cue(1)[0], c2 = cue(2)[0], come = prog(t, 0.2, cue(0)[1]), named = prog(t, at(1, 0.55), at(1, 0.8)), gift = prog(t, c2 - 0.2, c2 + 0.4);
  cam(t, { z: lerp(1, 1.16, ss(prog(t, 0, D))), fy: 1020 });
  bg(mixPal(PAL.river, PAL.gold, come), 0, 760, 760);
  rays(820, 800, t, 0.06 + 0.14 * come, 18); glow(820, 880, 380 + 80 * pulse(t, 0.3), '255,240,190', 0.75 * come); glow(820, 880, 150, '255,255,235', 0.9 * come);
  hills(1040, 140, 1831, 0.3); ground(1250);
  // he rises, then bows: sadhu becomes warrior as the name lands
  const bow = prog(t, c1, at(1, 0.4)) * (1 - named);
  if (named < 1) { ctx.save(); ctx.globalAlpha = 1 - named; actor(330, 1260, 1.6, t, { ...SADHU, ...poseMix(POSE.idle, POSE.pray, prog(t, 0.5, c1)), lean: 0.35 * bow, ph: 1 }); ctx.restore(); }
  if (named > 0) { ctx.save(); ctx.globalAlpha = named; banda(330, 1260, 1.7, t, { ...poseMix(POSE.pray, POSE.fist, gift), wpn: gift > 0.5 ? 'sword' : null }); ctx.restore(); }
  slam('1708', 220, t, 0.15, 120, { until: c1 - 0.2 });
  quoteCard('“मैं आपका बंदा हूँ”', 300, prog(t, c1 + 0.2, c1 + 0.6) * (1 - prog(t, at(1, 0.5), at(1, 0.6))), 64);
  slam('बंदा सिंह बहादुर', 240, t, at(1, 0.8), 92, { until: c2 - 0.1 });
  // five arrows, a war drum and the standard
  if (gift > 0) { ctx.save(); ctx.globalAlpha = gift;
    ctx.strokeStyle = INK; ctx.lineWidth = 5; ctx.fillStyle = INK;
    for (let i = 0; i < 5; i++) { const x = 560 + i * 34, k = prog(t, c2 + i * 0.18, c2 + i * 0.18 + 0.3); ctx.globalAlpha = gift * k; ctx.beginPath(); ctx.moveTo(x, 1240); ctx.lineTo(x, 1040); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x, 1020); ctx.lineTo(x - 9, 1046); ctx.lineTo(x + 9, 1046); ctx.fill(); }
    ctx.globalAlpha = gift * prog(t, at(2, 0.4), at(2, 0.5)); ctx.beginPath(); ctx.moveTo(760, 1170); ctx.lineTo(880, 1170); ctx.quadraticCurveTo(870, 1250, 820, 1250); ctx.quadraticCurveTo(770, 1250, 760, 1170); ctx.fill(); ctx.fillStyle = '#f3ead2'; ctx.beginPath(); ctx.ellipse(820, 1170, 60, 14, 0, 0, 7); ctx.fill();
    ctx.restore();
    if (t > at(2, 0.65)) { ctx.save(); ctx.globalAlpha = prog(t, at(2, 0.65), at(2, 0.8)); nishan(960, 1250, 560, t); ctx.restore(); }
    chip('पाँच तीर  ·  नगाड़ा  ·  निशान', 540, 240, 46, prog(t, c2 + 0.3, c2 + 0.8)); }
};

// ---------- THE WOUND ----------
S.wound = (t) => {
  const k = prog(t, at(0, 0.38), at(0, 0.8));
  cam(t, { z: lerp(1.05, 1.2, ss(prog(t, 0, D))), fy: 1000 });
  bg(PAL.cold, 0, 540, 700);
  cityWall(1000, 0.6); ground(1240);
  // two small lights, and a wall rising in front of them
  for (const x of [470, 610]) { glow(x, 1100, 110, '255,236,190', 0.8 * (1 - k * 0.75)); glow(x, 1100, 34, '255,255,240', 0.95 * (1 - k * 0.6)); }
  brickWall(540, 1240, 460, 7, k);
  actor(150, 1250, 1.05, t, { hat: 'turban', beard: true, coat: true, ...POSE.point, ph: 2 });
  chip('सरहिंद  ·  1705', 540, 230, 48, prog(t, at(0, 0.15), at(0, 0.25)));
  chip('वज़ीर ख़ान', 150, 830, 40, prog(t, at(0, 0.28), at(0, 0.36)));
  slam('दो छोटे साहिबज़ादे', 370, t, at(0, 0.45), 76, { noFlash: true, until: at(0, 0.84) });
  chip('उम्र: दस साल से भी कम', 540, 370, 48, prog(t, at(0, 0.86), at(0, 0.92)), { color: '#ffd9a0' });
  grade('archival', t, 0.4);
};

// ---------- THE MARCH ----------
S.march = (t) => {
  const grow = prog(t, at(0, 0.3), D);
  cam(t, { z: lerp(1.15, 1.0, grow), fy: 1040, shake: 3 * grow });
  bg(PAL.punjab, noise1(t * 2), 540, 720); rays(540, 720, t, 0.08); sun(540, 720, 170, 0.9);
  hills(1010, 140, 1841, 0.35); dust(t, 0.3 * grow, 4); ground(1240);
  // wheat stalks
  ctx.save(); ctx.strokeStyle = 'rgba(120,70,10,0.8)'; ctx.lineWidth = 4; for (let i = 0; i < 40; i++) { const x = i * 28 + 6, sw = Math.sin(t * 1.5 + i) * 8; ctx.beginPath(); ctx.moveTo(x, 1245); ctx.quadraticCurveTo(x + sw * 0.5, 1200, x + sw, 1150 + (i % 3) * 14); ctx.stroke(); } ctx.restore();
  const n = Math.round(lerp(2, 16, grow));
  for (let i = n - 1; i >= 0; i--) actor(560 - (i + 1) * 86 + (i % 3) * 12, 1290 + (i % 2) * 22, 0.78 - (i % 3) * 0.05, t, { hat: ['turban', 'pagdi', 'none'][i % 3], beard: i % 2 === 0, walk: t * 7 + i, wpn: i % 3 === 0 ? 'sword' : i % 3 === 1 ? 'spear' : null, prop: i % 3 === 2 ? 'lathi' : null, spearA: -0.05, fa: i % 3 === 1 ? [0.5, -1.3] : null, lean: 0.1, ph: i, shadow: false });
  nishan(520, 1280, 680, t);
  banda(700, 1320, 1.7, t, { walk: t * 7, fa: [1.62, 0], lean: 0.1 });
  slam('किसान बने सिपाही', 240, t, at(0, 0.5), 88);
};

// ---------- CHAPPAR CHIRI ----------
S.battle = (t) => {
  const c1 = cue(1)[0], c2 = cue(2)[0], leap = at(1, 0.55), win = prog(t, c2 - 0.2, c2 + 0.5);
  const j = prog(t, leap, leap + 0.7), jy = Math.sin(j * Math.PI) * 190;
  cam(t, { z: lerp(1, 1.14, prog(t, 0, D)) + bump(t, leap + 0.7, 0.5, 0.08), fx: 540, fy: 1020, shake: (1 - win) * 5 + hit(t, leap + 0.7, 0.7, 26) });
  bg(mixPal(PAL.battle, PAL.gold, win), noise1(t * 3), 540, 760); sun(540, 760, 180, 0.9);
  hills(1000, 150, 1851, 0.35); dust(t, 0.45 * (1 - win), 9); ground(1240);
  if (win < 1) { ctx.save(); ctx.globalAlpha = 1 - win;
    for (let i = 0; i < 2; i++) elephant(850 + i * 190 - (t < c1 ? t * 12 : c1 * 12), 1240, 0.72, t, i);
    for (let i = 0; i < 2; i++) { cannon(740 - i * 20, 1250 + i * 40, 0.7, -1, 0); boom(600, 1120, t, 1.2 + i * 1.7, 0.5, i + 3); }
    const wob = prog(t, c1, leap);   // the line wavers and steps back
    for (let i = 0; i < 6; i++) actor(40 + i * 62 - wob * 50, 1300 + (i % 2) * 16, 0.72, t, { hat: 'turban', beard: true, wpn: i % 2 ? 'sword' : 'spear', ...POSE.guard, spearA: -0.4, lean: -0.1 * wob, ph: i, shadow: false });
    ctx.restore(); }
  if (win > 0) { ctx.save(); ctx.globalAlpha = win; cityWall(1090, 0.9); ground(1240); nishan(540, 900, 300, t); rays(540, 760, t, 0.1);
    for (let i = 0; i < 5; i++) actor(80 + i * 60, 1300, 0.7, t, { hat: 'turban', beard: true, ...POSE.fist, wpn: 'sword', ph: i, shadow: false });
    ctx.restore(); }
  // the leap to the front
  banda(lerp(360, 560, ss(j)), 1330 - jy, lerp(1.5, 1.9, j), t, { fa: j > 0 && j < 1 ? [2.95, 0.25] : [lerp(2.6, 1.4, win), 0.15], lean: j > 0 && j < 1 ? 0.25 : 0.05, walk: j > 0 && j < 1 ? t * 12 : null, still: j > 0 && j < 1 });
  sparks(640, 1010, t, leap + 0.7, 24, 5); if (t > leap + 0.7) flash(0.6 * (1 - prog(t, leap + 0.7, leap + 1.1)));
  slam('मई 1710  ·  चप्पड़ चिड़ी', 230, t, 0.15, 76, { until: at(0, 0.5) });
  chip('तोपें और हाथी  बनाम  तलवारें और भाले', 540, 250, 40, prog(t, at(0, 0.55), at(0, 0.7)) * (1 - prog(t, c1 - 0.2, c1)));
  slam('सबसे आगे!', 250, t, leap + 0.7, 130, { until: c2 - 0.1 });
  stamp('सरहिंद फ़तह', 540, 330, t, at(2, 0.6), { size: 92, color: '#1f8a3a' });
  embers(t, 30, 185, 0.7);
};

// ---------- A JUST RULE ----------
S.rule = (t) => {
  const coin = prog(t, at(0, 0.7), at(0, 0.8));
  cam(t, { z: lerp(1, 1.12, prog(t, 0, D)), fy: 1020 });
  bg(PAL.punjab, 0, 540, 720); rays(540, 720, t, 0.1); sun(540, 720, 200, 0.95);
  hills(1010, 130, 1861, 0.3); ground(1240);
  ctx.save(); ctx.strokeStyle = 'rgba(120,70,10,0.8)'; ctx.lineWidth = 4; for (let i = 0; i < 40; i++) { const x = i * 28 + 6, sw = Math.sin(t * 1.5 + i) * 8; ctx.beginPath(); ctx.moveTo(x, 1245); ctx.quadraticCurveTo(x + sw * 0.5, 1200, x + sw, 1150 + (i % 3) * 14); ctx.stroke(); } ctx.restore();
  for (let i = 0; i < 4; i++) actor(640 + i * 105, 1300, 0.85, t, { hat: ['pagdi', 'none', 'turban'][i % 3], face: -1, ...poseMix(POSE.idle, POSE.fist, prog(t, at(0, 0.45) + i * 0.2, at(0, 0.45) + i * 0.2 + 0.4)), prop: i % 2 ? 'lathi' : null, ph: i });
  banda(300, 1320, 1.7, t, { wpn: null, ...POSE.forward });
  scroll(600, 520, 520, 230, prog(t, at(0, 0.3), at(0, 0.42)) * (1 - coin), ['ज़मीन', 'जोतने वाले की'], {});
  if (coin > 0) { ctx.save(); ctx.globalAlpha = coin; const cx = 600, cy = 520, r = Math.max(24, 130 * easeBack(coin)); glow(cx, cy, 260, '255,214,120', 0.6);
    ctx.fillStyle = '#e8b93a'; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 7); ctx.fill(); ctx.strokeStyle = '#8a5a10'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(cx, cy, r - 14, 0, 7); ctx.stroke();
    ctx.fillStyle = '#5a3406'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `700 44px ${SERIF}`; ctx.fillText('गुरु के', cx, cy - 24); ctx.fillText('नाम', cx, cy + 30); ctx.restore(); }
  slam('ज़मीन किसानों की', 240, t, at(0, 0.45), 84, { until: at(0, 0.68) });
};

// ---------- THE LAST STAND ----------
S.fall = (t) => {
  const c1 = cue(1)[0], no = at(0, 0.82), dawn = prog(t, at(1, 0.3), at(1, 0.6));
  cam(t, { z: lerp(1.05, 1.22, ss(prog(t, 0, D))), fy: 1000, shake: hit(t, no, 0.5, 12) });
  bg(mixPal(PAL.jail, PAL.gold, dawn), 0, 540, 740); if (dawn > 0) { rays(540, 740, t, 0.12 * dawn); sun(540, 740, 200, 0.9 * dawn); }
  ground(1240);
  if (dawn < 1) { ctx.save(); ctx.globalAlpha = 1 - dawn;
    for (const [x, f] of [[200, 1], [880, -1]]) actor(x, 1260, 1.0, t, { hat: 'helmet', face: f, wpn: 'spear', ...POSE.spearUp, spearA: -0.05, ph: x });
    ctx.restore(); }
  // he stands straight, in chains
  banda(540, 1300, 1.75, t, { wpn: null, ...poseMix(POSE.mourn, POSE.idle, dawn), lean: -0.02 });
  if (dawn < 1) { ctx.save(); ctx.globalAlpha = 1 - dawn; ctx.strokeStyle = 'rgba(20,10,4,0.95)'; ctx.lineWidth = 7; ctx.setLineDash([14, 9]); ctx.beginPath(); ctx.moveTo(470, 1010); ctx.quadraticCurveTo(540, 1090, 610, 1010); ctx.stroke(); ctx.setLineDash([]); ctx.restore();
    bars(0.5 * prog(t, 0.3, 1.0) * (1 - dawn), 0, W, 150); }
  slam('1716  ·  दिल्ली', 230, t, 0.15, 96, { until: at(0, 0.4) });
  stamp('इनकार', 540, 330, t, no, { size: 110, alpha: 1 - dawn });
  if (dawn > 0) { ctx.save(); ctx.globalAlpha = dawn; nishan(840, 1240, 700, t);
    crowd(t, { y: 1290, n: 9, s: 0.5, seed: 18, fists: 0.5, hats: ['turban'], rows: 2 }); ctx.restore(); embers(t, 40, 186, 0.8 * dawn);
    quoteCard('उसी चिंगारी से खड़ा हुआ सिख राज', 300, prog(t, at(1, 0.55), at(1, 0.7)), 58); }
  grade('archival', t, 0.3 * (1 - dawn));
};

S.end = (t) => endCard(t, 'जय बंदा सिंह बहादुर!', { send: 'ये कहानी एक दोस्त को भेजिए' });
