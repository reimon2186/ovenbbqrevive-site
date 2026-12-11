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
}

# what a gas barbecue costs by burner count, used for "other model" too
GAS_BAND = {1: 'small', 2: 'medium', 3: 'three', 4: 'four', 5: 'xl', 6: 'xl'}

# type ids: gas, portable, kettle, kamado, pellet, smoker
M = []


def gas(brand, names, burners, typ='gas'):
    for n in names.split('|'):
        M.append(dict(brand=brand, model=n.strip(), type=typ, burners=burners, band=GAS_BAND[burners]))


def other(brand, names, typ, band):
    for n in names.split('|'):
        M.append(dict(brand=brand, model=n.strip(), type=typ, burners=None, band=band))


# ---- Weber
gas('Weber', 'Q 1000 | Q 1200 | Q 1200N | Q 2000 | Q 2200 | Q 2200N | Traveler', 1, 'portable')
gas('Weber', 'Q 3000 | Q 3200', 2, 'portable')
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

# brands we know but where models vary too much: customer picks the type and burners
OTHER_BRANDS = ['Outback', 'Campingaz', 'Landmann', 'Boss Grill', 'Rangemaster', 'Tower', 'Ninja', 'Cadac',
                'Lifestyle', 'Clifton', 'Dellonda', 'Nexgrill', 'BillyOh', 'Sahara', 'Beefeater']
