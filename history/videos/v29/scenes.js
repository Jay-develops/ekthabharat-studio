// @common2
// ---------------- video 29 - Hari Singh Nalwa, Jamrud 1837 (format v4, about 1 minute) ----------------
// First frame = banner question over a mother hushing her child; hero big and bright in every scene after it.
Object.assign(PAL, { pass: ['#ffe6b8', '#c7803c', '#2a1208'], jungle: ['#e8f0b0', '#6f8a2a', '#10200a'] });
const HOOK = ['अफ़ग़ान माएँ', 'किस भारतीय से डरती थीं?'];
const NALWA = { hat: 'turban', beard: true, moustache: true, cloth: '#f5b400', eye2: 1 };
const AFGHAN = { hat: 'turban', beard: true, cloth: '#5a5a62' };
const KHALSA = { hat: 'turban', beard: true, cloth: '#1f4fb0' };
function nishan(x, y, h, t) { bhagwa(x, y, h, t, '#f5b400'); }
// tiger: side view facing right; leap 0..1 lifts it into a pounce, dead 0..1 lays it down
function tiger(x, y, s, t, o = {}) {
  const leap = o.leap || 0, dead = o.dead || 0, f = o.face || 1;
  ctx.save(); ctx.translate(x, y - Math.sin(Math.PI * Math.min(1, leap)) * 220 * s); ctx.scale(s * f, s);
  ctx.rotate(-0.35 * Math.sin(Math.PI * Math.min(1, leap)) + dead * 0.12); ctx.translate(0, dead * 40);
  const g = o.still ? 0 : t * 7, sw = Math.sin(g) * 14;
  ctx.fillStyle = '#e07a1c'; ctx.strokeStyle = INK; ctx.lineWidth = 6; ctx.lineCap = 'round';
  // tail
  ctx.beginPath(); ctx.moveTo(-180, -110); ctx.quadraticCurveTo(-290, -170 + sw, -300, -60); ctx.stroke();
  // legs
  ctx.fillStyle = '#c4621a';
  for (const [lx, ph] of [[-130, 0], [-90, Math.PI], [90, Math.PI], [130, 0]]) { const k = dead ? 0.9 : Math.sin(g + ph) * 0.4 + leap * 0.6 * (lx > 0 ? -1 : 1);
    ctx.save(); ctx.translate(lx, -70); ctx.rotate(k * (dead ? 1.2 : 1)); ctx.fillRect(-12, 0, 24, 76); ctx.restore(); }
  // body
  ctx.fillStyle = '#e8841e'; ctx.beginPath(); ctx.ellipse(0, -110, 190, 62, 0, 0, 7); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#fff1d6'; ctx.beginPath(); ctx.ellipse(10, -78, 140, 20, 0, 0, 7); ctx.fill();
  ctx.fillStyle = INK; for (let i = 0; i < 7; i++) { const sx = -150 + i * 46; ctx.beginPath(); ctx.moveTo(sx, -170); ctx.quadraticCurveTo(sx + 14, -130, sx - 4, -96); ctx.lineTo(sx + 8, -96); ctx.quadraticCurveTo(sx + 26, -132, sx + 12, -170); ctx.fill(); }
  // head
  ctx.fillStyle = '#e8841e'; ctx.beginPath(); ctx.arc(205, -140, 58, 0, 7); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.arc(180, -192, 16, 0, 7); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#fff1d6'; ctx.beginPath(); ctx.ellipse(238, -118, 30, 22, 0, 0, 7); ctx.fill();
  ctx.fillStyle = INK; for (const a of [-0.6, 0, 0.6]) { ctx.save(); ctx.translate(200, -170); ctx.rotate(a); ctx.fillRect(-3, -14, 6, 22); ctx.restore(); }
  if (!dead) { ctx.fillStyle = '#ffe14a'; ctx.beginPath(); ctx.ellipse(222, -152, 9, 6, 0, 0, 7); ctx.fill(); ctx.fillStyle = INK; ctx.fillRect(220, -157, 4, 10); }
  else { ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(214, -154); ctx.lineTo(230, -150); ctx.stroke(); }
  ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(262, -124, 8, 0, 7); ctx.fill();
  if (leap > 0.2 && !dead) { ctx.fillStyle = '#7a1208'; ctx.beginPath(); ctx.ellipse(246, -100, 20, 12, 0, 0, 7); ctx.fill(); ctx.fillStyle = '#fff'; ctx.fillRect(232, -110, 5, 12); ctx.fillRect(252, -110, 5, 12); }
  ctx.restore();
}
function grassBlades(y, t, a = 0.9, seed = 9) { const r = rng(seed); ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = INK;
  for (let i = 0; i < 70; i++) { const x = r() * (W + 80) - 40, h = 60 + r() * 140, w = Math.sin(t * 1.6 + i) * 10; ctx.beginPath(); ctx.moveTo(x - 8, y); ctx.quadraticCurveTo(x + w * 0.5, y - h * 0.6, x + w, y - h); ctx.quadraticCurveTo(x + w * 0.5 + 4, y - h * 0.5, x + 8, y); ctx.fill(); }
  ctx.restore(); }
