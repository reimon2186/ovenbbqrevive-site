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
        s += f'<rect x="{x+9+i*8}" y="{y-3}" width="6" height="6" rx="1" fill="{INK}"/>'
        s += f'<rect x="{x+w-9-n*8+2+i*8}" y="{y-3}" width="6" height="6" rx="1" fill="{INK}"/>'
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


def premium_range():
    """Premium range (Wolf, Mercury, Falcon...): heavier build, big knobs, towel rail, chunky handles."""
    body = ''
    body += f'<path d="M12 28 L148 28 L139 14 L21 14 Z" fill="{GLASS}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    for cx in (40, 64, 96, 120):
        body += f'<ellipse cx="{cx}" cy="21" rx="8" ry="3.5" fill="none" stroke="{INK}" stroke-width="2"/>'
    body += f'<rect x="8" y="28" width="144" height="100" rx="5" fill="#fff" stroke="{INK}" stroke-width="3.5"/>'
    # large knobs with peach rims
    for kx in range(22, 146, 17):
        body += f'<circle cx="{kx}" cy="39" r="5.2" fill="{PEACH}" stroke="{INK}" stroke-width="2"/>'
    # towel rail
    body += f'<line x1="14" y1="51" x2="146" y2="51" stroke="{ORANGE}" stroke-width="4" stroke-linecap="round"/>'
    body += f'<line x1="18" y1="47" x2="18" y2="51" stroke="{INK}" stroke-width="2"/><line x1="142" y1="47" x2="142" y2="51" stroke="{INK}" stroke-width="2"/>'
    # two big doors with chunky bar handles
    for x, w in ((15, 76), (96, 49)):
        body += f'<rect x="{x}" y="57" width="{w}" height="65" rx="4" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
        body += f'<rect x="{x+6}" y="61" width="{w-12}" height="5" rx="2.5" fill="{INK}"/>'
        body += f'<rect x="{x+7}" y="71" width="{w-14}" height="45" rx="3" fill="{GLASS}"/>'
    body += f'<rect x="12" y="128" width="14" height="7" fill="{INK}"/><rect x="134" y="128" width="14" height="7" fill="{INK}"/>'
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
    'premium': premium_range(),
}

# ---------------- barbecue drawings ----------------
def bbq_gas(burners):
    w = 64 + burners * 8          # wider barbecue for more burners
    x = 80 - w / 2
    b = ''
    # side shelves
    b += f'<rect x="{x-22}" y="64" width="22" height="6" rx="2" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<rect x="{x+w}" y="64" width="22" height="6" rx="2" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    # hood
    b += f'<path d="M{x} 64 L{x} 40 Q{x} 22 {x+18} 22 L{x+w-18} 22 Q{x+w} 22 {x+w} 40 L{x+w} 64 Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    b += f'<rect x="{x+10}" y="30" width="{w-20}" height="22" rx="4" fill="{GLASS}"/>'
    b += f'<line x1="{x+14}" y1="57" x2="{x+w-14}" y2="57" stroke="{ORANGE}" stroke-width="4" stroke-linecap="round"/>'
    # control panel with one knob per burner
    b += f'<rect x="{x}" y="64" width="{w}" height="16" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    gap = w / (burners + 1)
    for i in range(burners):
        b += f'<circle cx="{x+gap*(i+1):.1f}" cy="72" r="4.2" fill="{ORANGE}" stroke="{INK}" stroke-width="1.5"/>'
    # cart
    b += f'<rect x="{x+4}" y="80" width="{w-8}" height="38" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="80" y1="82" x2="80" y2="116" stroke="{INK}" stroke-width="2"/>'
    b += f'<rect x="{x+10}" y="86" width="{w/2-16}" height="26" rx="2" fill="{GLASS}"/>'
    b += f'<rect x="{86}" y="86" width="{w/2-16}" height="26" rx="2" fill="{GLASS}"/>'
    b += f'<circle cx="{x+12}" cy="124" r="6" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<circle cx="{x+w-12}" cy="124" r="6" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    return svg(b)


def bbq_portable(burners):
    w = 70 + burners * 10
    x = 80 - w / 2
    b = ''
    b += f'<path d="M{x} 80 L{x} 58 Q{x} 40 {x+20} 40 L{x+w-20} 40 Q{x+w} 40 {x+w} 58 L{x+w} 80 Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    b += f'<rect x="{x+12}" y="48" width="{w-24}" height="18" rx="4" fill="{GLASS}"/>'
    b += f'<line x1="{x+16}" y1="72" x2="{x+w-16}" y2="72" stroke="{ORANGE}" stroke-width="4" stroke-linecap="round"/>'
    b += f'<rect x="{x}" y="80" width="{w}" height="16" rx="3" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    gap = w / (burners + 1)
    for i in range(burners):
        b += f'<circle cx="{x+gap*(i+1):.1f}" cy="88" r="4.2" fill="{ORANGE}" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<line x1="{x+10}" y1="96" x2="{x+4}" y2="112" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    b += f'<line x1="{x+w-10}" y1="96" x2="{x+w-4}" y2="112" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    return svg(b)


def bbq_kettle():
    """Classic Weber-style kettle: domed lid with top handle and vent, round bowl, three legs, ash catcher, two wheels."""
    b = ''
    # legs, ash catcher and wheels behind the bowl
    b += f'<line x1="60" y1="92" x2="44" y2="126" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
    b += f'<line x1="100" y1="92" x2="116" y2="126" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
    b += f'<line x1="80" y1="98" x2="80" y2="128" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
    b += f'<ellipse cx="80" cy="112" rx="26" ry="5" fill="{PEACH}" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<circle cx="44" cy="127" r="6" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<circle cx="116" cy="127" r="6" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<circle cx="80" cy="129" r="2.5" fill="{INK}"/>'
    # bowl
    b += f'<path d="M36 60 L124 60 A44 40 0 0 1 80 100 A44 40 0 0 1 36 60 Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    b += f'<path d="M48 66 L112 66 A34 26 0 0 1 80 90 A34 26 0 0 1 48 66 Z" fill="{GLASS}"/>'
    # bowl side handles
    b += f'<rect x="26" y="62" width="12" height="5" rx="2.5" fill="{INK}"/><rect x="122" y="62" width="12" height="5" rx="2.5" fill="{INK}"/>'
    # lid
    b += f'<path d="M38 58 A42 38 0 0 1 122 58 Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    b += f'<path d="M50 54 A31 26 0 0 1 110 54 Z" fill="{GLASS}"/>'
    b += f'<rect x="34" y="56" width="92" height="6" rx="3" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    # top handle and vent
    b += f'<line x1="70" y1="11" x2="70" y2="22" stroke="{INK}" stroke-width="3"/><line x1="90" y1="11" x2="90" y2="22" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="64" y1="10" x2="96" y2="10" stroke="{ORANGE}" stroke-width="5.5" stroke-linecap="round"/>'
    b += f'<circle cx="101" cy="34" r="4" fill="{PEACH}" stroke="{INK}" stroke-width="2"/>'
    return svg(b)


