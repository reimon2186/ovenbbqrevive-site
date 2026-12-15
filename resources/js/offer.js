// £10 off pop-up: asks for an email, then shows the code and a booking link straight away.
// The email goes to MailerLite (group "Pop-up signups"). If they haven't booked within
// 24 hours, MailerLite sends one reminder. /booked moves bookers to "Booked online",
// which takes them out of the reminder.
(function () {
  var CODE = 'JAN10';
  var OFFER_END = new Date('2027-01-16T00:00:00Z'); // switches itself off after 15 January (UK)
  var BOOK_URL = '/book';
  var SIGNUP_URL = 'https://assets.mailerlite.com/jsonp/2868882/forms/206865238723658781/subscribe';

  if (new Date() >= OFFER_END) {
    document.addEventListener('DOMContentLoaded', function () {
      document.querySelectorAll('.jan-note').forEach(function (el) { el.remove(); });
    });
    return;
  }

  var onBookPage = /^\/book(\.html)?\/?$/.test(location.pathname);
  var onBookedPage = /^\/booked(\.html)?\/?$/.test(location.pathname);

  function store(key, val) {
    try {
      if (val === undefined) return window.localStorage.getItem(key);
      window.localStorage.setItem(key, val);
    } catch (e) { return null; }
  }

  // Booking page note: only people who signed up see the code there.
  function bookNote() {
    document.querySelectorAll('.jan-note').forEach(function (el) {
      if (store('rvEmail')) {
        el.innerHTML = 'Your code <span class="code">' + CODE + '</span> takes £10 off. Enter it when you pick your date.';
      } else {
        el.remove();
      }
    });
  }

  var css = '' +
    '.jan-pop-bg{position:fixed;inset:0;background:rgba(0,0,0,.6);z-index:20000;display:flex;align-items:center;justify-content:center;padding:20px;opacity:0;transition:opacity .25s}' +
    '.jan-pop-bg.show{opacity:1}' +
    '.jan-pop{background:#fff;border-radius:16px;width:100%;max-width:340px;overflow:hidden;text-align:center;font-family:Montserrat,Arial,sans-serif;position:relative;box-shadow:0 24px 60px rgba(0,0,0,.4);transform:scale(.92);transition:transform .25s}' +
    '.jan-pop-bg.show .jan-pop{transform:scale(1)}' +
    '.jan-head{background:#fe5b26;color:#fff;padding:26px 20px 20px}' +
    '.jan-head .jan-tag{display:inline-block;background:#fff;color:#fe5b26;font-size:12px;font-weight:800;letter-spacing:1px;text-transform:uppercase;padding:4px 10px;border-radius:20px;margin-bottom:10px}' +
    '.jan-head .jan-big{display:block;font-size:54px;font-weight:800;line-height:1;letter-spacing:-1px}' +
    '.jan-head .jan-sub{display:block;font-size:18px;font-weight:700;margin-top:6px}' +
    '.jan-main{padding:20px 20px 16px}' +
    '.jan-pop p{margin:0 0 14px;font-size:15px;line-height:1.45;color:#000}' +
    '.jan-pop form{margin:0}' +
    '.jan-pop input[type=email]{display:block;width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:12px 14px;border:2px solid #fdd1ad;border-radius:8px;margin:0 0 10px;background:#fffaf6;color:#000;text-align:center}' +
    '.jan-pop input[type=email]:focus{outline:none;border-color:#fe5b26}' +
    '.jan-pop .jan-book,.jan-pop button.jan-go{display:block;width:100%;box-sizing:border-box;border:0;cursor:pointer;font-family:inherit;background:#fe5b26;color:#fff;text-decoration:none;font-weight:800;font-size:17px;padding:14px;border-radius:8px;margin-bottom:8px}' +
    '.jan-pop button.jan-go[disabled]{opacity:.7;cursor:default}' +
    '.jan-pop .jan-code{display:inline-block;border:2px dashed #fe5b26;background:#feebdb;color:#000;font-size:26px;font-weight:800;letter-spacing:3px;padding:10px 20px;border-radius:8px;margin:0 0 4px;cursor:pointer}' +
    '.jan-pop .jan-copy{display:block;font-size:13px;color:#000;margin:0 0 12px;min-height:18px}' +
    '.jan-pop .jan-call{display:block;color:#000;font-weight:700;text-decoration:none;font-size:15px;padding:6px}' +
    '.jan-pop .jan-small{font-size:11px;color:#555;margin:8px 0 0}' +
    '.jan-pop .jan-small a{color:#555}' +
    '.jan-pop .jan-err{font-size:14px;color:#fe5b26;margin:0 0 10px;display:none}' +
    '.jan-pop .jan-x{position:absolute;top:6px;right:8px;background:none;border:0;font-size:28px;line-height:1;color:#fff;cursor:pointer;padding:4px 8px}' +
    '@media (min-width:768px){.jan-pop{max-width:385px}.jan-head{padding:30px 24px 22px}.jan-head .jan-tag{font-size:13px}.jan-head .jan-big{font-size:62px}.jan-head .jan-sub{font-size:20px}.jan-main{padding:22px 24px 18px}.jan-pop p{font-size:16px}.jan-pop input[type=email]{font-size:17px;padding:13px 14px}.jan-pop .jan-book,.jan-pop button.jan-go{font-size:18px;padding:15px}.jan-pop .jan-code{font-size:29px}.jan-pop .jan-call{font-size:16px}.jan-pop .jan-small{font-size:12px}}' +
    '';

  function addCss() {
    var style = document.createElement('style');
    style.textContent = css;
    document.head.appendChild(style);
  }

  function codeView() {
    return '' +
      '<p>Enter this code when you book.</p>' +
      '<div class="jan-code" title="Tap to copy">' + CODE + '</div>' +
      '<span class="jan-copy" aria-live="polite">Tap the code to copy it</span>' +
      '<a class="jan-book" href="' + BOOK_URL + '">Book online</a>' +
      '<a class="jan-call" href="tel:+447592463745">or call 07592 463745</a>' +
      '<p class="jan-small">Ends 15<sup>th</sup> January. Works on any oven or range cooker clean. One per customer.</p>';
  }

  function sendSignup(email) {
    var body = new URLSearchParams();
    body.append('fields[email]', email);
    body.append('ml-submit', '1');
    body.append('anticsrf', 'true');
    // no-cors: we don't need the reply, the code is shown either way
    try {
      return fetch(SIGNUP_URL, { method: 'POST', mode: 'no-cors', body: body }).catch(function () {});
    } catch (e) { return Promise.resolve(); }
  }

  function wireCode(box) {
    var code = box.querySelector('.jan-code');
    var msg = box.querySelector('.jan-copy');
    if (!code) return;
    code.addEventListener('click', function () {
      try {
        navigator.clipboard.writeText(CODE).then(function () { msg.textContent = 'Copied!'; });
      } catch (e) { /* older browsers: they can still read it */ }
    });
  }

  var popShown = false;
  function showPopup() {
    if (popShown || onBookPage || onBookedPage) return;
    if (store('rvEmail')) return; // already signed up
    var last = Number(store('janPopSeen') || 0);
    if (Date.now() - last < 3 * 86400000) return; // at most once every 3 days
    popShown = true;
    store('janPopSeen', String(Date.now()));

    var bg = document.createElement('div');
    bg.className = 'jan-pop-bg';
    bg.innerHTML =
      '<div class="jan-pop" role="dialog" aria-modal="true" aria-labelledby="jan-pop-title">' +
      '<button type="button" class="jan-x" aria-label="Close">&times;</button>' +
      '<div class="jan-head">' +
      '<span class="jan-tag">Special offer</span>' +
      '<span class="jan-big" id="jan-pop-title">£10 OFF</span>' +
      '<span class="jan-sub">your oven clean</span>' +
      '</div>' +
      '<div class="jan-main">' +
      '<p>Enter your email to get your code.</p>' +
      '<form novalidate>' +
      '<input type="email" name="email" placeholder="Your email address" autocomplete="email" required aria-label="Email address">' +
      '<p class="jan-err">Please check your email address.</p>' +
      '<button type="submit" class="jan-go">Get my code</button>' +
      '</form>' +
      '<a class="jan-call" href="tel:+447592463745">or call 07592 463745</a>' +
      '<p class="jan-small">We\'ll only email you about this offer. Unsubscribe any time. <a href="/privacypolicy">Privacy policy</a></p>' +
      '</div>' +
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

    var form = bg.querySelector('form');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var input = form.querySelector('input');
      var email = (input.value || '').trim();
      var err = form.querySelector('.jan-err');
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
        err.style.display = 'block';
        input.focus();
        return;
      }
      err.style.display = 'none';
      form.querySelector('button').disabled = true;
      store('rvEmail', email);
      sendSignup(email);
      var body = bg.querySelector('.jan-main');
      body.innerHTML = codeView();
      wireCode(body);
    });

    document.body.appendChild(bg);
    requestAnimationFrame(function () { bg.classList.add('show'); });
  }

  function init() {
    if (onBookPage) { bookNote(); return; }
    if (onBookedPage) return;
    addCss();
    // show after 12 seconds, or when a desktop visitor moves to leave the page
    setTimeout(showPopup, 12000);
    document.addEventListener('mouseout', function (e) {
      if (!e.relatedTarget && e.clientY <= 0) showPopup();
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