function mountains(y, t, a = 1, col = INK) {   // the two walls of the Khyber Pass with a road between them
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = col;
  ctx.beginPath(); ctx.moveTo(-60, y); ctx.lineTo(-60, y - 900); ctx.lineTo(120, y - 760); ctx.lineTo(220, y - 980); ctx.lineTo(360, y - 640); ctx.lineTo(430, y - 300); ctx.lineTo(470, y); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(W + 60, y); ctx.lineTo(W + 60, y - 940); ctx.lineTo(920, y - 820); ctx.lineTo(840, y - 1000); ctx.lineTo(720, y - 620); ctx.lineTo(650, y - 280); ctx.lineTo(610, y); ctx.closePath(); ctx.fill();
  ctx.fillStyle = 'rgba(255,214,150,0.35)'; ctx.beginPath(); ctx.moveTo(470, y); ctx.lineTo(530, y - 500); ctx.lineTo(560, y - 500); ctx.lineTo(610, y); ctx.fill();
  ctx.restore(); }
function jamrudFort(x, y, s, t, o = {}) {   // squat mud-brick fort with round bastions and the Nishan Sahib on top
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = INK;
  ctx.fillRect(-300, -240, 600, 240);
  for (const bx of [-300, 300]) { ctx.beginPath(); ctx.moveTo(bx - 70, 0); ctx.lineTo(bx - 60, -320); ctx.lineTo(bx + 60, -320); ctx.lineTo(bx + 70, 0); ctx.fill(); for (let i = 0; i < 4; i++) ctx.fillRect(bx - 60 + i * 34, -350, 20, 34); }
  for (let i = 0; i < 10; i++) ctx.fillRect(-240 + i * 50, -270, 28, 32);
  ctx.fillRect(-70, -420, 140, 180); for (let i = 0; i < 4; i++) ctx.fillRect(-70 + i * 40, -446, 24, 28);
  ctx.fillStyle = HOLE; ctx.beginPath(); ctx.moveTo(-50, 0); ctx.lineTo(-50, -110); ctx.quadraticCurveTo(0, -170, 50, -110); ctx.lineTo(50, 0); ctx.fill();
  for (const wx of [-200, 200]) ctx.fillRect(wx - 10, -180, 20, 40);
  ctx.restore();
  if (o.flag !== false) nishan(x + 40 * s, y - 446 * s, 260 * s, t);
}

// ---------- HOOK ----------
S.hook_mother = (t) => {
  const c1 = cue(1)[0], shadowK = prog(t, c1, c1 + 1.4);
  cam(t, { z: lerp(1, 1.22, prog(t, 0, D)), fx: 520, fy: 980 });
  bg(PAL.night, noise1(t * 2), 540, 760); stars(t, 0.6); moon(860, 300, 50);
  hills(980, 180, 2901, 0.45); ground(1200);
  tent(250, 1200, 1.1, 0.5);
  lamp(700, 1150, 1.1, t); glow(540, 1050, 380, '255,190,110', 0.3);
  actor(520, 1200, 1.45, t, { woman: true, seated: true, face: 1, scarf: 'rgba(120,40,30,0.95)', ...POSE.pray, ph: 1 });
  childOnBack(520, 1200, 1.45, 1, true, 0.4);
  if (shadowK > 0) { ctx.save(); ctx.globalAlpha = 0.55 * shadowK; ctx.translate(0, 0); actor(800, 1200, 1.9 + 0.2 * shadowK, t, { ...NALWA, cloth: null, eye2: 0, wpn: 'sword', ...POSE.raise, face: -1, shadow: false, still: true }); ctx.restore(); }
  overlay(() => hookBanner(HOOK, 1 - prog(t, c1 - 0.5, c1 - 0.15)));
  if (t > c1) stamp('"हरि सिंह आ जाएगा!"', 540, 420, t, c1 + 0.1, { size: 72 });
  grade('night', t, 0.35);
};

