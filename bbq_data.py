"""Barbecue models for the booking finder.

Each model points at a price band. Change a band's price to move every model in it,
or give a single model its own price with price=.
Band prices are DRAFTS until Ramon confirms them.
"""

# band id: (label, draft price, Trafft service id once created, or None)
BANDS = {
    'small':  ('Small barbecue',               80,  None),
    'medium': ('Medium barbecue',              100, None),
    'three':  ('Large barbecue (3 burners)',   120, None),
    'four':   ('Large barbecue (4 burners)',   150, None),
    'xl':     ('Extra-large barbecue (5-6 burners)', 180, None),
    'kettle': ('Charcoal kettle',              70,  None),
    'kamado': ('Ceramic kamado / egg',         70,  None),
    'q_small': ('Weber Q',                     75,  None),
    'q_large': ('Weber Q, large',              85,  None),
    'budget': ('Budget gas barbecue',          85,  None),
    'bi4':    ('Built-in, up to 4 burners',    150, None),
    'bi5':    ('Built-in, 5 burners',          175, None),
    'bi6':    ('Built-in, 6 burners',          200, None),
    'quick':  ('Back-to-Cooking Clean (any barbecue)', 60, None),
}

BUILTIN_BAND = {3: 'bi4', 4: 'bi4', 5: 'bi5', 6: 'bi6'}

# what a gas barbecue costs by burner count, used for "other model" too
GAS_BAND = {1: 'small', 2: 'medium', 3: 'three', 4: 'four', 5: 'xl', 6: 'xl'}

# type ids: gas, portable, kettle, kamado, pellet, smoker
M = []


def gas(brand, names, burners, typ='gas'):
    for n in names.split('|'):
        M.append(dict(brand=brand, model=n.strip(), type=typ, burners=burners, band=GAS_BAND[burners]))


def other(brand, names, typ, band):
    if typ == 'kettle':
        band = 'kettle'
    if typ == 'kamado':
        band = 'kamado'
    for n in names.split('|'):
        M.append(dict(brand=brand, model=n.strip(), type=typ, burners=None, band=band))


# ---- Weber
for n in 'Q 1000 | Q 1200 | Q 1200N | Q 2000 | Q 2200 | Q 2200N | Traveler'.split('|'):
    M.append(dict(brand='Weber', model=n.strip(), type='portable', burners=1, band='q_small'))
for n in 'Q 3000 | Q 3200'.split('|'):
    M.append(dict(brand='Weber', model=n.strip(), type='portable', burners=2, band='q_large'))
gas('Weber', 'Spirit E-210 | Spirit E-220 | Spirit II E-210', 2)
gas('Weber', 'Spirit E-310 | Spirit E-315 | Spirit E-320 | Spirit E-325s | Spirit E-330 | Spirit E-335 | Spirit EX-315 | Spirit EX-325s | Spirit II E-310 | Spirit II E-320', 3)
gas('Weber', 'Spirit E-425s', 4)
gas('Weber', 'Genesis II E-310 | Genesis II E-315 | Genesis II S-310 | Genesis E-325s | Genesis S-325s | Genesis E-335 | Genesis S-335 | Genesis EX-335', 3)
gas('Weber', 'Genesis II E-410 | Genesis II E-415 | Genesis II S-410 | Genesis E-435 | Genesis S-435 | Genesis SPX-435', 4)
gas('Weber', 'Genesis II E-610 | Genesis II S-610', 6)
gas('Weber', 'Summit E-470 | Summit S-470', 4)
gas('Weber', 'Summit E-670 | Summit S-670 | Summit FS38', 6)
other('Weber', 'Original Kettle 47cm | Original Kettle 57cm | Master-Touch 57cm | Compact Kettle 47cm | Compact Kettle 57cm | Smokey Joe | Go-Anywhere (charcoal)', 'kettle', 'small')
other('Weber', 'Master-Touch Premium 57cm | Performer 57cm | Performer Deluxe 57cm | Kettle Plus 57cm', 'kettle', 'medium')
other('Weber', 'Smokey Mountain Cooker 47cm | Smokey Mountain Cooker 57cm', 'smoker', 'medium')
other('Weber', 'Summit Kamado E6 | Summit Kamado S6', 'kamado', 'four')
other('Weber', 'SmokeFire EX4 | Searwood 600', 'pellet', 'three')
other('Weber', 'SmokeFire EX6 | Searwood XL 600', 'pellet', 'four')

# ---- Napoleon
gas('Napoleon', 'TravelQ 285 | TravelQ PRO 285', 2, 'portable')
gas('Napoleon', 'Rogue 365 | Rogue XT 365 | Rogue XT 365 SIB | Freestyle 365', 2)
gas('Napoleon', 'Rogue 425 | Rogue SE 425 | Rogue XT 425 | Rogue XT 425 SIB | Freestyle 425', 3)
gas('Napoleon', 'Rogue 525 | Rogue XT 525 | Rogue XT 525 SIB | Prestige 500 | Phantom Prestige 500 | Prestige PRO 500', 4)
gas('Napoleon', 'Prestige 665 | Phantom Prestige 665 | Prestige PRO 665', 6)
other('Napoleon', 'Rodeo Pro 22" kettle | Pro 22" charcoal kettle', 'kettle', 'small')

# ---- Broil King
gas('Broil King', 'Gem 320 | Monarch 320 | Monarch 340 | Crown 310 | Signet 320 | Signet 340 | Signet 390 | Baron 320 | Baron 340', 3)
gas('Broil King', 'Crown 410 | Baron 420 | Baron 440 | Baron 490 | Regal S 420 | Regal S 490 | Imperial S 490', 4)
gas('Broil King', 'Baron 590 | Regal S 590 | Imperial S 590', 5)
gas('Broil King', 'Imperial S 690', 6)

