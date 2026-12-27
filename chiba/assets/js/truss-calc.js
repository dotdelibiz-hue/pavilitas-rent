/* トラス本数の計算ツール（商品ページ用）
   products.js で truss: true の商品の詳細ページに、図つきの計算フォームを出す。
   フランジ式300角トラス：直線 1.8m・1.5m・0.3m、角には 30×30×30cm のコーナーブロックが必要。 */
(function () {
  var P = window.PRODUCTS || [];
  var id = new URLSearchParams(location.search).get('id');
  var p = P.filter(function (x) { return x.id === id; })[0];
  if (!p || !p.truss) return;
  var pd = document.getElementById('pd');
  if (!pd) return;

  var U = 0.3, PIECES = [[1.8, 6, '#16317a'], [1.5, 5, '#3f6fd8'], [0.3, 1, '#e3b530']];
  /* 長さ n×0.3m を、なるべく少ない本数の直線トラスで作る */
  function split(n) {
    var best = [0], how = [null];
    for (var i = 1; i <= n; i++) {
      best[i] = Infinity;
      PIECES.forEach(function (pc, k) { if (pc[1] <= i && best[i - pc[1]] + 1 < best[i]) { best[i] = best[i - pc[1]] + 1; how[i] = k; } });
    }
    var out = []; for (var j = n; j > 0; j -= PIECES[how[j]][1]) out.push(how[j]);
    return out.sort(function (a, b) { return a - b; });
  }
  var snap = function (m) { return Math.max(2, Math.round(m / U)); };
  var fmt = function (n) { return (n * U).toFixed(1).replace(/\.0$/, '') + 'm'; };

  var css = '.tc{border:1px solid #dfe4ef;border-radius:14px;padding:22px;margin:0 0 56px;background:#fff}' +
    '.tc h2{font-size:20px;margin:0 0 6px}.tc .lead{font-size:13px;color:#5b6478;margin:0 0 16px}' +
    '.tc form{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:end;margin-bottom:16px}.tc label{font-size:13px;display:grid;gap:4px}' +
    '.tc input,.tc select{font:inherit;padding:8px 10px;border:1px solid #cfd6e4;border-radius:8px;width:110px}.tc select{width:auto}' +
    '.tc .wrapv{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,2fr);gap:22px;align-items:start}' +
    '.tc svg{width:100%;height:auto;background:#f6f8fc;border-radius:10px}' +
    '.tc table{width:100%;border-collapse:collapse;font-size:14px}.tc td,.tc th{padding:7px 6px;border-bottom:1px solid #eef1f6;text-align:left}' +
    '.tc td.n{text-align:right;font-weight:700}.tc .sw{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}' +
    '.tc .note{font-size:12px;color:#5b6478;margin-top:10px;line-height:1.7}' +
    '@media (max-width:640px){.tc .wrapv{grid-template-columns:1fr}.tc input{width:96px}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var box = document.createElement('section');
  box.className = 'wrap tc'; box.id = 'truss-calc';
  box.innerHTML = '<h2>トラスの本数を計算する</h2>' +
    '<p class="lead">組みたい大きさを入れると、必要な直線トラスとコーナーブロックの数を図で確認できます。長さは0.3m単位に合わせて計算します。</p>' +
    '<form onsubmit="return false"><label>形<select id="tc-type"><option value="gate">ゲート（門型）</option><option value="box">四角いフレーム</option></select></label>' +
    '<label>幅（m）<input id="tc-w" type="number" step="0.3" min="1.2" max="15" value="5.1"></label>' +
    '<label>高さ（m）<input id="tc-h" type="number" step="0.3" min="1.2" max="6" value="3.6"></label>' +
    '<label id="tc-dl" style="display:none">奥行（m）<input id="tc-d" type="number" step="0.3" min="1.2" max="15" value="3.0"></label></form>' +
    '<div class="wrapv"><div id="tc-svg"></div><div><table id="tc-tbl"></table><p class="note" id="tc-note"></p></div></div>';
  pd.parentNode.insertBefore(box, pd.nextSibling);

  function draw() {
    var type = document.getElementById('tc-type').value;
    document.getElementById('tc-dl').style.display = type === 'box' ? '' : 'none';
    var w = snap(+document.getElementById('tc-w').value || 5.1), h = snap(+document.getElementById('tc-h').value || 3.6), d = snap(+document.getElementById('tc-d').value || 3);
    var leg = split(h - 1), beam = split(w - 2), beamD = split(d - 2);
    var legs = type === 'box' ? 4 : 2, corners = legs;
    var cnt = [0, 0, 0];
    var add = function (arr, times) { arr.forEach(function (k) { cnt[k] += times; }); };
    add(leg, legs);
    if (type === 'box') { add(beam, 2); add(beamD, 2); } else add(beam, 1);

    /* 正面図（ゲートは正面、フレームは正面＋奥行の数値） */
    var S = 46, pad = 34, W = w * U * S, H = h * U * S, man = 1.7 * S;
    var vw = W + pad * 2 + man * 0.7 + 20, vh = Math.max(H, man) + pad * 2 + 18, gy = vh - pad;
    var sx = pad, svg = '';
    var seg = function (x, y, len, vertical, k) {
      var c = PIECES[k][2], t = U * S;
      return vertical ? '<rect x="' + x + '" y="' + (y - len) + '" width="' + t + '" height="' + len + '" fill="' + c + '" stroke="#fff" stroke-width="1.5"/>'
        : '<rect x="' + x + '" y="' + y + '" width="' + len + '" height="' + t + '" fill="' + c + '" stroke="#fff" stroke-width="1.5"/>';
    };
    var t = U * S;
    [sx, sx + W - t].forEach(function (x) {
      var y = gy; leg.slice().reverse().forEach(function (k) { var L = PIECES[k][1] * t; svg += seg(x, y, L, true, k); y -= L; });
      svg += '<rect x="' + x + '" y="' + (gy - H) + '" width="' + t + '" height="' + t + '" fill="#333" stroke="#fff" stroke-width="1.5"/>';
      svg += '<rect x="' + (x - 4) + '" y="' + (gy - 3) + '" width="' + (t + 8) + '" height="4" fill="#777"/>';
    });
    var bx = sx + t; beam.forEach(function (k) { var L = PIECES[k][1] * t; svg += seg(bx, gy - H, L, false, k); bx += L; });
    /* 人（身長170cm）を横に置いて大きさの目安にする */
    var mx = sx + W + 26, hs = man;
    svg += '<g fill="#8a93a6"><circle cx="' + (mx + hs * 0.13) + '" cy="' + (gy - hs + hs * 0.075) + '" r="' + hs * 0.075 + '"/>' +
      '<rect x="' + (mx + hs * 0.05) + '" y="' + (gy - hs * 0.84) + '" width="' + hs * 0.16 + '" height="' + hs * 0.4 + '" rx="' + hs * 0.05 + '"/>' +
      '<rect x="' + (mx + hs * 0.055) + '" y="' + (gy - hs * 0.47) + '" width="' + hs * 0.065 + '" height="' + hs * 0.47 + '" rx="3"/>' +
      '<rect x="' + (mx + hs * 0.14) + '" y="' + (gy - hs * 0.47) + '" width="' + hs * 0.065 + '" height="' + hs * 0.47 + '" rx="3"/></g>' +
      '<text x="' + (mx + hs * 0.13) + '" y="' + (gy + 14) + '" font-size="11" text-anchor="middle" fill="#5b6478">身長170cm</text>';
    svg += '<line x1="0" y1="' + gy + '" x2="' + vw + '" y2="' + gy + '" stroke="#b9c1d2"/>';
    svg += '<text x="' + (sx + W / 2) + '" y="' + (gy - H - 10) + '" font-size="13" text-anchor="middle" fill="#16317a" font-weight="700">幅 ' + fmt(w) + '</text>';
    svg += '<text x="' + (sx + W / 2) + '" y="' + (gy - H / 2) + '" font-size="13" text-anchor="middle" fill="#16317a" font-weight="700">高さ ' + fmt(h) + (type === 'box' ? '／奥行 ' + fmt(d) : '') + '</text>';
    document.getElementById('tc-svg').innerHTML = '<svg viewBox="0 0 ' + vw.toFixed(0) + ' ' + vh.toFixed(0) + '" role="img" aria-label="トラスの組み上がりイメージ">' + svg + '</svg>';

    var rows = PIECES.map(function (pc, k) { return cnt[k] ? '<tr><td><span class="sw" style="background:' + pc[2] + '"></span>直線トラス ' + pc[0] + 'm</td><td class="n">' + cnt[k] + '本</td></tr>' : ''; }).join('');
    rows += '<tr><td><span class="sw" style="background:#333"></span>コーナーブロック 30×30×30cm</td><td class="n">' + corners + '個</td></tr>';
    rows += '<tr><td><span class="sw" style="background:#777"></span>ベースプレート（脚の下）</td><td class="n">' + legs + '枚</td></tr>';
    rows += '<tr><th>直線トラスの合計</th><td class="n">' + (cnt[0] + cnt[1] + cnt[2]) + '本</td></tr>';
    document.getElementById('tc-tbl').innerHTML = rows;
    document.getElementById('tc-note').innerHTML = '仕上がりの外寸は 幅' + fmt(w) + '×高さ' + fmt(h) + (type === 'box' ? '×奥行' + fmt(d) : '') + 'です（0.3m単位）。' +
      'フランジ式は角にコーナーブロックが必要です。バナーの取り付け、重り（ウエイト）、設営スタッフはご相談ください。在庫を超える本数は提携先から手配できる場合があります。表示はあくまで目安で、会場の条件によって変わります。';
  }
  ['tc-type', 'tc-w', 'tc-h', 'tc-d'].forEach(function (k) { var el = document.getElementById(k); el.addEventListener('input', draw); el.addEventListener('change', draw); });
  draw();
})();