def bbq_kamado():
    b = ''
    b += f'<rect x="20" y="66" width="24" height="5" rx="2" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<rect x="116" y="66" width="24" height="5" rx="2" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<line x1="58" y1="108" x2="50" y2="130" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    b += f'<line x1="102" y1="108" x2="110" y2="130" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    b += f'<ellipse cx="80" cy="70" rx="36" ry="44" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<path d="M44 70 A36 44 0 0 1 116 70 Z" fill="{GLASS}" stroke="none"/>'
    b += f'<line x1="44" y1="70" x2="116" y2="70" stroke="{INK}" stroke-width="3"/>'
    b += f'<rect x="72" y="22" width="16" height="7" rx="2" fill="{INK}"/>'
    b += f'<line x1="70" y1="58" x2="90" y2="58" stroke="{ORANGE}" stroke-width="4" stroke-linecap="round"/>'
    b += f'<rect x="72" y="92" width="16" height="8" rx="2" fill="{PEACH}" stroke="{INK}" stroke-width="1.5"/>'
    return svg(b)


def bbq_pellet():
    b = ''
    b += f'<rect x="22" y="40" width="26" height="36" rx="3" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<rect x="27" y="46" width="16" height="7" rx="1.5" fill="{INK}"/>'
    b += f'<path d="M48 80 L48 58 Q48 38 70 38 L120 38 Q142 38 142 58 L142 80 Z" fill="{GLASS}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    b += f'<line x1="64" y1="70" x2="126" y2="70" stroke="{ORANGE}" stroke-width="4" stroke-linecap="round"/>'
    b += f'<rect x="48" y="80" width="94" height="14" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="56" y1="94" x2="56" y2="126" stroke="{INK}" stroke-width="3"/><line x1="134" y1="94" x2="134" y2="126" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="56" y1="112" x2="134" y2="112" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<circle cx="134" cy="126" r="5" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    return svg(b)


def bbq_smoker():
    b = ''
    b += f'<line x1="58" y1="114" x2="50" y2="132" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    b += f'<line x1="102" y1="114" x2="110" y2="132" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    b += f'<rect x="52" y="44" width="56" height="72" rx="4" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<path d="M52 46 Q52 14 80 14 Q108 14 108 46 Z" fill="{GLASS}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    b += f'<line x1="72" y1="28" x2="88" y2="28" stroke="{ORANGE}" stroke-width="4" stroke-linecap="round"/>'
    b += f'<rect x="66" y="76" width="28" height="26" rx="3" fill="{GLASS}" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<line x1="72" y1="82" x2="88" y2="82" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/>'
    return svg(b)


def bbq_builtin(burners):
    """Stainless grill head set into an outdoor-kitchen counter, doors below."""
    w = 60 + burners * 9
    x = 80 - w / 2
    b = ''
    b += f'<rect x="10" y="74" width="140" height="56" rx="3" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<rect x="6" y="68" width="148" height="8" rx="2" fill="{PEACH}" stroke="{INK}" stroke-width="2.5"/>'
    for dx in (16, 82):
        b += f'<rect x="{dx}" y="82" width="62" height="42" rx="2" fill="{GLASS}" stroke="{INK}" stroke-width="2"/>'
        b += f'<line x1="{dx+24}" y1="88" x2="{dx+38}" y2="88" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    b += f'<path d="M{x} 68 L{x} 40 Q{x} 22 {x+18} 22 L{x+w-18} 22 Q{x+w} 22 {x+w} 40 L{x+w} 68 Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    b += f'<rect x="{x+10}" y="30" width="{w-20}" height="18" rx="4" fill="{GLASS}"/>'
    b += f'<line x1="{x+14}" y1="53" x2="{x+w-14}" y2="53" stroke="{ORANGE}" stroke-width="4" stroke-linecap="round"/>'
    gap = w / (burners + 1)
    for i in range(burners):
        b += f'<circle cx="{x+gap*(i+1):.1f}" cy="61" r="3.8" fill="{ORANGE}" stroke="{INK}" stroke-width="1.5"/>'
    return svg(b)


BBQ_DRAW = {'kettle': bbq_kettle(), 'kamado': bbq_kamado(), 'pellet': bbq_pellet(), 'smoker': bbq_smoker()}
for n in range(1, 7):
    BBQ_DRAW[f'gas{n}'] = bbq_gas(n)
for n in (1, 2):
    BBQ_DRAW[f'portable{n}'] = bbq_portable(n)
for n in range(3, 7):
    BBQ_DRAW[f'builtin{n}'] = bbq_builtin(n)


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
    (12, 'premium', 'Premium range cooker', 250, 'about 4 hours',
     'Wolf, Mercury, Falcon, La Cornue, Lacanche, Officine Gullo, ILVE, Steel, Viking and similar. Any number of doors. Hob clean included.'),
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
ranges = '\n'.join(card(s) for s in SERVICES[5:8])
premium = '\n'.join(card(s) for s in SERVICES[8:])

import json, sys
sys.path.insert(0, '.')
import bbq_data
BBQ_JSON = json.dumps({
    'bands': {k: {'label': v[0], 'price': v[1], 'service': v[2]} for k, v in bbq_data.BANDS.items()},
    'gasBand': bbq_data.GAS_BAND,
    'builtinBand': bbq_data.BUILTIN_BAND,
    'models': bbq_data.M,
    'otherBrands': bbq_data.OTHER_BRANDS,
    'pics': BBQ_DRAW,
}, separators=(',', ':')).replace('</', '<\\/')

