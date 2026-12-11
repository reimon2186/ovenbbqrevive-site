// January offer: one-off pop-up. Switches itself off at OFFER_END.
(function () {
  var OFFER_END = new Date('2027-01-01T00:00:00Z'); // midnight UK time, 31 Dec -> 1 Jan
  var CODE = 'JAN10';
  var BOOK_URL = '/book';
  if (new Date() >= OFFER_END) {
    document.addEventListener('DOMContentLoaded', function () {
      document.querySelectorAll('.jan-note').forEach(function (el) { el.remove(); });
    });
    return;
  }

  var onBookPage = /^\/book\/?$/.test(location.pathname);

  function store(kind, key, val) {
    try {
      var s = kind === 'local' ? window.localStorage : window.sessionStorage;
      if (val === undefined) return s.getItem(key);
      s.setItem(key, val);
    } catch (e) { return null; }
  }

  var css = '' +
    '.jan-pop-bg{position:fixed;inset:0;background:rgba(0,0,0,.55);z-index:20000;display:flex;align-items:center;justify-content:center;padding:16px;opacity:0;transition:opacity .25s}' +
    '.jan-pop-bg.show{opacity:1}' +
    '.jan-pop{background:#fff;border-radius:14px;max-width:420px;width:100%;padding:30px 26px 24px;text-align:center;font-family:Montserrat,Arial,sans-serif;position:relative;box-shadow:0 20px 50px rgba(0,0,0,.3);border-top:8px solid #fe5b26}' +
    '.jan-pop h2{margin:0 0 10px;font-size:24px;line-height:1.25;color:#222}' +
    '.jan-pop p{margin:0 0 14px;font-size:16px;line-height:1.5;color:#444}' +
    '.jan-pop .jan-code{display:inline-block;border:2px dashed #fe5b26;background:#feebdb;color:#222;font-size:22px;font-weight:800;letter-spacing:3px;padding:8px 18px;border-radius:8px;margin:2px 0 16px}' +
    '.jan-pop .jan-book{display:block;background:#fe5b26;color:#fff;text-decoration:none;font-weight:700;font-size:18px;padding:14px;border-radius:8px;margin-bottom:10px}' +
    '.jan-pop .jan-call{display:block;color:#fe5b26;font-weight:700;text-decoration:none;font-size:16px;padding:6px}' +
    '.jan-pop .jan-small{font-size:12px;color:#888;margin:12px 0 0}' +
    '.jan-pop .jan-x{position:absolute;top:8px;right:10px;background:none;border:0;font-size:26px;color:#999;cursor:pointer;padding:4px 8px}' +
    '';
  var style = document.createElement('style');
  style.textContent = css;
  document.head.appendChild(style);

  var popShown = false;
  function showPopup() {
    if (popShown || onBookPage) return;
    var last = Number(store('local', 'janPopSeen') || 0);
    if (Date.now() - last < 3 * 86400000) return; // at most once every 3 days
    popShown = true;
    store('local', 'janPopSeen', String(Date.now()));

    var bg = document.createElement('div');
    bg.className = 'jan-pop-bg';
    bg.innerHTML =
      '<div class="jan-pop" role="dialog" aria-modal="true" aria-labelledby="jan-pop-title">' +
      '<button type="button" class="jan-x" aria-label="Close">&times;</button>' +
      '<h2 id="jan-pop-title">Start the new year with a spotless oven</h2>' +
      '<p>We\'re taking January bookings now. Use this code when you book online for <strong>£10 off</strong> any oven clean.</p>' +
      '<div class="jan-code">' + CODE + '</div>' +
      '<a class="jan-book" href="' + BOOK_URL + '">Book online in 2 minutes</a>' +
      '<a class="jan-call" href="tel:+447592463745">or call 07592 463745</a>' +
      '<p class="jan-small">Book by 31 December. Fixed prices, no deposit.</p>' +
      '</div>';
    function close() {
      bg.classList.remove('show');
      setTimeout(function () { bg.remove(); }, 250);
      document.removeEventListener('keydown', onKey);
    }
    function onKey(e) { if (e.key === 'Escape') close(); }
    bg.addEventListener('click', function (e) { if (e.target === bg) close(); });
    bg.querySelector('.jan-x').addEventListener('click', close);
    document.addEventListener('keydown', onKey);
    document.body.appendChild(bg);
    requestAnimationFrame(function () { bg.classList.add('show'); });
  }

  function init() {
    if (onBookPage) return;
    // show after 12 seconds, or when a desktop visitor moves to leave the page
    setTimeout(showPopup, 12000);
    document.addEventListener('mouseout', function (e) {
      if (!e.relatedTarget && e.clientY <= 0) showPopup();
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
