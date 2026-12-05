// @common2
// ---------------- video 22 - Shivaji Maharaj and Afzal Khan, Pratapgad 1659 (format v3) ----------------
// First frame = banner question over the embrace; no title card. Shivaji is the brightest figure; Afzal is huge and dark.
Object.assign(PAL, { pratap: ['#ffd9a0', '#d0682e', '#2a0c06'], gold: ['#fff2c4', '#f0a63c', '#4a1c08'], green: ['#e6f2c8', '#5f8a3a', '#10200a'] });
const HOOK = ['शिवाजी ने कपड़ों के नीचे', 'क्या छुपा रखा था?'];
const SHIV = { hat: 'pagdi', beard: true, cloth: '#f2c230' };
const AFZAL = { hat: 'turban', beard: true, coat: true, cloth: '#2d5b3a' };
const MAVLA = { hat: 'pagdi', moustache: true };
function waghNakh(x, y, s, a = 1) {   // the tiger claw: a bar with two finger rings and four curved claws
  if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.scale(s, s);
  ctx.fillStyle = '#d9d2c2'; ctx.strokeStyle = '#d9d2c2'; ctx.lineWidth = 12; ctx.lineCap = 'round';
  ctx.fillRect(-150, -14, 300, 28);
  for (const rx of [-170, 170]) { ctx.beginPath(); ctx.arc(rx, 0, 34, 0, 7); ctx.stroke(); }
  for (let i = 0; i < 4; i++) { const cx = -105 + i * 70; ctx.beginPath(); ctx.moveTo(cx - 14, -12); ctx.quadraticCurveTo(cx - 8, -110, cx + 34, -150); ctx.quadraticCurveTo(cx + 6, -96, cx + 14, -12); ctx.fill(); }
  ctx.restore();
}
function inset(x, y, r, a) { if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(30,12,6,0.92)'; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); ctx.strokeStyle = '#e8b060'; ctx.lineWidth = 8; ctx.stroke(); ctx.restore(); glow(x, y, r * 1.3, '255,200,120', 0.25 * a); }
function mail(x, y, w, h, a) {   // chain mail glimpsed through the clothes
  if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = '#cfd6e0'; ctx.lineWidth = 3;
  for (let r = 0; r < h / 18; r++) for (let c = 0; c < w / 18; c++) { ctx.beginPath(); ctx.arc(x - w / 2 + c * 18 + (r % 2) * 9, y + r * 16, 8, 0, 7); ctx.stroke(); }
  ctx.restore(); glow(x, y + h / 2, w, '190,210,255', 0.3 * a);
}
function dagger(x, y, s, rot, a = 1) { if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  ctx.fillStyle = '#e8e8f0'; ctx.beginPath(); ctx.moveTo(0, -10); ctx.lineTo(120, 0); ctx.lineTo(0, 10); ctx.fill(); ctx.fillStyle = INK; ctx.fillRect(-40, -8, 40, 16); ctx.fillRect(-6, -22, 10, 44); ctx.restore(); }
function shamiana(x, y, s) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = INK;
  ctx.beginPath(); ctx.moveTo(-360, -420); ctx.quadraticCurveTo(0, -520, 360, -420); ctx.lineTo(380, -380); ctx.lineTo(-380, -380); ctx.fill();
  for (const px of [-340, 340]) ctx.fillRect(px - 8, -390, 16, 390); ctx.restore(); }
function embrace(t, k, stab, o = {}) {   // Afzal (right, huge) and Shivaji (left); k = how close, stab = 0..1
  const sx = lerp(400, 470, k), ax = lerp(700, 610, k);
  actor(ax, 1220, 2.15, t, { ...AFZAL, face: -1, fa: [lerp(1.1, 2.2, k), lerp(-0.2, 1.4, k)], sh: [lerp(-1.1, 1.6, k), lerp(-0.2, -1.2, k)], lean: -0.05 * k, eye2: 0.6, ph: 2, ...(o.afzal || {}) });
  actor(sx, 1220, 1.55, t, { ...SHIV, face: 1, ...(o.shiv || POSE.idle), eye2: 1, ph: 1 });
  if (o.dagger !== false && k > 0.3) dagger(lerp(700, 470, stab) - 40, lerp(760, 930, stab), 1.1, lerp(-1.2, 2.6, stab), Math.min(1, (k - 0.3) * 3));
}

