/* フェスのレンタル〇〇 ロゴの横スクロール帯（イベントHPのスポンサー・後援欄に貼る）
 * 使い方：<div data-fesrent></div><script src="https://rent.pavilitas.co.jp/chiba/assets/js/sponsor-slider.js" defer></script>
 * data-fesrent="chiba,yokohama" のように地域IDを書くと、その地域を先頭に並べます。
 */
(function () {
  var ITEMS = /*ITEMS*/[];
  var css = '.fesrent{overflow:hidden;padding:14px 0;-webkit-mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}' +
    '.fesrent-t{display:flex;gap:40px;width:max-content;animation:fesrent 60s linear infinite}.fesrent:hover .fesrent-t{animation-play-state:paused}' +
    '.fesrent a{display:block;flex:none;background:#fff;border-radius:6px;padding:8px 14px}.fesrent img{height:28px;width:auto;display:block}' +
    '@keyframes fesrent{to{transform:translateX(-50%)}}@media (prefers-reduced-motion:reduce){.fesrent-t{animation:none;flex-wrap:wrap;width:auto}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  document.querySelectorAll('[data-fesrent]').forEach(function (el) {
    var first = (el.getAttribute('data-fesrent') || '').split(',').filter(Boolean);
    var list = ITEMS.slice().sort(function (a, b) {
      var ia = first.findIndex(function (k) { return a.href.indexOf('fes-' + k + '.html') > -1; });
      var ib = first.findIndex(function (k) { return b.href.indexOf('fes-' + k + '.html') > -1; });
      return (ia < 0 ? 999 : ia) - (ib < 0 ? 999 : ib);
    });
    var html = list.map(function (i) { return '<a href="' + i.href + '" target="_blank" rel="noopener" title="' + i.n + '"><img src="' + i.img + '" alt="' + i.n + '" loading="lazy"></a>'; }).join('');
    el.className += ' fesrent'; el.innerHTML = '<div class="fesrent-t">' + html + html + '</div>';
  });
})();