CSS = '''    <style>
      .book-main{max-width:1080px;margin:0 auto;padding:0 16px;font-family:Montserrat,Arial,sans-serif;color:#000;background:#feebdb;box-shadow:0 0 0 100vmax #feebdb;clip-path:inset(0 -100vmax)}
      main.book-main h1{text-align:center;color:#fe5b26;font-size:clamp(24px,1.2rem + 2.2vw,42px)!important;line-height:1.15;margin:0 0 14px}
      .book-intro .code{color:#fe5b26;font-weight:800}
      .wa-icon{width:24px;height:24px;flex:none}
      .bbq-book .wa-icon{background:#fff;border-radius:50%;padding:2px;box-sizing:content-box}
      .bbq-book{align-items:center;gap:10px}
      .open-inner{max-width:760px;margin:0 auto;padding:0 clamp(16px,6vw,56px)}
      #bbq .not-sure.band-open{text-align:center}
      #bbq .not-sure .wa{width:fit-content;max-width:100%;box-sizing:border-box;margin:14px auto 0;text-align:left}
      #bbq .not-sure.band-open .bbq-pick{max-width:none}
      .band{background:var(--band);box-shadow:0 0 0 100vmax var(--band);clip-path:inset(0 -100vmax);padding:clamp(32px,5vw,60px) 0}
      .band-hero{--band:#fffaf6;padding-top:clamp(40px,6vw,76px);margin-bottom:clamp(28px,4vw,44px)}
      .band-help{--band:#feebdb;margin-top:0}
      .band-open{--band:#fffaf6;margin-top:clamp(36px,5vw,64px)}
      main.book-main .book-intro{text-align:center;font-size:clamp(15px,0.8rem + 0.45vw,18px)!important;line-height:1.6;color:#000;max-width:720px;margin:0 auto 24px;padding:0 clamp(8px,4vw,28px)}
      .book-points{display:grid;grid-template-columns:repeat(4,max-content);justify-content:center;gap:10px 28px;list-style:none;padding:0;margin:0 auto;font-weight:600;font-size:clamp(14px,0.75rem + 0.3vw,16px)}
      .book-points li{width:auto!important;margin:0!important;padding:0!important;white-space:nowrap;text-align:left}
      @media (max-width:900px){.book-points{grid-template-columns:repeat(2,max-content);gap:10px 32px}}
      @media (max-width:520px){.book-points{grid-template-columns:max-content}}
      .book-points li:before{content:"\\2713";color:#fe5b26;font-weight:800;margin-right:6px}
      #step1{text-align:center;max-width:1014px;margin:0 auto}
      #step1 .not-sure{text-align:left}
      .step-label{display:inline-block;background:#fe5b26;color:#fff;font-weight:700;font-size:13px;letter-spacing:.5px;border-radius:20px;padding:4px 12px;margin-bottom:8px}
      .book-main h2{font-size:clamp(21px,3vw,28px);margin:0 0 6px}
      .step-sub{margin:0 0 18px;color:#333;line-height:1.5}
      .oven-group{text-align:center;margin:0 0 14px;font-size:17px;color:#000;font-weight:700}
      .oven-grid{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;margin-bottom:30px}
      .oven-grid>.oven-card{width:190px;box-sizing:border-box}
      .oven-card{display:flex;flex-direction:column;align-items:center;text-align:center;background:#fff;border:1px solid #fdd1ad;border-radius:10px;padding:16px 14px 18px;cursor:pointer;font-family:inherit;color:inherit;transition:border-color .15s,box-shadow .15s,transform .15s}
      .oven-card:hover,.oven-card:focus-visible{border-color:#fe5b26;outline:none}
      .oven-card:hover .oven-pick,.oven-card:focus-visible .oven-pick{background:rgba(254,91,38,.78)}
      .oven-pick{transition:background .15s}
      .oven-pic{width:100%;max-width:150px;aspect-ratio:160/140;display:block;margin-bottom:8px}
      .oven-pic svg{width:100%;height:100%;display:block}
      .oven-name{font-weight:700;font-size:17px;line-height:1.25;min-height:2.5em;display:flex;align-items:center}
      .oven-price{font-weight:800;font-size:22px;color:#fe5b26;margin:4px 0 6px}
      .oven-hint{font-size:14px;line-height:1.45;color:#333;flex:1}
      .oven-pick{margin-top:14px;display:inline-block;background:#fe5b26;color:#fff;font-weight:700;border-radius:10px;padding:.7rem 1.2rem;font-size:15px;line-height:1}
      .not-sure{border-radius:0}
      .not-sure h3{font-size:clamp(19px,1rem + 0.5vw,24px)!important;color:#fe5b26}
      .not-sure h3{margin:0 0 10px;font-size:19px}
      .not-sure ul{margin:0;padding-left:20px;line-height:1.6}
      .not-sure li{margin-bottom:6px}
      .not-sure .wa{display:inline-flex;align-items:center;gap:10px;margin-top:12px;background:#feebdb;color:#000;border:1px solid #fe5b26;transition:background .15s;font-weight:700;text-decoration:none;border-radius:10px;padding:.8rem 1.2rem;line-height:1.2}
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
        .oven-grid{flex-direction:column;align-items:center;gap:14px}
        .oven-grid>.oven-card{width:100%;max-width:340px;padding:16px 16px 18px}
        .oven-pic{max-width:140px}
        .oven-name{min-height:0}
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
      .what-tabs{display:flex;justify-content:center;gap:12px;margin:0 0 22px}
      .what-tabs button{font-family:inherit;font-size:17px;font-weight:700;background:#fff;color:#000;border:1px solid #fe5b26;border-radius:10px;padding:.85rem 1.6rem;cursor:pointer}
      .what-tabs button[aria-selected=true]{background:#fe5b26;color:#fff}
      #bbq{text-align:center;max-width:760px;margin:0 auto}
      #bbq[hidden],#step1[hidden]{display:none}
      .finder{background:#fff;border:1px solid #fdd1ad;border-radius:10px;padding:20px;text-align:left;margin:0 0 22px}
      .finder label{display:block;font-weight:700;margin:0 0 8px}
      .finder input,.finder select{width:100%;box-sizing:border-box;font-family:inherit;font-size:16px;color:#000;background:#fff;border:1px solid #000;border-radius:10px;padding:.8rem .9rem}
      .finder input:focus,.finder select:focus{outline:2px solid #fe5b26;outline-offset:1px}
      .finder-row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
      .finder-or{text-align:center;color:#333;margin:16px 0 12px;font-size:15px}
      .bbq-results{list-style:none;margin:8px 0 0;padding:0;border:1px solid #fdd1ad;border-radius:10px;max-height:280px;overflow:auto}
      .bbq-results:empty{display:none}
      .bbq-results li button{display:flex;justify-content:space-between;gap:10px;width:100%;text-align:left;background:#fff;border:0;border-bottom:1px solid #feebdb;padding:.75rem .9rem;font-family:inherit;font-size:15px;color:#000;cursor:pointer}
      .bbq-results li button:hover,.bbq-results li button:focus{background:#feebdb;outline:none}
      .bbq-results li button span{color:#fe5b26;font-weight:700;white-space:nowrap}
      .bbq-results .none{padding:.75rem .9rem;color:#333;font-size:15px}
      .bbq-pick{display:grid;grid-template-columns:repeat(3,minmax(0,160px));justify-content:center;gap:10px;margin:10px 0 4px}
      .bbq-pick button{font-family:inherit;font-size:15px;font-weight:700;background:#fff;color:#000;border:1px solid #fdd1ad;border-radius:10px;padding:.65rem 1rem;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:4px}
      .bbq-pick button svg{width:74px;height:65px}
      .bbq-pick button[aria-pressed=true],.bbq-pick button:hover{border-color:#fe5b26;}
      .bbq-pick.bbq-burners{grid-template-columns:repeat(6,56px)}
      .bbq-pick.bbq-burners.four{grid-template-columns:repeat(4,56px)}
      .bbq-burners button{padding:.7rem 0}
      .bbq-result{background:#fff;border:1px solid #fe5b26;border-radius:10px;padding:20px;margin:0 0 22px}
      .bbq-result .oven-pic{margin:0 auto 6px;max-width:170px}
      .bbq-result h3{margin:4px 0 2px;font-size:20px}
      .bbq-result .bbq-meta{color:#333;margin:0 0 4px}
      .bbq-result .oven-price{display:block}
      .bbq-note{font-size:14px;color:#333;line-height:1.5;margin:0 auto 14px;max-width:460px}
      .bbq-options{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:14px 0 4px;text-align:center}
      .bbq-opt{border:1px solid #fdd1ad;border-radius:10px;padding:16px 14px;display:flex;flex-direction:column;align-items:center}
      .bbq-opt-main{border-color:#fe5b26}
      .bbq-opt h4{margin:0;font-size:17px}
      .bbq-opt .bbq-note{flex:1}
      .bbq-book.bbq-book-alt{background:#fff;color:#000;border:1px solid #fdd1ad}
      .bbq-book:hover{background:rgba(254,91,38,.78)}
      .not-sure .wa:hover{background:#fff}
      .bbq-book.bbq-book-alt:hover{background:#fff;border-color:#fe5b26}
      .bbq-again:hover,.bbq-back:hover{border-color:#fe5b26}
      .bbq-book{display:inline-flex;justify-content:center;transition:background .15s,border-color .15s;background:#fe5b26;color:#fff;font-weight:700;border:0;border-radius:10px;padding:.85rem 1.4rem;font-size:16px;font-family:inherit;text-decoration:none;cursor:pointer}
      .bbq-again{display:block;margin:12px auto 0;background:#fff;border:1px solid #fdd1ad;transition:border-color .15s;border-radius:10px;color:#000;font-weight:700;font-family:inherit;font-size:15px;padding:.75rem 1.1rem;cursor:pointer}
      .bbq-result{position:relative}
      .bbq-back{display:block;margin:0 0 8px;background:#fff;border:1px solid #fdd1ad;transition:border-color .15s;border-radius:10px;color:#000;font-weight:700;font-family:inherit;font-size:16px;padding:.6rem 1rem;cursor:pointer}
      .hidden{display:none!important}
      .bbq-season{background:#feebdb;border-radius:10px;padding:14px 16px;margin:12px 0 4px;text-align:left;font-size:15px;line-height:1.5}
      .bbq-season p{margin:0}
      .bbq-season p+p{margin-top:6px}
      .bbq-req{border:1px solid #fe5b26;border-radius:10px;padding:18px 16px;margin:14px 0 4px;text-align:left}
      .bbq-req h4{margin:0 0 4px;font-size:17px}
      .bbq-req .req-for{margin:0 0 12px;font-size:14px;color:#333}
      .bbq-req form{display:grid;grid-template-columns:1fr 1fr;gap:10px}
      .bbq-req label{display:flex;flex-direction:column;gap:4px;font-size:14px;font-weight:700}
      .bbq-req label.full{grid-column:1/-1}
      .bbq-req input,.bbq-req textarea{font:inherit;font-weight:400;font-size:16px;border:1px solid #fdd1ad;border-radius:8px;padding:.65rem .75rem;background:#fff;color:#000;width:100%;box-sizing:border-box}
      .bbq-req input:focus,.bbq-req textarea:focus{outline:none;border-color:#fe5b26}
      .bbq-req textarea{min-height:84px;resize:vertical}
      .bbq-req .bbq-book{grid-column:1/-1;justify-self:center}
      .bbq-req .req-msg{grid-column:1/-1;margin:0;font-size:14px}
      .bbq-req .req-done{margin:0;font-size:15px;line-height:1.5}
      @media (max-width:600px){.bbq-req form{grid-template-columns:1fr}}
      @media (max-width:767px){
        .what-tabs button{font-size:16px;padding:.8rem 1.1rem}
        .finder{padding:16px}
        .finder-row{grid-template-columns:1fr}
        .bbq-options{grid-template-columns:1fr}
        .bbq-pick button svg{width:60px;height:53px}
        .bbq-pick{grid-template-columns:repeat(2,minmax(0,150px))}
        .bbq-pick.bbq-burners{grid-template-columns:repeat(3,64px)}
        .bbq-pick.bbq-burners.four{grid-template-columns:repeat(4,64px)}
      }
      .book-help{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0}
      .book-help>div{border-left:2px solid #fdd1ad}
      .book-help>div:first-child{border-left:0}
      @media (max-width:720px){
        .book-help{grid-template-columns:minmax(0,420px);justify-content:center}
        .book-help>div{border-left:0;border-top:2px solid #fdd1ad;padding:22px 6px!important}
        .book-help>div:first-child{border-top:0;padding-top:0!important}
        .book-help>div:last-child{padding-bottom:0!important}
      }
      .book-help>div{box-sizing:border-box;text-align:center;padding:0 clamp(12px,2.5vw,32px)}
      .book-help h2{font-size:clamp(16px,0.8rem + 0.6vw,20px)!important;margin:0 0 8px;white-space:nowrap}
      .book-help p{margin:0;line-height:1.55;color:#000;font-size:clamp(14px,0.75rem + 0.3vw,16px)}
      .book-help a{color:#fe5b26;font-weight:700}
      .book-help a.plain{color:#000;font-weight:400}
    </style>'''