// ---------- THE TIGER ----------
S.tiger = (t) => {
  const c1 = cue(1)[0], c2 = cue(2)[0], lp = prog(t, 0.3, at(0, 0.7)), kill = prog(t, c1, at(1, 0.8));
  cam(t, { z: lerp(1, 1.15, prog(t, 0, c1)), fx: 560, fy: 1000, shake: 3 + hit(t, at(0, 0.55), 0.6, 16) + hit(t, at(1, 0.75), 0.5, 22) });
  bg(PAL.jungle, noise1(t * 3), 540, 700);
  for (let i = 0; i < 6; i++) tree(80 + i * 190, 1180, 1.1 + (i % 2) * 0.3, t, 2910 + i);
  ground(1200);
  if (t < c1) {
    horseRear(220, 1210, 0.9, t, prog(t, 0.2, at(0, 0.5)), 1);
    actor(560, 1210, 1.35, t, { ...NALWA, ...POSE.guard, lean: -0.15 * lp, ph: 1 });
    if (t > at(0, 0.6)) ctx.save(), ctx.translate(720, 1180), ctx.rotate(1.4), ctx.fillStyle = INK, ctx.fillRect(-6, -110, 12, 120), ctx.restore();
    tiger(980 - 220 * lp, 1210, 1.05, t, { leap: lp * 0.6, face: -1 });
  } else if (t < c2) {
    actor(520, 1210, 1.45, t, { ...NALWA, ...POSE.strike, lean: 0.25 * kill, ph: 1 });
    tiger(740 - 60 * kill, 1210, 1.0, t, { leap: 0.5 * (1 - kill), dead: kill > 0.8 ? 1 : 0, face: -1, still: kill > 0.8 });
    if (kill > 0.7) { flash(0.45 * (1 - prog(t, at(1, 0.8), at(1, 0.9)))); sparks(640, 1020, t, at(1, 0.75), 18, 3); }
    slam('अकेले!', 300, t, at(1, 0.82), 140);
  } else {
    tiger(760, 1215, 1.0, t, { dead: 1, face: -1, still: true });
    actor(470, 1210, 1.6, t, { ...NALWA, ...POSE.fist, ph: 1 });
    rays(470, 760, t, 0.08);
    title2(t - c2, 'हरि सिंह नलवा', 'बाघ-मार  ·  1791–1837', { y: 240, size: 120 });
  }
  grassBlades(1240, t, 0.85, 2919);
  legendTag(t, prog(t, 0.1, 0.5) * (1 - prog(t, c2 - 0.3, c2)));
};

// ---------- THE MARCH ----------
S.march = (t) => {
  const k = ss(prog(t, 0.2, at(0, 0.9)));
  cam(t, { z: lerp(1, 1.08, prog(t, 0, D)) });
  bg(PAL.map, 0, 540, 700);
  mapCard(t, 1, [[520, 980, 'लाहौर', 0, 44], [380, 1060, 'मुल्तान', 0, 44], [560, 520, 'कश्मीर', 0, -24], [260, 600, 'पेशावर', 0, -24]], k, { x: 120, y: 330, w: 840, h: 860 });
  const seg = [[520, 980], [380, 1060], [560, 520], [260, 600]], f = k * 3, i = Math.min(2, Math.floor(f)), r = f - i;
  rider(lerp(seg[i][0], seg[i + 1][0], r), lerp(seg[i][1], seg[i + 1][1], r) + 30, 0.28, t, { ...NALWA, wpn: 'sword', ph: 1 });
  for (let j = 1; j < 4; j++) if (k > (j - 0.2) / 3) nishan(seg[j][0] + 20, seg[j][1] - 20, 90, t);
  slam('महाराजा रणजीत सिंह के सेनापति', 220, t, 0.15, 60);
};

