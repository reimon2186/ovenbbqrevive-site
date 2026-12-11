"""Builds the booking page (book.html): oven picker with drawings + Trafft booking step."""
import re

# Only the website's own colours: black, white, orange and the two peaches.
INK = '#000'
GLASS = '#feebdb'
PEACH = '#fdd1ad'
ORANGE = '#fe5b26'


def door(x, y, w, h, num=None, grill=False):
    """Oven door: white door, orange handle bar, peach glass. grill=True draws grill bars instead of glass."""
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
         f'<line x1="{x+8}" y1="{y+7}" x2="{x+w-8}" y2="{y+7}" stroke="{ORANGE}" stroke-width="4" stroke-linecap="round"/>')
    gy, gh = y + 14, max(h - 21, 5)
    s += f'<rect x="{x+7}" y="{gy}" width="{w-14}" height="{gh}" rx="3" fill="{GLASS}"/>'
    if False and grill:
        for i in range(1, 4):
            lx = x + 7 + (w - 14) * i / 4
            s += f'<line x1="{lx:.1f}" y1="{gy+3}" x2="{lx:.1f}" y2="{gy+gh-3}" stroke="{ORANGE}" stroke-width="1.5" stroke-opacity=".55"/>'
    if num is not None:
        cx, cy = x + w - 10, y + h - 9
        s += (f'<circle cx="{cx}" cy="{cy}" r="7.5" fill="{ORANGE}"/>'
              f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="11" font-weight="700" fill="#000" font-family="Arial">{num}</text>')
    return s


def cabinet(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{INK}" stroke-width="3"/>'


def knob_strip(x, y, w):
    """Ordinary oven controls: two knobs and a small clock."""
    return (f'<circle cx="{x+13}" cy="{y}" r="4" fill="{INK}"/>'
            f'<circle cx="{x+w-13}" cy="{y}" r="4" fill="{INK}"/>'
            f'<rect x="{x+w/2-11}" y="{y-4}" width="22" height="8" rx="2" fill="{INK}"/>')


def touch_strip(x, y, w):
    """Combi microwave controls: a wide display and a row of touch buttons, no knobs."""
    n = 3 if w >= 95 else 2
    dw = min(34, w - 2 * (9 + n * 8) - 6)
    s = f'<rect x="{x+w/2-dw/2}" y="{y-5}" width="{dw}" height="10" rx="2" fill="{INK}"/>'
    for i in range(n):
        s += f'<rect x="{x+9+i*8}" y="{y-3}" width="6" height="6" rx="1" fill="{PEACH}" stroke="{INK}" stroke-width="1"/>'
        s += f'<rect x="{x+w-9-n*8+2+i*8}" y="{y-3}" width="6" height="6" rx="1" fill="{PEACH}" stroke="{INK}" stroke-width="1"/>'
    return s


def builtin_single(x, y, w, h):
    return cabinet(x, y, w, h) + knob_strip(x, y + 11, w) + door(x + 7, y + 22, w - 14, h - 29)


def combi(x, y, w, h):
    return cabinet(x, y, w, h) + touch_strip(x, y + 11, w) + door(x + 7, y + 22, w - 14, h - 29)


def svg(body):
    return f'<svg viewBox="0 0 160 140" role="img" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def range_cooker(doors):
    body = ''
    body += f'<path d="M14 30 L146 30 L136 16 L24 16 Z" fill="{GLASS}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    for cx in (42, 66, 94, 118):
        body += f'<ellipse cx="{cx}" cy="23" rx="8" ry="3.5" fill="none" stroke="{INK}" stroke-width="2"/>'
    body += f'<rect x="10" y="30" width="140" height="98" rx="5" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    for kx in range(24, 140, 16):
        body += f'<circle cx="{kx}" cy="39" r="3.2" fill="{INK}"/>'
    body += f'<rect x="16" y="128" width="10" height="6" fill="{INK}"/><rect x="134" y="128" width="10" height="6" fill="{INK}"/>'
    if doors == 2:
        body += door(17, 48, 60, 74, 1) + door(82, 48, 61, 74, 2)
    elif doors == 3:
        # left: grill on top, oven below; right: tall fan oven
        body += door(17, 48, 60, 26, 1, grill=True) + door(17, 78, 60, 44, 2) + door(82, 48, 61, 74, 3)
    else:
        # left: grill on top, oven below; right: top oven, fan oven below
        body += (door(17, 48, 60, 26, 1, grill=True) + door(17, 78, 60, 44, 2)
                 + door(82, 48, 61, 26, 3) + door(82, 78, 61, 44, 4))
    return svg(body)


DRAW = {
    # built-in single: about 60 x 60 cm, so drawn near square
    'single': svg(builtin_single(30, 22, 100, 96)),
    # double: about 60 x 90 cm, small top oven/grill, bigger oven below, one set of controls
    'double': svg(cabinet(40, 6, 84, 128) + knob_strip(40, 17, 84) + door(47, 28, 70, 36, grill=True) + door(47, 68, 70, 60)),
    # two separate singles stacked, each with its own controls
    'two_singles': svg(builtin_single(48, 4, 64, 64) + builtin_single(48, 72, 64, 64)),
    # compact combi (NEFF style): about 60 x 45 cm, wider than tall, touch controls
    'combi': svg(combi(26, 32, 108, 78)),
    # combi above a single, same width
    'single_combi': svg(combi(42, 4, 76, 57) + builtin_single(42, 64, 76, 72)),
    'range2': range_cooker(2),
    'range3': range_cooker(3),
    'range4': range_cooker(4),
}

SERVICES = [
    # id, key, name, price, time, how to spot it
    (4, 'single', 'Single oven', 70, 'about 1½ hours',
     'One oven door. Built into your kitchen units, under the hob or at eye level.'),
    (5, 'double', 'Double oven', 90, 'about 2 hours',
     'One appliance with two doors: a small top oven or grill and a bigger oven below, with one set of controls.'),
    (6, 'two_singles', 'Two single ovens', 130, 'about 2½ hours',
     'Two separate full-size ovens, each with its own controls. Stacked or side by side.'),
    (7, 'combi', 'Combi microwave oven', 65, 'about 1 hour',
     'Shorter than a normal oven (wider than it is tall). Oven and microwave in one, with touch buttons instead of knobs.'),
    (8, 'single_combi', 'Single oven + combi microwave', 120, 'about 2 hours',
     'A short combi microwave stacked above a normal oven. Two appliances, each with its own controls.'),
    (9, 'range2', 'Range cooker, 2 doors', 150, 'about 3 hours',
     'Freestanding, hob on top. Two ovens side by side. Hob clean included.'),
    (10, 'range3', 'Range cooker, 3 doors', 175, 'about 3½ hours',
     'Freestanding, hob on top. Grill and oven on the left, tall oven on the right. Hob clean included.'),
    (11, 'range4', 'Range cooker, 4 doors', 200, 'about 4 hours',
     'Freestanding, hob on top. Grill and oven on the left, two more ovens on the right. Hob clean included.'),
]


def card(s):
    sid, key, name, price, time, hint = s
    return f'''                    <button type="button" class="oven-card" data-service="{sid}" data-name="{name}" data-price="{price}" data-key="{key}">
                        <span class="oven-pic">{DRAW[key]}</span>
                        <span class="oven-name">{name}</span>
                        <span class="oven-price">£{price}</span>
                        <span class="oven-hint">{hint}</span>
                        <span class="oven-pick">Choose this</span>
                    </button>'''


built = '\n'.join(card(s) for s in SERVICES[:5])
ranges = '\n'.join(card(s) for s in SERVICES[5:])

CSS = '''    <style>
      .book-main{max-width:1080px;margin:0 auto;padding:32px 16px 60px;font-family:Montserrat,Arial,sans-serif;color:#000}
      .book-main h1{text-align:center;font-size:clamp(26px,4vw,40px);margin:0 0 10px}
      .book-intro{text-align:center;font-size:17px;line-height:1.6;color:#333;max-width:720px;margin:0 auto 14px}
      .book-points{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 20px;list-style:none;padding:0;margin:0 0 26px;font-weight:600;font-size:15px}
      .book-points li:before{content:"\\2713";color:#fe5b26;font-weight:800;margin-right:6px}
      #step1{text-align:center;max-width:1014px;margin:0 auto}
      #step1 .not-sure{text-align:left}
      .step-label{display:inline-block;background:#fe5b26;color:#000;font-weight:700;font-size:13px;letter-spacing:.5px;border-radius:20px;padding:4px 12px;margin-bottom:8px}
      .book-main h2{font-size:clamp(21px,3vw,28px);margin:0 0 6px}
      .step-sub{margin:0 0 18px;color:#333;line-height:1.5}
      .oven-group{text-align:center;margin:0 0 14px;font-size:17px;color:#000;font-weight:700}
      .oven-grid{display:grid;grid-template-columns:repeat(auto-fit,190px);justify-content:center;gap:16px;margin-bottom:30px}
      .oven-card{display:flex;flex-direction:column;align-items:center;text-align:center;background:#fff;border:1px solid #fdd1ad;border-radius:10px;padding:16px 14px 18px;cursor:pointer;font-family:inherit;color:inherit;transition:border-color .15s,box-shadow .15s,transform .15s}
      .oven-card:hover,.oven-card:focus-visible{border-color:#fe5b26;box-shadow:0 4px 0 #fe5b26;transform:translateY(-2px);outline:none}
      .oven-pic{width:100%;max-width:150px;aspect-ratio:160/140;display:block;margin-bottom:8px}
      .oven-pic svg{width:100%;height:100%;display:block}
      .oven-name{font-weight:700;font-size:17px;line-height:1.25;min-height:2.5em;display:flex;align-items:center}
      .oven-price{font-weight:800;font-size:22px;color:#fe5b26;margin:4px 0 6px}
      .oven-hint{font-size:14px;line-height:1.45;color:#333;flex:1}
      .oven-pick{margin-top:14px;display:inline-block;background:#fe5b26;color:#000;font-weight:700;border-radius:10px;padding:.7rem 1.2rem;font-size:15px;line-height:1}
      .not-sure{background:#feebdb;border-radius:10px;padding:20px 22px;margin:4px 0 30px}
      .not-sure h3{margin:0 0 10px;font-size:19px}
      .not-sure ul{margin:0;padding-left:20px;line-height:1.6}
      .not-sure li{margin-bottom:6px}
      .not-sure .wa{display:inline-block;margin-top:12px;background:#fe5b26;color:#000;font-weight:700;text-decoration:none;border-radius:10px;padding:.8rem 1.2rem;line-height:1.2}
      #step2[hidden]{display:none}
      #step2{scroll-margin-top:170px}
      .chosen{display:flex;align-items:center;gap:14px;background:#fff;border:1px solid #fe5b26;border-radius:10px;padding:10px 14px;margin:0 0 16px}
      .chosen-pic{width:76px;flex:none}
      .chosen-pic svg{width:100%;height:auto;display:block}
      .chosen-text{flex:1;line-height:1.35}
      .chosen-text strong{display:block;font-size:18px}
      .chosen-text span{color:#fe5b26;font-weight:800;font-size:18px}
      .change-btn{background:#fff;border:1px solid #000;color:#000;border-radius:10px;padding:8px 14px;font-weight:700;cursor:pointer;font-family:inherit;font-size:15px}
      .book-frame{background:#fff;border-radius:10px;overflow:hidden;border:1px solid #fdd1ad}
      .book-frame iframe{display:block;width:100%;height:1000px;border:0}
      .sheet-bar{display:none}
      @media (max-width:767px){
        .oven-grid{grid-template-columns:repeat(2,minmax(0,160px));gap:14px}
        .oven-card{padding:14px 10px 16px}
        .oven-pic{max-width:118px}
        .oven-grid>.oven-card:last-child:nth-child(odd){grid-column:1/-1;justify-self:center;width:calc(50% - 7px);max-width:160px}
        .oven-name{font-size:15px}
        .oven-hint{font-size:13px}
        .oven-pick{font-size:14px;padding:.65rem 1rem}
        /* on phones the booking step opens full screen, so only one thing scrolls */
        #step2.sheet-open{position:fixed;inset:0;z-index:30000;background:#fff;display:flex;flex-direction:column}
        #step2.sheet-open .chosen,#step2.sheet-open .step-label,#step2.sheet-open h2{display:none}
        #step2.sheet-open .sheet-bar{display:flex;align-items:center;gap:10px;padding:10px 12px;border-bottom:1px solid #fdd1ad;background:#feebdb;flex:none}
        .sheet-bar button{background:#fff;border:1px solid #000;color:#000;border-radius:10px;padding:7px 12px;font-weight:700;font-size:15px;font-family:inherit}
        .sheet-bar .sheet-title{flex:1;font-weight:700;font-size:15px;line-height:1.25}
        .sheet-bar .sheet-title span{color:#fe5b26}
        #step2.sheet-open .book-frame{flex:1;border-radius:0;border:0;box-shadow:none}
        #step2.sheet-open .book-frame iframe{height:100%}
        body.sheet-lock{overflow:hidden}
      }
      .book-help{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin-top:30px}
      .book-help div{background:#feebdb;border-radius:10px;padding:20px}
      .book-help h2{font-size:19px;margin:0 0 8px}
      .book-help p{margin:0;line-height:1.55;color:#333}
      .book-help a{color:#fe5b26;font-weight:700}
    </style>'''

MAIN = f'''        <main class="book-main">
            <h1>Book your oven clean online</h1>
            <p class="book-intro">Pick the picture that looks like your oven, then choose a day. It takes a couple of minutes, and we'll give you a ring when we're on the way. <span class="jan-note">Booking for January? Use code <strong>JAN10</strong> for £10 off.</span></p>
            <ul class="book-points">
                <li>Fixed prices, however dirty</li>
                <li>No deposit</li>
                <li>Cash or card on the day</li>
                <li>Over 190 five-star reviews</li>
            </ul>

            <section id="step1" aria-labelledby="step1-title">
                <span class="step-label">STEP 1 OF 2</span>
                <h2 id="step1-title">Which one looks like your oven?</h2>
                <p class="step-sub">Tap the picture that matches. Prices are fixed, however dirty it is.</p>

                <p class="oven-group">Built-in ovens (fitted into your kitchen units)</p>
                <div class="oven-grid">
{built}
                </div>

                <p class="oven-group">Range cookers (freestanding, wide, hob on top)</p>
                <div class="oven-grid">
{ranges}
                </div>

                <div class="not-sure">
                    <h3>Not sure which one you've got?</h3>
                    <ul>
                        <li><strong>Double oven or single + combi?</strong> If there are two control panels (one on each part), it's a <strong>single oven + combi microwave</strong>. If one control panel works both doors, it's a <strong>double oven</strong>.</li>
                        <li><strong>Double oven or range cooker?</strong> A range cooker stands on its own, is wider (usually 90 to 110cm) and has the hob on top. A double oven is fitted into your kitchen units.</li>
                        <li><strong>Range cooker:</strong> count the oven doors on the front, including the grill door. Don't count a storage drawer at the bottom.</li>
                        <li><strong>Hob or extractor?</strong> You can add those on the next step.</li>
                    </ul>
                    <a class="wa" href="https://wa.me/447592463745?text=Hi%2C%20here%27s%20a%20photo%20of%20my%20oven.%20Which%20one%20should%20I%20book%3F">Still not sure? WhatsApp us a photo</a>
                </div>
            </section>

            <section id="step2" hidden aria-labelledby="step2-title">
                <div class="sheet-bar">
                    <button type="button" class="change-btn" data-change>&larr; Back</button>
                    <div class="sheet-title"><span class="sheet-name"></span> &middot; <span class="sheet-price"></span></div>
                </div>
                <span class="step-label">STEP 2 OF 2</span>
                <h2 id="step2-title">Add a hob or extractor, then pick your day</h2>
                <div class="chosen">
                    <div class="chosen-pic"></div>
                    <div class="chosen-text">You chose<strong class="chosen-name"></strong><span class="chosen-price"></span></div>
                    <button type="button" class="change-btn" data-change>Change</button>
                </div>
                <div class="book-frame">
                    <iframe id="booking-frame" title="Booking form" src="about:blank" loading="eager" allow="payment"></iframe>
                </div>
            </section>

            <div class="book-help">
                <div>
                    <h2>Barbecue cleaning or repairs?</h2>
                    <p>Barbecues vary a lot, so we price them by make and model. Text a photo to <a href="tel:+447592463745">07592 463745</a> or <a href="contactus">send us a message</a> and we'll quote you the same day.</p>
                </div>
                <div>
                    <h2>Oven not working?</h2>
                    <p>For repairs, see <a href="oven-repairs">oven repairs</a> or call <a href="tel:+447592463745">07592 463745</a>. Ramon will look at the model and get back to you with a price.</p>
                </div>
                <div>
                    <h2>Rather talk to someone?</h2>
                    <p>Call <a href="tel:+447592463745">07592 463745</a>. We're out on jobs during the day, so if we miss you, we'll call you back.</p>
                </div>
            </div>
        </main>
        <script>
        (function () {{
          var BASE = 'https://ovenbbqrevive.trafft.com/booking?service=';
          var step1 = document.getElementById('step1');
          var step2 = document.getElementById('step2');
          var frame = document.getElementById('booking-frame');
          var phone = window.matchMedia('(max-width: 767px)');
          var current = null;

          function open(card) {{
            current = card;
            var name = card.dataset.name, price = '£' + card.dataset.price;
            step2.querySelector('.chosen-name').textContent = name;
            step2.querySelector('.chosen-price').textContent = price;
            step2.querySelector('.sheet-name').textContent = name;
            step2.querySelector('.sheet-price').textContent = price;
            step2.querySelector('.chosen-pic').innerHTML = card.querySelector('.oven-pic').innerHTML;
            frame.src = BASE + card.dataset.service;
            step2.hidden = false;
            if (phone.matches) {{
              step2.classList.add('sheet-open');
              document.body.classList.add('sheet-lock');
            }} else {{
              step1.hidden = true;
              step2.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
            }}
            try {{ history.pushState({{ service: card.dataset.service }}, '', '#' + card.dataset.key); }} catch (e) {{}}
          }}

          function close(fromHistory) {{
            step2.hidden = true;
            step2.classList.remove('sheet-open');
            document.body.classList.remove('sheet-lock');
            step1.hidden = false;
            frame.src = 'about:blank';
            if (current) current.focus({{ preventScroll: true }});
            step1.scrollIntoView({{ block: 'start' }});
            if (!fromHistory) {{ try {{ history.pushState(null, '', location.pathname); }} catch (e) {{}} }}
          }}

          document.querySelectorAll('.oven-card').forEach(function (card) {{
            card.addEventListener('click', function () {{ open(card); }});
          }});
          document.querySelectorAll('[data-change]').forEach(function (b) {{
            b.addEventListener('click', function () {{ close(false); }});
          }});
          // the phone's back button closes the booking step instead of leaving the page
          window.addEventListener('popstate', function () {{ if (!step2.hidden) close(true); }});
          // open straight to an oven if the link has one, e.g. /book#double
          var pre = location.hash && document.querySelector('.oven-card[data-key="' + location.hash.slice(1) + '"]');
          if (pre) open(pre);
        }})();
        </script>
'''

s = open('book.html').read()
s = re.sub(r'    <style>.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
s = re.sub(r'        <main class="book-main">.*?</main>\n', lambda m: MAIN, s, count=1, flags=re.S)
open('book.html', 'w').write(s)
print('ok', len(s))
