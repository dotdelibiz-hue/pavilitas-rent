/* GA4 イベント計測（見積追加・見積依頼・問い合わせ・カード決済・メール/電話クリック・コラムCTA） */
(function () {
  if (typeof gtag !== 'function') return;
  var page = document.body.getAttribute('data-page') || '';
  function ev(name, p) { try { gtag('event', name, p || {}); } catch (e) {} }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-add]');
    if (t) {
      var q = t.getAttribute('data-qty-from') ? document.querySelector(t.getAttribute('data-qty-from')) : null;
      ev('add_to_cart', { currency: 'JPY', items: [{ item_id: t.getAttribute('data-add'), quantity: q ? (parseInt(q.value, 10) || 1) : 1 }], page_type: page });
      return;
    }
    if (e.target.closest('#pay')) {
      var w = window.__quote || {};
      ev('begin_checkout', { currency: 'JPY', value: w.total || 0, items: (w.ids || []).map(function (id) { return { item_id: id, quantity: (w.o || {})[id] }; }) });
      return;
    }
    var a = e.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href');
    if (/^mailto:/.test(h)) ev('contact_click', { method: 'email', page_type: page });
    else if (/^tel:/.test(h)) ev('contact_click', { method: 'tel', page_type: page });
    else if (page === 'column' && a.closest('.btn, .pgrid, .ccard')) ev('column_cta', { link_url: h, article: location.pathname.split('/').pop() });
  }, true);
  document.addEventListener('submit', function (e) {
    var f = e.target;
    if (f.id === 'qform') { var w = window.__quote || {}; ev('generate_lead', { form: 'quote', currency: 'JPY', value: w.total || 0, items_count: (w.ids || []).length }); }
    else if (f.id === 'cform') ev('generate_lead', { form: 'contact' });
  }, true);
  if (page === 'thanks' || /thanks\.html/.test(location.pathname)) {
    if (/paid=1/.test(location.search)) ev('purchase', { currency: 'JPY', transaction_id: 'komoju-' + Date.now() });
    else ev('lead_complete', {});
  }
})();