// ---------- KHYBER ----------
S.khyber = (t) => {
  const c1 = cue(1)[0], build = prog(t, at(1, 0.45), at(1, 0.95));
  cam(t, { z: lerp(1.05, 1, prog(t, 0, D)), fy: 1000 });
  bg(t < c1 ? PAL.dusk2 : PAL.pass, noise1(t * 2), 540, 640); dust(t, 0.35, 29, 900, 1200);
  mountains(1200, t, 1, t < c1 ? '#5a2a12' : INK); ground(1200);
  if (t < c1) {
    glow(540, 1080, 360, '255,190,120', 0.35);
    troop(t, { n: 9, s: 0.8, y: 1200, x: 380, dir: 1, speed: 60, hat: 'helmet', banner: 3, bannerCol: '#5a5a62' });
    for (let i = 0; i < 4; i++) volley(t, 0.4 + i * 0.6, 500, 700, 520, 1100, 6, 2930 + i);
    slam('ख़ैबर दर्रा', 240, t, 0.15, 110); chip('सदियों से हमलों का रास्ता', 540, 380, 46, prog(t, 0.6, 1.0));
  } else {
    ctx.save(); ctx.globalAlpha = 0.25 + 0.75 * build; jamrudFort(540, 1180, 0.95 * (0.7 + 0.3 * build), t, { flag: build > 0.6 }); ctx.restore();
    actor(830, 1215, 1.45, t, { ...NALWA, ...POSE.point, face: -1, ph: 1 });
    for (let i = 0; i < 3; i++) actor(120 + i * 110, 1225, 0.8, t, { ...KHALSA, wpn: 'spear', fa: [1.55, -0.05], sh: [1.2, 0.3], spearA: -1.55, ph: i });
    slam('जमरूद', 240, t, at(1, 0.55), 130); chip('ख़ैबर के मुहाने पर', 540, 380, 46, prog(t, at(1, 0.65), at(1, 0.8)));
  }
  grade('archival', t, 0.35);
};

// ---------- JAMRUD 1837 ----------
S.jamrud = (t) => {
  const c1 = cue(1)[0], wound = prog(t, at(0, 0.7), at(0, 0.9));
  cam(t, { z: t < c1 ? lerp(1, 1.12, prog(t, 0, c1)) : lerp(1.25, 1.4, prog(t, c1, D)), fx: t < c1 ? 540 : 500, fy: t < c1 ? 1000 : 960, shake: t < c1 ? 6 : 1 });
  if (t < c1) {
    bg(PAL.battle, noise1(t * 4), 540, 700); hills(920, 160, 2941, 0.45); dust(t, 0.45, 31);
    ctx.save(); ctx.globalAlpha = 0.6; jamrudFort(820, 1140, 0.6, t); ctx.restore(); ground(1200);
    for (let i = 0; i < 7; i++) actor(-60 + i * 95 + t * 30, 1225 + (i % 2) * 15, 0.75, t, { ...AFGHAN, face: 1, walk: t * 8 + i, wpn: 'sword', ...POSE.raise, ph: i });
    actor(700, 1215, 1.4, t, { ...NALWA, ...(wound > 0.5 ? POSE.guard : POSE.strike), wpn: 'sword', lean: 0.2 * wound, ph: 1 });
    for (let i = 0; i < 3; i++) boom(300 + i * 220, 900 + (i % 2) * 120, t, 0.5 + i * 0.9, 0.8, 2940 + i);
    if (wound > 0) { flash(0.4 * (1 - prog(t, at(0, 0.7), at(0, 0.8)))); grade('blood', t, 0.35 * wound); }
    slam('30 अप्रैल 1837', 220, t, 0.15, 84, { until: at(0, 0.6) });
  } else {
    bg(PAL.tent || PAL.night, noise1(t * 2), 540, 900); lamp(800, 1150, 1.2, t); glow(540, 1000, 360, '255,180,110', 0.3); ground(1200);
    actor(520, 1200, 1.6, t, { ...NALWA, seated: true, ...POSE.mourn, lean: -0.15, rot: -0.2, eye2: 0.6, ph: 1, still: true });
    actor(250, 1210, 1.1, t, { ...KHALSA, ...POSE.pray, face: 1, ph: 2 });
    stamp('"किसी को मत बताना"', 540, 420, t, at(1, 0.55), { size: 70 });
    grade('night', t, 0.4);
  }
};

// ---------- TWIST ----------
S.twist = (t) => {
  const run = prog(t, at(0, 0.4), D);
  cam(t, { z: lerp(1, 1.12, prog(t, 0, D)), fy: 1000 });
  bg(PAL.dawn, noise1(t * 2), 540, 700); rays(540, 760, t, 0.1); sun(540, 860, 150, 0.9);
  hills(1060, 140, 2951, 0.4); ground(1200);
  jamrudFort(540, 1190, 0.95, t);
  glow(540, 760, 260, '255,215,140', 0.35);
  for (let i = 0; i < 6; i++) actor(lerp(780, 1300, run) + i * 80, 1230, 0.65, t, { ...AFGHAN, face: 1, walk: t * 9 + i, ...POSE.reach, lean: 0.2, ph: i });
  slam('क़िला नहीं गिरा', 260, t, at(0, 0.7), 110);
  legendTag(t, prog(t, 0.1, 0.5));
};

S.end = (t) => endCard(t, 'हरि सिंह नलवा अमर रहें!', { send: 'ये कहानी एक दोस्त को भेजिए' });