# ---- Char-Broil
gas('Char-Broil', 'All-Star 120 | X200 Grill2Go', 1, 'portable')
gas('Char-Broil', 'Professional Pro S 2 | Professional Core B 2 | Convective 210 B', 2)
gas('Char-Broil', 'Professional Pro S 3 | Professional Core B 3 | Convective 310 B | Performance Pro S 3', 3)
gas('Char-Broil', 'Professional Pro S 4 | Professional Core B 4 | Convective 410 B | Convective 440 S | Performance Pro S 4', 4)

# ---- Kamado / ceramic
other('Big Green Egg', 'MiniMax | Small | Medium', 'kamado', 'small')
other('Big Green Egg', 'Large', 'kamado', 'medium')
other('Big Green Egg', 'XLarge', 'kamado', 'four')
other('Big Green Egg', '2XL', 'kamado', 'xl')
other('Kamado Joe', 'Joe Jr', 'kamado', 'small')
other('Kamado Joe', 'Classic Joe I | Classic Joe II | Classic Joe III | Konnected Joe', 'kamado', 'medium')
other('Kamado Joe', 'Big Joe I | Big Joe II | Big Joe III', 'kamado', 'four')

# ---- Pellet
other('Traeger', 'Tailgater | Ranger', 'pellet', 'medium')
other('Traeger', 'Pro 575 | Ironwood 650 | Ironwood | Timberline', 'pellet', 'three')
other('Traeger', 'Pro 780 | Ironwood 885 | Ironwood XL', 'pellet', 'four')
other('Traeger', 'Timberline XL', 'pellet', 'xl')

# ---- Masterbuilt
other('Masterbuilt', 'Gravity Series 560', 'smoker', 'three')
other('Masterbuilt', 'Gravity Series 800 | Gravity Series 1050 | AutoIgnite 545', 'smoker', 'four')

# ---- Everdure
other('Everdure', 'Cube | Hub', 'kettle', 'small')
gas('Everdure', 'Force', 2)
gas('Everdure', 'Furnace', 3)

def builtin(brand, names, burners):
    for n in names.split('|'):
        M.append(dict(brand=brand, model=n.strip(), type='builtin', burners=burners, band=BUILTIN_BAND[burners]))


# ---- Built-in (outdoor kitchen) stainless barbecues
builtin('Beefeater', 'Signature 2000E 4 burner built-in | Signature 2000ES 4 burner built-in | Signature 3000E 4 burner built-in | Signature 3000S 4 burner built-in | 1100S 4 burner built-in | 1100E 4 burner built-in | 1200S 4 burner built-in | 1200E 4 burner built-in | 1500 Series 4 burner built-in | 7000 Classic 4 burner built-in | 7000 Premium 4 burner built-in', 4)
builtin('Beefeater', '1200E 3 burner built-in | 1200S 3 burner built-in', 3)
builtin('Beefeater', 'Signature 2000E 5 burner built-in | Signature 2000ES 5 burner built-in | Signature 3000E 5 burner built-in | Signature 3000S 5 burner built-in | Signature SL4000 5 burner built-in | 1100S 5 burner built-in | 1100E 5 burner built-in | 1200S 5 burner built-in | 1200E 5 burner built-in | 1500 Series 5 burner built-in | 1600S 5 burner built-in | 7000 Classic 5 burner built-in | 7000 Premium 5 burner built-in', 5)
builtin('Beefeater', 'Signature ProLine 6 burner built-in', 6)
builtin('Napoleon', 'Built-in 500 Series 32 (BI32) | Built-in 700 Series 32 (BIG32) | Built-in Prestige 500 | Built-in Prestige PRO 500', 4)
builtin('Napoleon', 'Built-in 700 Series 38 (BIG38)', 5)
builtin('Napoleon', 'Built-in 700 Series 44 (BIG44) | Built-in Prestige PRO 665', 6)
builtin('Bull', 'Steer built-in', 3)
builtin('Bull', 'Outlaw built-in | Lonestar built-in | Lonestar Select built-in | Angus built-in', 4)
builtin('Bull', 'Brahma built-in', 5)
builtin('Bull', 'Diablo built-in', 6)
builtin('Whistler', 'Burford 3 built-in', 3)
builtin('Whistler', 'Burford 4 built-in', 4)
builtin('Whistler', 'Burford 5 built-in', 5)
builtin('Weber', 'Summit S-460 built-in', 4)
builtin('Weber', 'Summit S-660 built-in', 6)
gas('Whistler', 'Cirencester 4', 4)
gas('Whistler', 'Cirencester 6', 6)
gas('Bull', 'Steer cart', 3)
gas('Bull', 'Outlaw cart | Lonestar Select cart | Angus cart', 4)
gas('Bull', 'Brahma cart', 5)

# ---- Budget brands: one price for any gas model, kettle price for charcoal
for b in ('Outback', 'Campingaz', 'Landmann'):
    M.append(dict(brand=b, model='gas barbecue (any model)', type='gas', burners=None, band='budget'))
    M.append(dict(brand=b, model='charcoal barbecue (any model)', type='kettle', burners=None, band='kettle'))

# brands we know but where models vary too much: customer picks the type and burners
OTHER_BRANDS = ['Boss Grill', 'Rangemaster', 'Tower', 'Ninja', 'Cadac',
                'Lifestyle', 'Clifton', 'Dellonda', 'Nexgrill', 'BillyOh', 'Sahara', 'Beefeater']
