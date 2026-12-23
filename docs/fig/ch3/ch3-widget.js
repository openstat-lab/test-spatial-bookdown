/* Chapter 3 interactive widgets: Moran scatter + map + permutation distribution. */
(function () {
  const canvas = document.getElementById('mw-scatter');
  if (!canvas) return;
  const mapCanvas = document.getElementById('mw-map');
  const histCanvas = document.getElementById('mw-hist');
  const varSel = document.getElementById('mw-var');
  const wSel = document.getElementById('mw-w');
  const nsimInput = document.getElementById('mw-nsim');
  const nsimVal = document.getElementById('mw-nsim-val');
  const runBtn = document.getElementById('mw-run');
  const statEl = document.getElementById('mw-stat');
  const infoEl = document.getElementById('mw-info');
  const histCap = document.getElementById('mw-hist-cap');

  let DATA = null;
  const state = { variable: 'crime', weight: 'nbq', nsim: 499, selected: -1, hover: -1, sims: [], obs: 0, I: 0, points: [], polys: [] };

  const VAR_LABEL = { crime: 'CRIME 犯罪率', inc: 'INC 收入', hoval: 'HOVAL 房价' };
  const W_LABEL = { nbq: 'Queen', nbr: 'Rook' };

  function mean(a) { return a.reduce((s, v) => s + v, 0) / a.length; }
  function sd(a) { const m = mean(a); return Math.sqrt(a.reduce((s, v) => s + (v - m) * (v - m), 0) / a.length); }

  function rowStandardize(nb) {
    const n = nb.length, W = Array.from({ length: n }, () => new Float64Array(n));
    for (let i = 0; i < n; i++) {
      const k = nb[i].length;
      for (const j of nb[i]) W[i][j] = 1 / k;
    }
    return W;
  }
  function matVec(W, v) {
    const n = v.length, out = new Float64Array(n);
    for (let i = 0; i < n; i++) { let s = 0; const row = W[i]; for (let j = 0; j < n; j++) s += row[j] * v[j]; out[i] = s; }
    return out;
  }
  function moranI(z, W) {
    const n = z.length, Wz = matVec(W, z);
    let num = 0, den = 0;
    for (let i = 0; i < n; i++) { num += z[i] * Wz[i]; den += z[i] * z[i]; }
    return num / den;
  }
  function shuffle(a) {
    const b = a.slice();
    for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; }
    return b;
  }
  function runPermutations() {
    const W = rowStandardize(DATA[state.weight]);
    const raw = DATA[state.variable];
    const m = mean(raw), s = sd(raw);
    const z = raw.map(v => (v - m) / s);
    state.obs = moranI(z, W); state.I = state.obs;
    const sims = [];
    for (let b = 0; b < state.nsim; b++) sims.push(moranI(shuffle(z), W));
    sims.sort((a, b) => a - b);
    state.sims = sims;
    const rank = sims.filter(v => v >= state.obs).length + 1;
    state.rank = rank;
    state.p = rank / (state.nsim + 1);
    state.pMean = mean(sims);
    state.z = z; state.W = W;
    drawAll();
  }

  function drawScatter() {
    const ctx = canvas.getContext('2d');
    const W = canvas.width, H = canvas.height, pad = { l: 52, r: 18, t: 34, b: 46 };
    ctx.clearRect(0, 0, W, H);
    const z = state.z, Wz = matVec(state.W, z);
    const xmax = Math.max(...z.map(Math.abs)) * 1.12, ymax = Math.max(...Wz.map(Math.abs)) * 1.12;
    const sx = v => pad.l + (v + xmax) / (2 * xmax) * (W - pad.l - pad.r);
    const sy = v => H - pad.b - (v + ymax) / (2 * ymax) * (H - pad.t - pad.b);
    ctx.strokeStyle = '#e5e7eb'; ctx.lineWidth = 1;
    for (let k = -2; k <= 2; k += 1) {
      ctx.beginPath(); ctx.moveTo(sx(k * xmax / 2), pad.t); ctx.lineTo(sx(k * xmax / 2), H - pad.b); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(pad.l, sy(k * ymax / 2)); ctx.lineTo(W - pad.r, sy(k * ymax / 2)); ctx.stroke();
    }
    ctx.strokeStyle = '#9ca3af'; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(pad.l, sy(0)); ctx.lineTo(W - pad.r, sy(0)); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(sx(0), pad.t); ctx.lineTo(sx(0), H - pad.b); ctx.stroke();
    let num = 0, den = 0; for (let i = 0; i < z.length; i++) { num += z[i] * Wz[i]; den += z[i] * z[i]; }
    const slope = num / den;
    ctx.strokeStyle = '#dc2626'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(sx(-xmax), sy(-slope * xmax)); ctx.lineTo(sx(xmax), sy(slope * xmax)); ctx.stroke();
    ctx.fillStyle = '#6b7280'; ctx.font = '12px "Microsoft YaHei", sans-serif';
    ctx.textAlign = 'left'; ctx.fillText('HH 高-高', pad.l + 6, pad.t + 14);
    ctx.textAlign = 'right'; ctx.fillText('LH 低-高', W - pad.r - 6, pad.t + 14);
    ctx.textAlign = 'left'; ctx.fillText('HL 高-低', pad.l + 6, H - pad.b - 8);
    ctx.textAlign = 'right'; ctx.fillText('LL 低-低', W - pad.r - 6, H - pad.b - 8);
    state.points = [];
    for (let i = 0; i < z.length; i++) {
      const x = sx(z[i]), y = sy(Wz[i]);
      state.points.push({ x, y, i });
      const hi = (i === state.hover || i === state.selected);
      ctx.beginPath(); ctx.arc(x, y, hi ? 6.5 : 4, 0, Math.PI * 2);
      ctx.fillStyle = hi ? '#f59e0b' : '#2563eb'; ctx.fill();
      if (hi) { ctx.strokeStyle = '#111827'; ctx.lineWidth = 1.5; ctx.stroke(); }
    }
    ctx.fillStyle = '#374151'; ctx.font = '13px "Microsoft YaHei", sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('标准化 ' + VAR_LABEL[state.variable] + ' (z)', (pad.l + W - pad.r) / 2, H - 12);
    ctx.save(); ctx.translate(16, (pad.t + H - pad.b) / 2); ctx.rotate(-Math.PI / 2); ctx.fillText('空间滞后 (Wz)', 0, 0); ctx.restore();
    ctx.fillStyle = '#111827'; ctx.font = 'bold 14px "Microsoft YaHei", sans-serif'; ctx.textAlign = 'left';
    ctx.fillText(`Moran 散点图：${W_LABEL[state.weight]} · I = ${state.I.toFixed(4)}`, pad.l, 22);
    statEl.textContent = `I = ${state.I.toFixed(4)}，置换均值 = ${state.pMean.toFixed(4)}，观测秩 = ${state.rank}/${state.nsim + 1}，伪 p = ${state.p.toFixed(4)}`;
  }

  function drawMap() {
    const ctx = mapCanvas.getContext('2d');
    const W = mapCanvas.width, H = mapCanvas.height, pad = 26;
    ctx.clearRect(0, 0, W, H);
    const rings = DATA.rings;
    let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
    for (const r of rings) for (const p of r) { minx = Math.min(minx, p[0]); maxx = Math.max(maxx, p[0]); miny = Math.min(miny, p[1]); maxy = Math.max(maxy, p[1]); }
    const sc = Math.min((W - 2 * pad) / (maxx - minx), (H - 2 * pad - 20) / (maxy - miny));
    const ox = (W - (maxx - minx) * sc) / 2, oy = 26 + (H - 26 - (maxy - miny) * sc) / 2;
    const tx = x => ox + (x - minx) * sc, ty = y => H - oy - (y - miny) * sc;
    const vals = DATA[state.variable];
    const lo = Math.min(...vals), hi = Math.max(...vals);
    state.polys = [];
    for (let i = 0; i < rings.length; i++) {
      const t = (vals[i] - lo) / (hi - lo || 1);
      const r = Math.round(255 - 55 * t), g = Math.round(237 - 170 * t), b = Math.round(160 - 130 * t);
      const hiLight = (i === state.hover || i === state.selected);
      const pts = rings[i].map(p => [tx(p[0]), ty(p[1])]);
      state.polys.push({ i, pts });
      ctx.beginPath();
      pts.forEach((p, k) => { if (k === 0) ctx.moveTo(p[0], p[1]); else ctx.lineTo(p[0], p[1]); });
      ctx.closePath();
      ctx.fillStyle = hiLight ? '#f59e0b' : `rgb(${r},${g},${b})`;
      ctx.fill(); ctx.strokeStyle = '#526474'; ctx.lineWidth = 0.7; ctx.stroke();
    }
    ctx.fillStyle = '#111827'; ctx.font = 'bold 14px "Microsoft YaHei", sans-serif'; ctx.textAlign = 'left';
    ctx.fillText(`${VAR_LABEL[state.variable]} 分级设色（点击社区高亮散点）`, pad, 18);
  }

  function drawHist() {
    const ctx = histCanvas.getContext('2d');
    const W = histCanvas.width, H = histCanvas.height, pad = { l: 50, r: 20, t: 26, b: 34 };
    ctx.clearRect(0, 0, W, H);
    const sims = state.sims, n = sims.length;
    const lo = Math.min(sims[0], state.obs), hi = Math.max(sims[n - 1], state.obs);
    const span = hi - lo || 1, x0 = lo - span * 0.08, x1 = hi + span * 0.08;
    const bins = 36, counts = new Array(bins).fill(0);
    for (const v of sims) { let k = Math.floor((v - x0) / (x1 - x0) * bins); if (k >= bins) k = bins - 1; if (k < 0) k = 0; counts[k]++; }
    const maxc = Math.max(...counts);
    const sx = v => pad.l + (v - x0) / (x1 - x0) * (W - pad.l - pad.r);
    const sy = c => H - pad.b - c / maxc * (H - pad.t - pad.b);
    for (let k = 0; k < bins; k++) {
      const bx = pad.l + k / bins * (W - pad.l - pad.r), bw = (W - pad.l - pad.r) / bins;
      ctx.fillStyle = '#cbd5e1'; ctx.fillRect(bx + 0.5, sy(counts[k]), bw - 1, H - pad.b - sy(counts[k]));
    }
    const xo = sx(state.obs);
    ctx.strokeStyle = '#2563eb'; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.moveTo(xo, pad.t); ctx.lineTo(xo, H - pad.b); ctx.stroke();
    const xm = sx(state.pMean);
    ctx.strokeStyle = '#dc2626'; ctx.lineWidth = 1.4; ctx.setLineDash([5, 4]); ctx.beginPath(); ctx.moveTo(xm, pad.t); ctx.lineTo(xm, H - pad.b); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = '#374151'; ctx.font = '12px "Microsoft YaHei", sans-serif'; ctx.textAlign = 'center';
    for (let k = 0; k <= 4; k++) { const v = x0 + (x1 - x0) * k / 4; ctx.fillText(v.toFixed(2), sx(v), H - 12); }
    ctx.textAlign = 'left'; ctx.fillStyle = '#2563eb'; ctx.fillText('观测 I', xo + 5, pad.t + 10);
    ctx.fillStyle = '#dc2626'; ctx.fillText('置换均值', xm - 52, pad.t + 10);
    histCap.textContent = `${state.nsim} 次随机置换的参考分布（蓝线：观测值 I = ${state.obs.toFixed(4)}；红虚线：置换均值 = ${state.pMean.toFixed(4)}）`;
  }

  function drawAll() { drawScatter(); drawMap(); drawHist(); }

  function hitScatter(evt) {
    const rect = canvas.getBoundingClientRect();
    const x = (evt.clientX - rect.left) * canvas.width / rect.width, y = (evt.clientY - rect.top) * canvas.height / rect.height;
    let best = -1, bd = 12;
    for (const p of state.points) { const d = Math.hypot(p.x - x, p.y - y); if (d < bd) { bd = d; best = p.i; } }
    return best;
  }
  function pointInPoly(x, y, pts) {
    let inside = false;
    for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) {
      const xi = pts[i][0], yi = pts[i][1], xj = pts[j][0], yj = pts[j][1];
      if (((yi > y) !== (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi)) inside = !inside;
    }
    return inside;
  }
  function hitMap(evt) {
    const rect = mapCanvas.getBoundingClientRect();
    const x = (evt.clientX - rect.left) * mapCanvas.width / rect.width, y = (evt.clientY - rect.top) * mapCanvas.height / rect.height;
    for (const poly of state.polys) { if (pointInPoly(x, y, poly.pts)) return poly.i; }
    return -1;
  }
  function showInfo(i) {
    if (i < 0) { infoEl.textContent = '悬停散点或地图查看社区'; return; }
    const raw = DATA[state.variable][i];
    infoEl.textContent = `社区 POLYID = ${DATA.ids[i]}：${VAR_LABEL[state.variable]} = ${raw}，邻居 = ${DATA[state.weight][i].map(j => DATA.ids[j]).join(', ')}`;
  }
  function setHover(i) { if (state.hover !== i) { state.hover = i; drawAll(); showInfo(i); } }
  function setSelect(i) { state.selected = (state.selected === i ? -1 : i); drawAll(); showInfo(state.selected); }

  canvas.addEventListener('mousemove', e => setHover(hitScatter(e)));
  canvas.addEventListener('mouseleave', () => setHover(-1));
  canvas.addEventListener('click', e => { const i = hitScatter(e); if (i >= 0) setSelect(i); });
  mapCanvas.addEventListener('mousemove', e => setHover(hitMap(e)));
  mapCanvas.addEventListener('mouseleave', () => setHover(-1));
  mapCanvas.addEventListener('click', e => { const i = hitMap(e); if (i >= 0) setSelect(i); });

  varSel.addEventListener('change', () => { state.variable = varSel.value; state.selected = -1; runPermutations(); });
  wSel.addEventListener('change', () => { state.weight = wSel.value; state.selected = -1; runPermutations(); });
  nsimInput.addEventListener('input', () => { state.nsim = +nsimInput.value; nsimVal.textContent = state.nsim; });
  runBtn.addEventListener('click', () => { state.nsim = +nsimInput.value; runPermutations(); });

  fetch('fig/ch3/ch3-columbus.json').then(r => r.json()).then(d => {
    DATA = d;
    runPermutations();
  }).catch(err => { statEl.textContent = '交互数据加载失败（请通过本地服务器或 GitHub Pages 打开）：' + err; });
})();