SCRIPT = r'''        <script>
        (function () {
          var BASE = 'https://ovenbbqrevive.trafft.com/booking?service=';
          var WA = 'https://wa.me/447592463745?text=';
          var WA_ICON = '<svg class="wa-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z" fill="#25D366"/><path d="M9.1 7.2c.3-.3.8-.3 1 0l1.3 1.5c.3.3.3.7 0 1l-.6.7c.6 1.3 1.6 2.3 2.9 2.9l.7-.6c.3-.3.7-.3 1 0l1.5 1.3c.3.3.3.7 0 1l-.8.8c-.6.6-1.5.8-2.3.4-2.6-1.2-4.6-3.2-5.8-5.8-.4-.8-.2-1.7.4-2.3z" fill="#fff"/></svg>';
          var step1 = document.getElementById('step1');
          var bbq = document.getElementById('bbq');
          var step2 = document.getElementById('step2');
          var frame = document.getElementById('booking-frame');
          var phone = window.matchMedia('(max-width: 767px)');
          var tabs = document.querySelectorAll('.what-tabs button');
          var active = step1, current = null;

          // ---------- switching between "An oven" and "A barbecue" ----------
          function showTab(id) {
            active = document.getElementById(id);
            step1.hidden = id !== 'step1';
            bbq.hidden = id !== 'bbq';
            tabs.forEach(function (t) { t.setAttribute('aria-selected', t.dataset.tab === id ? 'true' : 'false'); });
          }
          tabs.forEach(function (t) { t.addEventListener('click', function () { showTab(t.dataset.tab); }); });

          // ---------- booking step (Trafft) ----------
          function open(item) {
            current = item.focusEl || null;
            step2.querySelector('.chosen-name').textContent = item.name;
            step2.querySelector('.chosen-price').textContent = item.price;
            step2.querySelector('.sheet-name').textContent = item.name;
            step2.querySelector('.sheet-price').textContent = item.price;
            step2.querySelector('.chosen-pic').innerHTML = item.pic;
            frame.src = BASE + item.service;
            step2.hidden = false;
            if (phone.matches) {
              step2.classList.add('sheet-open');
              document.body.classList.add('sheet-lock');
            } else {
              active.hidden = true;
              document.querySelector('.what-tabs').classList.add('hidden');
              step2.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
            try { history.pushState({ service: item.service }, '', '#' + item.key); } catch (e) {}
          }

          function close(fromHistory) {
            step2.hidden = true;
            step2.classList.remove('sheet-open');
            document.body.classList.remove('sheet-lock');
            document.querySelector('.what-tabs').classList.remove('hidden');
            active.hidden = false;
            frame.src = 'about:blank';
            if (current) current.focus({ preventScroll: true });
            active.scrollIntoView({ block: 'start' });
            if (!fromHistory) { try { history.pushState(null, '', location.pathname); } catch (e) {} }
          }

          function ovenItem(card) {
            return { service: card.dataset.service, name: card.dataset.name, price: '£' + card.dataset.price,
                     key: card.dataset.key, pic: card.querySelector('.oven-pic').innerHTML, focusEl: card };
          }
          document.querySelectorAll('.oven-card').forEach(function (card) {
            card.addEventListener('click', function () { open(ovenItem(card)); });
          });
          document.querySelectorAll('[data-change]').forEach(function (b) {
            b.addEventListener('click', function () { close(false); });
          });
          window.addEventListener('popstate', function () { if (!step2.hidden) close(true); });

          // ---------- barbecue finder ----------
          var D = __BBQ__;
          var TYPE_NAME = { gas: 'Gas barbecue', portable: 'Portable gas barbecue', kettle: 'Charcoal kettle',
                            kamado: 'Ceramic egg / kamado', pellet: 'Pellet grill', smoker: 'Smoker',
                            builtin: 'Built-in gas barbecue' };
          var NOTES = {
            kamado: 'Ceramic is porous, so it never gets chemicals: a hot burn cleans the inside. We take out all the charcoal and ash, vacuum it out with our industrial vacuum, clean every stainless steel part to perfection, and degrease and polish the outside.',
            kettle: 'We empty out the charcoal and ash, clean the grates and bowl inside and out, and degrease and polish the outside.',
            def: 'Includes a full strip-down: grills, burners, flavourisers and drip tray in our hot dip tank, and the hood and firebox degreased by hand.'
          };
          var cameFrom = null;
          var search = document.getElementById('bbq-search');
          var results = document.getElementById('bbq-results');
          var brandSel = document.getElementById('bbq-brand');
          var modelSel = document.getElementById('bbq-model');
          var box = document.getElementById('bbq-result');
          var finder = document.getElementById('bbq-finder');
          var unsure = document.getElementById('bbq-unsure');
          var burnerWrap = document.getElementById('bbq-burner-wrap');
          var burnerBox = document.getElementById('bbq-burners');
          var chosenBrand = '';

          function picFor(type, burners) {
            if (type === 'gas') return D.pics['gas' + Math.min(burners || 3, 6)];
            if (type === 'portable') return D.pics['portable' + Math.min(burners || 1, 2)];
            if (type === 'builtin') return D.pics['builtin' + Math.max(3, Math.min(burners || 4, 6))];
            return D.pics[type];
          }
          function label(m) { return m.brand + ' ' + m.model; }
          function meta(m) {
            var t = TYPE_NAME[m.type] || '';
            return m.burners ? t + ' · ' + m.burners + (m.burners === 1 ? ' burner' : ' burners') : t;
          }
          function norm(t) { return t.toLowerCase().replace(/[^a-z0-9]+/g, ''); }

          // dropdowns
          var brands = [];
          D.models.forEach(function (m) { if (brands.indexOf(m.brand) < 0) brands.push(m.brand); });
          brands.sort();
          brands.concat(['—']).concat(D.otherBrands.slice().sort()).concat(['Other make']).forEach(function (b) {
            var o = document.createElement('option');
            o.textContent = b; o.value = b;
            if (b === '—') { o.disabled = true; o.textContent = '──────────'; }
            brandSel.appendChild(o);
          });
          brandSel.addEventListener('change', function () {
            var b = brandSel.value;
            modelSel.innerHTML = '<option value="">Model</option>';
            var list = D.models.filter(function (m) { return m.brand === b; });
            list.forEach(function (m) {
              var o = document.createElement('option');
              o.value = D.models.indexOf(m); o.textContent = m.model;
              modelSel.appendChild(o);
            });
            var o = document.createElement('option');
            o.value = 'other'; o.textContent = list.length ? 'My model isn\'t listed' : 'Choose what it looks like';
            modelSel.appendChild(o);
            modelSel.disabled = !b;
            if (b && !list.length) { chosenBrand = b === 'Other make' ? '' : b; goUnsure(); }
          });
          modelSel.addEventListener('change', function () {
            if (modelSel.value === 'other') { chosenBrand = brandSel.value === 'Other make' ? '' : brandSel.value; goUnsure(); return; }
            if (modelSel.value !== '') show(D.models[+modelSel.value]);
          });

          // typing search: matches make, model or both, ignoring spaces and dashes
          search.addEventListener('input', function () {
            var q = norm(search.value);
            results.innerHTML = '';
            if (q.length < 2) return;
            var words = search.value.toLowerCase().split(/\s+/).map(norm).filter(Boolean);
            var hits = D.models.filter(function (m) {
              var hay = norm(m.brand + m.model);
              return words.every(function (w) { return hay.indexOf(w) >= 0; });
            }).slice(0, 30);
            hits.forEach(function (m) {
              var li = document.createElement('li'), b = document.createElement('button');
              b.type = 'button';
              b.innerHTML = '<em style="font-style:normal"></em><span></span>';
              b.firstChild.textContent = label(m) + (m.burners ? ' (' + m.burners + ' burner' + (m.burners > 1 ? 's' : '') + ')' : '');
              b.lastChild.textContent = '£' + priceOf(m);
              b.addEventListener('click', function () { show(m); });
              li.appendChild(b); results.appendChild(li);
            });
            var other = D.otherBrands.filter(function (b) { return words.some(function (w) { return norm(b).indexOf(w) === 0; }); });
            if (!hits.length) {
              var li = document.createElement('li'); li.className = 'none';
              li.textContent = other.length ? 'We price ' + other[0] + ' barbecues by type and size. Tap below to choose yours.' :
                                              'No match yet. Try just the make (e.g. Weber), or choose what it looks like below.';
              results.appendChild(li);
              if (other.length) chosenBrand = other[0];
            }
          });

          function priceOf(m) { return m.price || D.bands[m.band].price; }

          // barbecue cleans can be booked online from 15 March; before that, customers send a request
          var BBQ_OPEN = new Date(2027, 2, 15);
          function bbqClosed() { return new Date() < BBQ_OPEN; }
          var reqBox = document.getElementById('bbq-req');
          function request(cleanName, price, btn) {
            document.getElementById('bbq-req-for').textContent = cleanName + ' \u00b7 ' + price;
            document.getElementById('bbq-req-clean').value = cleanName + ' (' + price + ')';
            document.getElementById('bbq-req-form').classList.remove('hidden');
            document.getElementById('bbq-req-done').classList.add('hidden');
            document.getElementById('bbq-req-err').classList.add('hidden');
            reqBox.classList.remove('hidden');
            reqBox.scrollIntoView({ behavior: 'smooth', block: 'start' });
            var first = reqBox.querySelector('input[name=name]'); if (first) setTimeout(function () { first.focus({ preventScroll: true }); }, 400);
          }
          document.getElementById('bbq-req-form').addEventListener('submit', function (e) {
            e.preventDefault();
            var f = e.target, btn = f.querySelector('button[type=submit]');
            btn.disabled = true; btn.textContent = 'Sending...';
            fetch(f.action, { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } })
              .then(function (r) { if (!r.ok) throw new Error(); f.classList.add('hidden'); document.getElementById('bbq-req-done').classList.remove('hidden'); f.reset(); })
              .catch(function () { document.getElementById('bbq-req-err').classList.remove('hidden'); })
              .then(function () { btn.disabled = false; btn.textContent = 'Send my request'; });
          });

          function show(m, estimateOnly) {
            var band = D.bands[m.band];
            document.getElementById('bbq-pic').innerHTML = picFor(m.type, m.burners);
            document.getElementById('bbq-name').textContent = m.model ? label(m) : (m.brand ? m.brand + ' ' : '') + TYPE_NAME[m.type];
            document.getElementById('bbq-meta').textContent = meta(m);
            document.getElementById('bbq-price').textContent = '£' + priceOf(m);
            var note = NOTES[m.type] || NOTES.def;
            if (estimateOnly) note = 'This is our usual price for this type and size. We\'ll confirm it when we see your barbecue, before we start. ' + note;
            document.getElementById('bbq-note').textContent = note;
            var bookBtn = document.getElementById('bbq-book');
            var name = m.model ? label(m) : (m.brand ? m.brand + ' ' : '') + TYPE_NAME[m.type] + (m.burners ? ' (' + m.burners + ' burners)' : '');
            var closed = bbqClosed();
            document.getElementById('bbq-season').classList.toggle('hidden', !closed);
            reqBox.classList.add('hidden');
            if (closed) {
              bookBtn.href = '#';
              bookBtn.textContent = 'Request the full clean';
              bookBtn.onclick = function (e) { e.preventDefault(); request('Full deep clean: ' + name, '£' + priceOf(m), bookBtn); };
            } else if (band.service) {
              bookBtn.href = '#';
              bookBtn.textContent = 'Book the full clean';
              bookBtn.onclick = function (e) {
                e.preventDefault();
                open({ service: band.service, name: name, price: '£' + priceOf(m), key: 'bbq', pic: picFor(m.type, m.burners), focusEl: bookBtn });
              };
            } else {
              bookBtn.onclick = null;
              bookBtn.innerHTML = WA_ICON + 'Book the full clean on WhatsApp';
              bookBtn.href = WA + encodeURIComponent('Hi, I\'d like to book a barbecue clean. It\'s a ' + name + ' (£' + priceOf(m) + ' on your website).');
            }
            // the £60 Back-to-Cooking Clean, offered for every barbecue
            var quick = D.bands.quick, quickBtn = document.getElementById('bbq-quick');
            document.getElementById('bbq-quick-price').textContent = '£' + quick.price;
            if (closed) {
              quickBtn.href = '#';
              quickBtn.textContent = 'Request the quick clean';
              quickBtn.onclick = function (e) { e.preventDefault(); request('Back-to-Cooking Clean: ' + name, '£' + quick.price, quickBtn); };
            } else if (quick.service) {
              quickBtn.href = '#';
              quickBtn.textContent = 'Book the quick clean';
              quickBtn.onclick = function (e) {
                e.preventDefault();
                open({ service: quick.service, name: 'Back-to-Cooking Clean: ' + name, price: '£' + quick.price, key: 'bbq', pic: picFor(m.type, m.burners), focusEl: quickBtn });
              };
            } else {
              quickBtn.onclick = null;
              quickBtn.innerHTML = WA_ICON + 'Book the quick clean on WhatsApp';
              quickBtn.href = WA + encodeURIComponent('Hi, I\'d like to book a Back-to-Cooking Clean (£' + quick.price + ') for my ' + name + '.');
            }
            cameFrom = estimateOnly ? unsure : finder;
            results.innerHTML = '';
            finder.classList.add('hidden');
            unsure.classList.add('hidden');
            box.classList.remove('hidden');
            bbq.scrollIntoView({ behavior: 'smooth', block: 'start' });
            try { history.pushState({ bbqResult: 1 }, '', '#bbq'); } catch (e) {}
          }

          // back to exactly where they were, with their search or choices still there
          function back(fromHistory) {
            box.classList.add('hidden');
            finder.classList.remove('hidden');
            unsure.classList.remove('hidden');
            (cameFrom || finder).scrollIntoView({ block: 'start' });
            if (!fromHistory) { try { history.back(); } catch (e) {} }
          }
          document.getElementById('bbq-back').addEventListener('click', function () { back(false); });
          window.addEventListener('popstate', function (e) { if (e.state && e.state.bbqResult) return; if (!box.classList.contains('hidden') && step2.hidden) back(true); });

          function reset() {
            box.classList.add('hidden');
            finder.classList.remove('hidden');
            unsure.classList.remove('hidden');
            burnerWrap.classList.add('hidden');
            search.value = ''; results.innerHTML = '';
            brandSel.value = ''; modelSel.innerHTML = '<option value="">Model</option>'; modelSel.disabled = true;
            chosenBrand = '';
            document.querySelectorAll('#bbq-types button').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
            finder.scrollIntoView({ block: 'start' });
          }
          document.getElementById('bbq-again').addEventListener('click', function () { back(false); });

          function goUnsure() { unsure.scrollIntoView({ behavior: 'smooth', block: 'start' }); }

          // "can't find yours": pick the type, and the burners for gas
          var BAND_BY_TYPE = { kettle: 'kettle', kamado: 'kamado', pellet: 'three', smoker: 'medium' };
          document.querySelectorAll('#bbq-types button').forEach(function (btn) {
            btn.addEventListener('click', function () {
              document.querySelectorAll('#bbq-types button').forEach(function (x) { x.setAttribute('aria-pressed', x === btn ? 'true' : 'false'); });
              var type = btn.dataset.type;
              if (type === 'gas' || type === 'builtin') {
                var max = 6, min = type === 'builtin' ? 3 : 1;   // built-ins start at 3 burners
                burnerBox.innerHTML = '';
                burnerBox.classList.toggle('four', type === 'builtin');
                for (var n = min; n <= max; n++) {
                  (function (n) {
                    var b = document.createElement('button');
                    b.type = 'button'; b.textContent = n === 6 ? '6+' : n;
                    b.addEventListener('click', function () {
                      var bands = type === 'builtin' ? D.builtinBand : D.gasBand;
                      show({ brand: chosenBrand, type: type, burners: n, band: bands[n] }, true);
                    });
                    burnerBox.appendChild(b);
                  })(n);
                }
                burnerWrap.classList.remove('hidden');
              } else {
                burnerWrap.classList.add('hidden');
                show({ brand: chosenBrand, type: type, burners: null, band: BAND_BY_TYPE[type] }, true);
              }
            });
          });

          // links like /book#bbq open the barbecue tab, /book#double opens that oven
          var h = location.hash.slice(1);
          if (h === 'bbq' || h === 'barbecue') showTab('bbq');
          else {
            var pre = h && document.querySelector('.oven-card[data-key="' + h + '"]');
            if (pre) open(ovenItem(pre));
          }
        })();
        </script>
'''.replace('__BBQ__', BBQ_JSON)
pic_gas, pic_builtin, pic_kettle = BBQ_DRAW['gas3'], BBQ_DRAW['builtin4'], BBQ_DRAW['kettle']
pic_kamado, pic_pellet, pic_smoker = BBQ_DRAW['kamado'], BBQ_DRAW['pellet'], BBQ_DRAW['smoker']