// ---------- HOOK ----------
S.hook_hug = (t) => {
  const c1 = cue(1)[0], k = ss(prog(t, 0, cue(0)[1])), q = prog(t, c1 + 0.3, c1 + 0.9);
  cam(t, { z: lerp(1.0, 1.15, prog(t, 0, D)), fx: 540, fy: 1000 });
  bg(PAL.pratap, noise1(t * 2), 540, 700); rays(540, 700, t, 0.07); sun(540, 700, 170, 0.85);
  cliffFort(1060, 1120, 0.34, t); hills(1080, 120, 2201, 0.5); shamiana(540, 1230, 1.0); ground(1220);
  glow(430, 900, 280, '255,220,150', 0.3);
  embrace(t, Math.max(0.35, k), 0);
  overlay(() => hookBanner(HOOK, 1 - prog(t, at(0, 0.45), at(0, 0.6))));
  chip('खंजर', 760, 640, 46, prog(t, at(0, 0.6), at(0, 0.75)) * (1 - prog(t, c1 - 0.2, c1)), { color: '#ffb0a0' });
  if (q > 0) { overlay(() => { ctx.save(); ctx.globalAlpha = q; ctx.fillStyle = '#ffd60a'; ctx.font = `700 ${Math.round(220 * easeBack(q))}px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.fillText('?', 420, 560); ctx.restore(); }); glow(420, 900, 200, '190,210,255', 0.4 * q * pulse(t, 0.8)); }
};

// ---------- AFZAL KHAN ----------
S.khan = (t) => {
  const c1 = cue(1)[0], tm = prog(t, c1 - 0.3, c1 + 0.3);
  cam(t, { z: lerp(1, 1.12, prog(t, 0, D)), shake: t < c1 ? 3 : 0 });
  if (tm < 1) { ctx.save(); ctx.globalAlpha = 1 - tm;
    bg(PAL.battle, noise1(t * 3), 540, 700); hills(1000, 140, 2211, 0.5); dust(t, 0.35, 8); ground(1200);
    for (let i = 0; i < 2; i++) elephant(1100 - i * 260 - t * 18, 1200, 0.62, t, i);
    for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) rider(1180 - i * 170 - t * 30 + r * 80, 1240 + r * 50, 0.48 + r * 0.1, t, { hat: 'helmet', wpn: 'spear', fa: [1.9, -0.5], spearA: -1.3, ph: i + r });
    actor(300, 1230, 2.0, t, { ...AFZAL, face: 1, ...POSE.point, eye2: 0.6, ph: 2 });
    ctx.restore();
    slam('अफ़ज़ल ख़ान', 240, t, at(0, 0.2), 120, { until: c1 - 0.2 }); chip('बीजापुर  ·  1659', 540, 380, 44, prog(t, at(0, 0.3), at(0, 0.5)) * (1 - tm)); }
  if (tm > 0) { ctx.save(); ctx.globalAlpha = tm;
    bg(PAL.blood, noise1(t * 3), 540, 700); embers(t, 30, 221, 0.7);
    ctx.save(); ctx.translate(760, 1200); ctx.rotate(0.06 * prog(t, c1, c1 + 2)); temple(0, 0, 0.75); ctx.restore(); ground(1200);
    actor(330, 1230, 1.75, t, { ...SHIV, ...poseMix(POSE.mourn, POSE.fist, prog(t, at(1, 0.55), at(1, 0.8))), wpn: 'sword', eye2: 1, ph: 1 });
    ctx.restore();
    chip('तुळजा भवानी का मंदिर', 760, 560, 44, prog(t, at(1, 0.2), at(1, 0.35)) * (1 - prog(t, at(1, 0.6), at(1, 0.65))));
    chip('बड़े भाई संभाजी की मौत', 760, 560, 44, prog(t, at(1, 0.66), at(1, 0.75)), { color: '#ffd9a0' }); }
};

// ---------- THE INVITATION ----------
S.invite = (t) => {
  const c1 = cue(1)[0], go = prog(t, c1 - 0.2, c1 + 0.4);
  cam(t, { z: lerp(1, 1.12, prog(t, 0, D)), fy: 1000 });
  bg(PAL.court, 0, 540, 700); ctx.save(); ctx.fillStyle = 'rgba(20,9,4,0.6)'; ctx.fillRect(-20, 700, W + 40, 500); ctx.restore(); ground(1200);
  for (let i = 0; i < 4; i++) actor(620 + i * 120, 1220, 0.95, t, { ...MAVLA, face: -1, ...poseMix(POSE.reach, POSE.pray, go), ph: i + 3 });
  actor(330, 1230, lerp(1.6, 1.85, ss(go)), t, { ...SHIV, ...poseMix(POSE.idle, POSE.fist, go), wpn: go > 0.5 ? 'sword' : null, eye2: 1, ph: 1 });
  scroll(560, 440, 560, 250, prog(t, 0.2, 0.6) * (1 - go), ['अकेले मिलो', 'सुलह की बात करेंगे'], {});
  chip('“मत जाइए, ये जाल है”', 800, 760, 44, prog(t, at(0, 0.6), at(0, 0.75)) * (1 - go), { color: '#ffd9a0' });
  slam('“मैं जाऊँगा”', 300, t, c1 + 0.1, 120);
};

// ---------- WHAT HE WORE ----------
S.armor = (t) => {
  const m = prog(t, at(0, 0.05), at(0, 0.2)), cap = prog(t, at(0, 0.28), at(0, 0.4)), wn = prog(t, at(0, 0.5), at(0, 0.62));
  cam(t, { z: lerp(1.05, 1.22, ss(prog(t, 0, D))), fx: 540, fy: 900 });
  bg(PAL.night, noise1(t * 2), 540, 700); moon(820, 300, 50); stars(t, 0.4); ground(1200);
  actor(540, 1240, 2.2, t, { ...SHIV, ...poseMix(POSE.idle, POSE.hips, m), eye2: 1, ph: 1 });
  mail(540, 760, 170, 230, m * 0.9);
  if (cap > 0) { ctx.save(); ctx.globalAlpha = cap; ctx.strokeStyle = '#cfd6e0'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(540, 640, 52, Math.PI, 0); ctx.stroke(); ctx.restore(); glow(540, 620, 120, '190,210,255', 0.3 * cap); }
  chip('लोहे का कवच', 830, 820, 44, m * (1 - wn));
  chip('लोहे की टोपी', 830, 600, 44, cap * (1 - wn));
  inset(540, 420, 230, wn); waghNakh(540, 460, 0.95, wn);
  if (wn > 0) chip('बाघनख', 540, 700, 56, prog(t, at(0, 0.62), at(0, 0.72)));
};

// ---------- THE MEETING ----------
S.meet = (t) => {
  const c1 = cue(1)[0], c2 = cue(2)[0], c3 = cue(3)[0];
  const hug = ss(prog(t, c1, at(1, 0.45))), stab = prog(t, at(1, 0.7), at(1, 0.85)), clang = c2 + 0.1, strike = at(3, 0.25), fall = prog(t, strike + 0.3, strike + 1.2);
  cam(t, { z: lerp(1, 1.25, ss(prog(t, 0, c3))) + bump(t, clang, 0.5, 0.08) + bump(t, strike, 0.5, 0.1), fx: 540, fy: 1000, shake: hit(t, clang, 0.6, 18) + hit(t, strike, 0.8, 26) });
  bg(t < c3 ? PAL.pratap : PAL.gold, noise1(t * 2), 540, 700); rays(540, 700, t, t < c3 ? 0.06 : 0.12); sun(540, 700, 160, 0.85);
  cliffFort(1060, 1120, 0.34, t); hills(1080, 120, 2201, 0.5); shamiana(540, 1230, 1.0); ground(1220);
  if (t < c3) {
    embrace(t, t < c1 ? 0 : hug, t < c2 ? stab : 1, { dagger: t > c1, shiv: t > c2 ? poseMix(POSE.idle, POSE.guard, prog(t, c2, c2 + 0.5)) : POSE.idle });
    if (t > clang) { sparks(470, 900, t, clang, 26, 4); mail(450, 800, 120, 150, 1 - prog(t, clang + 0.6, clang + 1.6)); }
    if (t > clang && t < clang + 0.4) flash(0.6 * (1 - prog(t, clang, clang + 0.4)), '220,230,255');
    chip('प्रतापगढ़  ·  10 नवंबर 1659', 540, 230, 44, prog(t, 0.3, 0.8) * (1 - prog(t, c1 - 0.3, c1)));
    if (t > c2) stamp('कवच!', 540, 380, t, clang + 0.1, { size: 110 });
  } else {
    actor(620, 1220, 2.15, t, { ...AFZAL, face: -1, rot: fall * 1.35, fa: [2.4, 1.2], sh: [-0.6, -0.4], eye2: 0.6, ph: 2 });
    actor(lerp(470, 430, prog(t, strike, strike + 0.4)), 1220, 1.7, t, { ...SHIV, face: 1, ...poseMix(POSE.guard, POSE.strike, prog(t, strike - 0.2, strike + 0.1)), eye2: 1, ph: 1 });
    if (t > strike) { slashArc(560, 860, 160, prog(t, strike, strike + 0.4)); flash(0.5 * (1 - prog(t, strike, strike + 0.4))); }
    slam('बाघनख!', 280, t, strike, 140);
    embers(t, 30, 222, 0.7 * prog(t, strike, strike + 1));
  }
};
function slashArc(x, y, r, k) { if (k <= 0 || k >= 1) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,236,190,${0.9 * (1 - k)})`; ctx.lineWidth = 16 * (1 - k) + 2; ctx.lineCap = 'round';
  for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.arc(x + i * 18, y, r - i * 6, -0.8 + k * 0.5, 0.6 + k * 0.9); ctx.stroke(); } ctx.restore(); }

// ---------- JIVA MAHALA ----------
S.jiva = (t) => {
  const c1 = cue(1)[0], leap = prog(t, at(0, 0.55), at(0, 0.75)), block = at(0, 0.78);
  cam(t, { z: lerp(1, 1.15, prog(t, 0, c1)) + bump(t, block, 0.5, 0.08), fx: 540, fy: 1000, shake: hit(t, block, 0.7, 22) });
  bg(c1 < t ? PAL.gold : PAL.battle, noise1(t * 3), 540, 700); rays(540, 700, t, 0.08); sun(540, 700, 150, 0.85);
  hills(1080, 120, 2231, 0.5); ground(1220);
  actor(820, 1220, 1.5, t, { hat: 'helmet', beard: true, face: -1, wpn: 'sword', ...poseMix(POSE.raise, POSE.strike, prog(t, at(0, 0.4), block)), lean: -0.1, ph: 4 });
  actor(260, 1230, 1.45, t, { ...SHIV, face: 1, ...POSE.guard, wpn: 'sword', eye2: 1, ph: 1 });
  actor(lerp(220, 560, ss(leap)), 1220 - Math.sin(leap * Math.PI) * 140, 1.75, t, { ...MAVLA, face: 1, ...POSE.guard, wpn: 'sword', eye2: 1, lean: 0.15, ph: 5, still: leap > 0 && leap < 1 });
  if (t > block) { sparks(700, 860, t, block, 26, 6); if (t < block + 0.4) flash(0.5 * (1 - prog(t, block, block + 0.4))); }
  chip('सैय्यद बंडा', 820, 560, 44, prog(t, at(0, 0.15), at(0, 0.3)) * (1 - prog(t, block, block + 0.3)), { color: '#ffb0a0' });
  slam('जीवा महाला', 260, t, block + 0.1, 110, { until: c1 - 0.1 });
  if (t > c1) overlay(() => quoteCard('होता जीवा, म्हणून वाचला शिवा', 300, prog(t, c1, c1 + 0.5), 64));
  if (t > c1) chip('जीवा था, इसलिए बचे शिवा', 540, 470, 44, prog(t, at(1, 0.55), at(1, 0.7)), { color: '#ffd9a0' });
};

// ---------- VICTORY + THE CLAW TODAY ----------
S.win = (t) => {
  const c1 = cue(1)[0], now = prog(t, c1 - 0.3, c1 + 0.3);
  cam(t, { z: lerp(1, 1.1, prog(t, 0, D)), shake: t < c1 ? 4 : 0 });
  if (now < 1) { ctx.save(); ctx.globalAlpha = 1 - now;
    bg(PAL.green, noise1(t * 3), 540, 700); rays(540, 700, t, 0.08); sun(540, 700, 160, 0.9);
    for (let i = 0; i < 6; i++) tree(80 + i * 190, 1220, 1.4 + (i % 2) * 0.3, t, 30 + i);
    dust(t, 0.35, 9); ground(1220);
    const run = t * 120;
    for (let i = 0; i < 8; i++) actor(-60 + i * 95 + run, 1260 + (i % 2) * 18, 0.8, t, { ...MAVLA, walk: t * 10 + i, wpn: i % 2 ? 'sword' : 'spear', fa: i % 2 ? [2.6, 0.2] : [1.5, -0.2], spearA: -1.4, lean: 0.22, ph: i, shadow: false });
    bhagwa(160 + run, 1260, 640, t);
    for (let i = 0; i < 5; i++) actor(1000 + i * 120 + run * 0.6, 1250, 0.7, t, { hat: 'helmet', face: 1, walk: t * 10 + i, lean: 0.25, ph: i + 7, shadow: false });
    ctx.restore();
    slam('स्वराज की जीत', 260, t, at(0, 0.5), 110, { until: c1 - 0.2 }); }
  if (now > 0) { ctx.save(); ctx.globalAlpha = now; bg(PAL.gold, 0, 540, 700); rays(540, 700, t, 0.12); ground(1220);
    actor(540, 1240, 1.8, t, { ...SHIV, ...POSE.raise, wpn: 'sword', eye2: 1, ph: 1 }); ctx.restore();
    inset(540, 460, 230, now); waghNakh(540, 500, 0.95, now);
    chip('माना जाता है', 540, 200, 40, prog(t, c1 + 0.2, c1 + 0.6), { color: '#ffd9a0' });
    chip('सातारा  ·  2024', 540, 740, 50, prog(t, at(1, 0.6), at(1, 0.75))); }
};

S.end = (t) => endCard(t, 'जय भवानी, जय शिवाजी!', { send: 'ये कहानी एक दोस्त को भेजिए' });
