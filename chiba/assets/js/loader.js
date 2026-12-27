/* 提灯のローディング。初回表示とサイト内のページ遷移で出す。
 * 表示は CSS アニメーションだけで消えるので、JS が止まっても画面はふさがらない。 */
(function (d) {
  var h = d.documentElement;
  h.classList.add('ld-in');
  setTimeout(function () { h.classList.remove('ld-in'); }, 900);
  d.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || a.target === '_blank' || a.hasAttribute('download') || a.origin !== location.origin) return;
    if (a.pathname === location.pathname && a.search === location.search) return;
    h.classList.remove('ld-in');
    h.classList.add('ld-out');
    setTimeout(function () { h.classList.remove('ld-out'); }, 4000);
  });
  window.addEventListener('pageshow', function (e) { if (e.persisted) h.classList.remove('ld-out', 'ld-in'); });
})(document);