MAIN = f'''        <main class="book-main">
          <div class="band band-hero">
            <h1>Book your oven clean online</h1>
            <p class="book-intro">Pick the picture that looks like your oven, then choose a day. It takes a couple of minutes, and we'll give you a ring when we're on the way. <span class="jan-note">Booking for January? Use code <span class="code">JAN10</span> for £10 off.</span></p>
            <div class="what-tabs" role="tablist" aria-label="What needs cleaning?">
                <button type="button" role="tab" aria-selected="true" data-tab="step1">An Oven</button>
                <button type="button" role="tab" aria-selected="false" data-tab="bbq">A BBQ</button>
            </div>

            <ul class="book-points">
                <li>Fixed prices, however dirty</li>
                <li>No deposit</li>
                <li>Cash or card on the day</li>
                <li>Over 190 five-star reviews</li>
            </ul>
          </div>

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

                <p class="oven-group">Premium range cookers</p>
                <div class="oven-grid">
{premium}
                </div>

                <div class="not-sure band band-open">
                  <div class="open-inner">
                    <h3>Not sure which one you've got?</h3>
                    <ul>
                        <li><strong>Double oven or single + combi?</strong> If there are two control panels (one on each part), it's a single oven + combi microwave. If one control panel works both doors, it's a double oven.</li>
                        <li><strong>Double oven or range cooker?</strong> A range cooker stands on its own, is wider (usually 90 to 110cm) and has the hob on top. A double oven is fitted into your kitchen units.</li>
                        <li><strong>Range cooker:</strong> count the oven doors on the front, including the grill door. Don't count a storage drawer at the bottom.</li>
                        <li><strong>Hob or extractor?</strong> You can add those on the next step.</li>
                    </ul>
                    <a class="wa" href="https://wa.me/447592463745?text=Hi%2C%20here%27s%20a%20photo%20of%20my%20oven.%20Which%20one%20should%20I%20book%3F"><svg class="wa-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z" fill="#25D366"/><path d="M9.1 7.2c.3-.3.8-.3 1 0l1.3 1.5c.3.3.3.7 0 1l-.6.7c.6 1.3 1.6 2.3 2.9 2.9l.7-.6c.3-.3.7-.3 1 0l1.5 1.3c.3.3.3.7 0 1l-.8.8c-.6.6-1.5.8-2.3.4-2.6-1.2-4.6-3.2-5.8-5.8-.4-.8-.2-1.7.4-2.3z" fill="#fff"/></svg>Still not sure? Send us a photo on WhatsApp</a>
                  </div>
                </div>
            </section>

            <section id="bbq" hidden aria-labelledby="bbq-title">
                <span class="step-label">STEP 1 OF 2</span>
                <h2 id="bbq-title">Find your barbecue</h2>
                <p class="step-sub">The make and model are usually on the lid, the front panel or a sticker on the back.</p>

                <div class="finder" id="bbq-finder">
                    <label for="bbq-search">Type your make or model</label>
                    <input id="bbq-search" type="search" autocomplete="off" placeholder="e.g. Weber Spirit E-310">
                    <ul class="bbq-results" id="bbq-results"></ul>
                    <p class="finder-or">or pick it from the lists</p>
                    <div class="finder-row">
                        <select id="bbq-brand" aria-label="Make"><option value="">Make</option></select>
                        <select id="bbq-model" aria-label="Model" disabled><option value="">Model</option></select>
                    </div>
                </div>

                <div class="bbq-result hidden" id="bbq-result" aria-live="polite">
                    <button type="button" class="bbq-back" id="bbq-back">&larr; Back</button>
                    <span class="oven-pic" id="bbq-pic"></span>
                    <h3 id="bbq-name"></h3>
                    <p class="bbq-meta" id="bbq-meta"></p>
                    <div class="bbq-season hidden" id="bbq-season">
                        <p><strong>Barbecue cleans start again on 15 March.</strong> Want yours done before then? Send us a request and we'll do our best to fit you in.</p>
                        <p>Winter appointments depend on the weather, so we'll confirm the day with you nearer the time.</p>
                    </div>
                    <div class="bbq-options">
                        <div class="bbq-opt bbq-opt-main">
                            <h4>Full deep clean</h4>
                            <span class="oven-price" id="bbq-price"></span>
                            <p class="bbq-note" id="bbq-note"></p>
                            <a class="bbq-book" id="bbq-book" href="#">Book the full clean</a>
                        </div>
                        <div class="bbq-opt">
                            <h4>Back-to-Cooking Clean</h4>
                            <span class="oven-price" id="bbq-quick-price"></span>
                            <p class="bbq-note">Not a full deep clean, just ready to cook on. We clean the grates to perfection, scrape off the thickest build-up, vacuum it all out with our industrial vacuum and empty the trays.</p>
                            <a class="bbq-book bbq-book-alt" id="bbq-quick" href="#">Book the quick clean</a>
                        </div>
                    </div>
                    <div class="bbq-req hidden" id="bbq-req">
                        <h4>Request a barbecue clean</h4>
                        <p class="req-for" id="bbq-req-for"></p>
                        <form id="bbq-req-form" action="https://formspree.io/f/xojplpav" method="POST">
                            <input type="hidden" name="_subject" value="Barbecue clean request (before 15 March)">
                            <input type="hidden" name="clean" id="bbq-req-clean">
                            <label>Your name<input type="text" name="name" autocomplete="name" required></label>
                            <label>Phone number<input type="tel" name="phonenumber" autocomplete="tel" required></label>
                            <label>Email<input type="email" name="email" autocomplete="email" required></label>
                            <label>Postcode<input type="text" name="postcode" autocomplete="postal-code" required></label>
                            <label class="full">Anything we should know? (optional)<textarea name="message" placeholder="e.g. best days for you, or if it's for an event"></textarea></label>
                            <p class="req-msg hidden" id="bbq-req-err">Sorry, that didn't send. Please try again, or call us on 07592 463745.</p>
                            <button type="submit" class="bbq-book">Send my request</button>
                        </form>
                        <p class="req-done hidden" id="bbq-req-done"><strong>Thanks, we've got your request.</strong> We'll be in touch to find a day that works, weather permitting.</p>
                    </div>
                    <button type="button" class="bbq-again" id="bbq-again">Not your barbecue? Go back and choose again</button>
                </div>

                <div class="not-sure band band-open" id="bbq-unsure">
                    <h3>Can't find yours?</h3>
                    <p style="margin:0 0 6px">Tap the one that looks most like it.</p>
                    <div class="bbq-pick" id="bbq-types">
                        <button type="button" data-type="gas" aria-pressed="false">{pic_gas}Gas barbecue</button>
                        <button type="button" data-type="builtin" aria-pressed="false">{pic_builtin}Built-in (outdoor kitchen)</button>
                        <button type="button" data-type="kettle" aria-pressed="false">{pic_kettle}Charcoal kettle</button>
                        <button type="button" data-type="kamado" aria-pressed="false">{pic_kamado}Egg / kamado</button>
                        <button type="button" data-type="pellet" aria-pressed="false">{pic_pellet}Pellet grill</button>
                        <button type="button" data-type="smoker" aria-pressed="false">{pic_smoker}Smoker</button>
                    </div>
                    <div class="hidden" id="bbq-burner-wrap">
                        <p style="margin:12px 0 4px;font-weight:700">How many burners? Count the knobs on the front (not the side burner).</p>
                        <div class="bbq-pick bbq-burners" id="bbq-burners"></div>
                    </div>
                    <a class="wa" href="https://wa.me/447592463745?text=Hi%2C%20here%27s%20a%20photo%20of%20my%20barbecue.%20Could%20you%20give%20me%20a%20price%20to%20clean%20it%3F"><svg class="wa-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z" fill="#25D366"/><path d="M9.1 7.2c.3-.3.8-.3 1 0l1.3 1.5c.3.3.3.7 0 1l-.6.7c.6 1.3 1.6 2.3 2.9 2.9l.7-.6c.3-.3.7-.3 1 0l1.5 1.3c.3.3.3.7 0 1l-.8.8c-.6.6-1.5.8-2.3.4-2.6-1.2-4.6-3.2-5.8-5.8-.4-.8-.2-1.7.4-2.3z" fill="#fff"/></svg>Or send us a photo on WhatsApp</a>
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

            <div class="book-help band band-help">
                <div>
                    <h2>BBQ repairs?</h2>
                    <p>For repairs, text a photo to <a href="tel:+447592463745">07592 463745</a> or <a class="plain" href="contactus">send us a message</a> and we'll quote you the same day.</p>
                </div>
                <div>
                    <h2>Oven not working?</h2>
                    <p>For repairs, see <a href="oven-repairs">Oven Repairs</a> or call <a href="tel:+447592463745">07592 463745</a>. Ramon will look at the model and get back to you with a price.</p>
                </div>
                <div>
                    <h2>Prefer a call?</h2>
                    <p>Call <a href="tel:+447592463745">07592 463745</a>. We're out on jobs during the day, so if we miss you, we'll call you back.</p>
                </div>
            </div>
        </main>
{SCRIPT}'''

s = open('book.html').read()
s = re.sub(r'    <style>.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
# remove every earlier copy of the page script, then put the new main + script in once
s = re.sub(r'        <script>\n        \(function \(\) \{.*?\}\)\(\);\n        </script>\n', '', s, flags=re.S)
s = re.sub(r'        <main class="book-main">.*?</main>\n', lambda m: MAIN, s, count=1, flags=re.S)
open('book.html', 'w').write(s)
print('ok', len(s))
