"""Content for the C&B website's generated pages.

Everything here should be true. JOBS_DONE holds hand-written wording for past jobs (by job number).
New finished jobs arrive automatically from the job app (tools/jobs_live.json, fetched daily by
.github/workflows/refresh-jobs.yml): only the type of job, postcode district and month, never names or addresses.
A hand-written entry here always wins over the app's wording for the same job number.
"""

TOWNS_LINE = 'Bexhill-on-Sea, Hastings, St Leonards, Eastbourne, Battle, Rye, Hailsham and the villages around them'

# ---------------------------------------------------------------------------
# Finished jobs (anonymised). tags link each job to the "common jobs" pages.
# ---------------------------------------------------------------------------
JOBS_DONE = [
    dict(ref=1094, what='Leaking sink trap found and replaced after water got into the sink cupboard', district='TN38', town='st-leonards', month='Nov 2026', tags=['leak-under-sink']),
    dict(ref=1089, what='Bath taps replaced', district='TN34', town='hastings', month='Nov 2026', tags=['tap-replacement']),
    dict(ref=1084, what='Old boxed-in toilet replaced with a concealed cistern, new pipework with isolation valves, and the boxing tiled', district='TN40', town='bexhill', month='Nov 2026', tags=['toilets', 'bathroom-renovation', 'leaking-pipes']),
    dict(ref=1083, what='Old kitchen sink removed and a new black sink and tap fitted, with new waste pipework', district='TN34', town='hastings', month='Nov 2026', tags=['tap-replacement', 'leak-under-sink']),
    dict(ref=1088, what='Gas service', district='BN27', town='hailsham', month='Nov 2026', tags=['boiler-servicing']),
    dict(ref=1082, what='New garden tap and pipework, plus a replacement shower valve and shower unit', district='BN20', town='eastbourne', month='Nov 2026', tags=['tap-replacement', 'showers', 'leaking-pipes']),
    dict(ref=1092, what='Leaking section of soil stack replaced in the loft, plus a new bath screen, bath panel and bath taps', district='TN38', town='st-leonards', month='Nov 2026', tags=['leaking-pipes', 'shower-screens-and-trays', 'tap-replacement']),
    dict(ref=1099, what='Six radiator valves (TRVs) and a towel rail valve replaced, a new shower fitted and a sink waste replaced', district='TN35', town='hastings', month='Nov 2026', tags=['radiators-and-trvs', 'showers', 'leak-under-sink']),
    dict(ref=1090, what='Bath trap replaced', district='BN22', town='eastbourne', month='Nov 2026', tags=['leak-under-sink']),
    dict(ref=1093, what='Worn washer replaced in a leaking sink trap', district='TN39', town='bexhill', month='Nov 2026', tags=['leak-under-sink']),
    dict(ref=1091, what='Digital shower processor (pump) replaced', district='TN31', town='rye', month='Nov 2026', tags=['showers']),
    dict(ref=1101, what='Full bathroom renovation: tiling, new bath, shower, grab rails and shower screen, plus a pump installed to the bath and shower and a toilet siphon replaced', district='TN38', town='st-leonards', month='Nov 2026', tags=['bathroom-renovation', 'showers', 'toilets']),
    dict(ref=1095, what='Shower tray, shower screen and toilet seat replaced', district='TN37', town='st-leonards', month='Nov 2026', tags=['shower-screens-and-trays', 'toilets']),
    dict(ref=1098, what='Rainfall shower installed and bath trap replaced', district='BN23', town='eastbourne', month='Nov 2026', tags=['showers', 'leak-under-sink']),
    dict(ref=1096, what='Toilet and cistern supplied and replaced, old one taken away', district='BN22', town='eastbourne', month='Nov 2026', tags=['toilets']),
    dict(ref=1097, what='Shower screen replaced', district='BN23', town='eastbourne', month='Dec 2026', tags=['shower-screens-and-trays']),
    dict(ref=1100, what='New tap supplied and fitted', district='BN21', town='eastbourne', month='Dec 2026', tags=['tap-replacement']),
    dict(ref=1104, what='Six radiator valves (TRVs) and lockshields replaced and inhibitor added to the heating system', district='TN38', town='st-leonards', month='Dec 2026', tags=['radiators-and-trvs']),
    dict(ref=1105, what='Shower taken off so the bathroom could be tiled, then the shower, riser and screen refitted', district='TN39', town='bexhill', month='Dec 2026', tags=['showers', 'shower-screens-and-trays', 'bathroom-renovation']),
]

# ---------------------------------------------------------------------------
# Towns with their own page (enough real work there to say something useful)
# ---------------------------------------------------------------------------
TOWNS = [
    dict(
        slug='bexhill', name='Bexhill-on-Sea', short='Bexhill', districts=['TN39', 'TN40'],
        title='Plumber in Bexhill-on-Sea (TN39, TN40) | C&B',
        desc='Local plumbing, heating and bathroom work in Bexhill-on-Sea, including Cooden, Little Common and Sidley. Based close by in East Sussex. Call 07534 632490.',
        h1='Plumber in Bexhill-on-Sea',
        lead='Plumbing, heating and bathroom work across Bexhill, from Cooden and Little Common to Sidley and the town centre. We\'re based close by, so Bexhill is right on our doorstep.',
        about=[
            'Bexhill covers the TN39 and TN40 postcodes, and we work all over both. Recent jobs have included a concealed-cistern toilet with new pipework and tiled boxing, a shower taken off and refitted around new tiling in Cooden, and small fixes like a worn sink trap washer.',
            'Being close by means we can usually get to Bexhill quickly to look at a job, and pop back easily for anything that needs a second visit.',
        ],
        faqs=[
            ('Do you cover all of Bexhill?', 'Yes. We cover the whole of TN39 and TN40, including Cooden, Little Common, Collington, Sidley and the town centre.'),
            ('Can you come and look before giving a price?', 'Yes. We look at the job first and give you a fixed price in writing before any work starts.'),
            ('Do you do small jobs in Bexhill?', 'Yes. Plenty of our Bexhill work is small: a leaking trap, a dripping tap or a running toilet.'),
        ],
    ),
    dict(
        slug='hastings', name='Hastings', short='Hastings', districts=['TN34', 'TN35'],
        title='Plumber in Hastings (TN34, TN35) | C&B',
        desc='Plumbing, heating and bathroom work in Hastings, including the Old Town, Ore and Clive Vale: taps, sinks, radiators, showers and more. Call 07534 632490.',
        h1='Plumber in Hastings',
        lead='Plumbing, heating and bathroom work across Hastings, including the Old Town, Ore and Clive Vale. From a new kitchen sink to a full set of radiator valves.',
        about=[
            'We work across the TN34 and TN35 postcodes. Recent Hastings jobs include new bath taps, a black kitchen sink and tap with new waste pipework, and a house where we replaced six radiator valves, a towel rail valve, the shower and a sink waste in one visit.',
            'Older homes often have older pipework and fittings. We\'ll tell you honestly what needs replacing and what can simply be repaired.',
        ],
        faqs=[
            ('Do you cover Ore and the Old Town?', 'Yes. We cover all of TN34 and TN35, including the Old Town, Ore, Clive Vale and the town centre.'),
            ('Can you do several small jobs in one visit?', 'Yes. Grouping jobs together usually saves you money, as we\'re only travelling once.'),
            ('Who supplies water in Hastings?', 'Southern Water supplies the Hastings area. For a leak in the street or before your stopcock, call Southern Water\'s leak line on 0800 820 999.'),
        ],
    ),
    dict(
        slug='st-leonards', name='St Leonards-on-Sea', short='St Leonards', districts=['TN37', 'TN38'],
        title='Plumber in St Leonards-on-Sea (TN37, TN38) | C&B',
        desc='Plumbing, heating and bathroom refits in St Leonards-on-Sea, including Silverhill, Hollington and Bohemia. Bathrooms, showers, radiators and leaks. Call 07534 632490.',
        h1='Plumber in St Leonards-on-Sea',
        lead='Plumbing, heating and bathroom work across St Leonards, including Silverhill, Hollington, Bohemia and West St Leonards. It\'s where we\'ve done some of our biggest jobs.',
        about=[
            'We\'ve done more work in TN37 and TN38 than anywhere else. That includes a full bathroom renovation with a new bath, shower, tiling, grab rails and a pump, and a leaking soil stack fixed in a loft along with a new bath screen, panel and taps.',
            'Other St Leonards jobs include a new shower tray and screen, six radiator valves and lockshields with inhibitor added to the heating, and a leaking sink trap tracked down after water got into the cupboard.',
        ],
        faqs=[
            ('Do you do full bathroom renovations in St Leonards?', 'Yes. We\'ve done complete bathroom renovations in St Leonards, including the tiling, plumbing and making good.'),
            ('Can you fit grab rails?', 'Yes. We fit grab rails as part of a bathroom refit or on their own.'),
            ('Who supplies water in St Leonards?', 'Southern Water supplies the Hastings area, which includes St Leonards. For a leak in the street or before your stopcock, call Southern Water\'s leak line on 0800 820 999.'),
        ],
    ),
    dict(
        slug='eastbourne', name='Eastbourne', short='Eastbourne', districts=['BN20', 'BN21', 'BN22', 'BN23'],
        title='Plumber in Eastbourne (BN20 to BN23) | C&B',
        desc='Plumbing, showers, taps, toilets and bathroom work in Eastbourne, including Meads, Old Town, Hampden Park, Langney and Sovereign Harbour. Call 07534 632490.',
        h1='Plumber in Eastbourne',
        lead='Plumbing, showers and bathroom work across Eastbourne, from Meads and the Old Town to Hampden Park, Langney and Sovereign Harbour.',
        about=[
            'We cover all four Eastbourne postcodes, BN20 to BN23. Recent jobs include a new rainfall shower, a replacement shower screen, a new toilet and cistern, a garden tap with new pipework, and a new kitchen tap.',
            'Plenty of our Eastbourne work is in flats, where a small leak can quickly reach the flat below. If water is coming through a ceiling, turn off your stopcock and call us.',
        ],
        faqs=[
            ('Do you cover all of Eastbourne?', 'Yes. We cover BN20, BN21, BN22 and BN23, including Meads, Old Town, Hampden Park, Langney and Sovereign Harbour.'),
            ('Do you work in flats?', 'Yes. Plenty of our Eastbourne work is in flats. We\'re careful about leaks reaching neighbours below and test everything before we leave.'),
            ('Who supplies water in Eastbourne?', 'South East Water, which supplies most of East Sussex outside the Lewes and Hastings areas. For a leak in the street or before your stopcock, call South East Water on 0333 000 3330.'),
        ],
    ),
]

# Smaller areas: listed on the areas hub rather than given thin pages of their own
OTHER_AREAS = [
    dict(name='Battle and nearby villages', districts='TN33', note='Close to our base, so quick to get to.', town='battle'),
    dict(name='Rye and nearby villages', districts='TN31', note='Including a shower processor (pump) replaced in Udimore.', town='rye'),
    dict(name='Hailsham', districts='BN27', note='Including gas servicing.', town='hailsham'),
]

# ---------------------------------------------------------------------------
# Common jobs: one page per problem people actually search for
# ---------------------------------------------------------------------------
COMMON = [
    dict(
        slug='tap-replacement', nav='Tap replacement and dripping taps', service='Tap replacement and repair', parent='plumbing',
        title='Tap Replacement & Dripping Taps | Bexhill, Hastings, Eastbourne | C&B',
        desc='Dripping, stiff or leaking tap? We repair taps where it\'s worth it and supply and fit new kitchen, bathroom, bath and outside taps across East Sussex. Call 07534 632490.',
        h1='Tap replacement and dripping taps',
        lead='A dripping tap wastes water and usually gets worse. We repair taps where it\'s worth it, and supply and fit new kitchen, basin, bath and outside taps when it isn\'t.',
        signs=['It drips even when you turn it off firmly', 'The handle is stiff, loose or spins without stopping the water', 'Water leaks from the base of the tap or into the cupboard below', 'Limescale has built up around the spout. Water across the South East is hard, so taps scale up faster here'],
        what=[
            ('Repairs', 'If the tap is otherwise sound, we replace the worn washer or ceramic cartridge rather than the whole tap.'),
            ('New taps', 'We take out the old tap, fit the new one with new flexible connectors where needed, and check every joint for leaks.'),
            ('Outside taps', 'Garden taps fitted with their own pipework and an isolation valve, so the supply can be turned off and drained for winter.'),
        ],
        faqs=[
            ('Should I repair or replace my tap?', 'If the tap is in good condition and parts are available, a new washer or cartridge is the cheaper fix. If it\'s old, corroded or the parts are no longer made, a new tap is better value.'),
            ('Can you fit a tap I\'ve already bought?', 'Yes. Let us know the make and model and we\'ll check it suits your sink and water pressure.'),
            ('Can you fit an outside tap?', 'Yes. We run the pipework, fit the tap and add an isolation valve so it can be turned off and drained in winter.'),
        ],
    ),
    dict(
        slug='leak-under-sink', nav='Leaks under the sink or bath', service='Sink and bath trap and waste repairs', parent='plumbing',
        title='Leak Under Sink or Bath? Traps & Wastes Fixed | East Sussex | C&B',
        desc='Water in the cupboard under your sink, or a stain on the ceiling below the bath? We find the leak and replace traps, washers and wastes across East Sussex. Call 07534 632490.',
        h1='Leaks under the sink or bath',
        lead='Water in the cupboard under the sink, a swollen cupboard floor or a stain on the ceiling under the bathroom usually means a leaking trap, waste or connector. We find exactly where it\'s coming from and fix it.',
        signs=['Water or damp in the cupboard under the sink', 'The cupboard base is swollen or stained', 'A stain or drip on the ceiling below the bathroom', 'A bad smell from the plughole, which can mean the trap isn\'t holding water'],
        what=[
            ('Finding the leak', 'We run the water and check the trap, the waste, the tap connectors and the pipes, so we fix the real cause rather than guess.'),
            ('Traps and washers', 'A worn washer is a quick fix. A cracked or perished trap gets replaced.'),
            ('Wastes and pipework', 'Sink and bath wastes, and the pipework from them, replaced where needed and tested with a full basin.'),
        ],
        faqs=[
            ('There\'s a stain on the ceiling under my bathroom. What is it?', 'Often a leaking bath trap or waste, or failed shower sealant. Stop using the bath or shower until it\'s checked, as the damage spreads.'),
            ('Is a small drip urgent?', 'It\'s rarely an emergency, but water damage builds up. Put a bowl under it, avoid using that sink, and get it looked at soon.'),
            ('Do you fix leaks in flats?', 'Yes. In flats a leak can reach the neighbours below quickly, so we test everything properly before we leave.'),
        ],
    ),
    dict(
        slug='toilets', nav='Toilet repairs and replacement', service='Toilet repair and replacement', parent='plumbing',
        title='Toilet Repairs, Running Cisterns & Toilet Replacement | East Sussex | C&B',
        desc='Toilet keeps running, won\'t flush or leaks at the base? We repair cisterns and fit new toilets, including concealed cisterns, across East Sussex. Call 07534 632490.',
        h1='Toilet repairs and replacement',
        lead='A toilet that keeps running wastes water all day, and one that won\'t flush first time usually has a worn part inside. We repair cisterns, and fit new toilets when it\'s time for a replacement.',
        signs=['The cistern keeps running or refilling on its own', 'It takes several goes to flush', 'Water leaks round the base of the pan', 'The pan or cistern is cracked, or the toilet rocks'],
        what=[
            ('Cistern repairs', 'Fill valves, flush valves and siphons replaced, so the toilet fills and flushes properly again.'),
            ('New toilets', 'Old toilet removed and taken away, new toilet and cistern fitted, sealed and tested.'),
            ('Concealed cisterns', 'Wall-hung and back-to-wall toilets with a concealed cistern frame, new pipework and isolation valves, boxed in and tiled.'),
        ],
        faqs=[
            ('Why does my toilet keep running?', 'Usually a worn fill valve or flush valve inside the cistern. It\'s normally a repair rather than a new toilet.'),
            ('Will you take the old toilet away?', 'Yes. We remove and dispose of the old toilet and cistern.'),
            ('Can a concealed cistern be reached for repairs?', 'Yes. They\'re reached through the flush plate or an access panel, so you don\'t need to break the tiles.'),
        ],
    ),
    dict(
        slug='showers', nav='Shower replacement, valves and pumps', service='Shower installation and repair', parent='bathrooms',
        title='Shower Replacement, Shower Valves & Shower Pumps | East Sussex | C&B',
        desc='New shower, rainfall shower, faulty shower valve or a shower pump that\'s stopped? We fit and repair showers across Bexhill, Hastings, Eastbourne and East Sussex. Call 07534 632490.',
        h1='Shower replacement, valves and pumps',
        lead='From a new rainfall shower to a shower pump that\'s stopped working, we fit and repair mixer showers, shower valves, risers and pumps.',
        signs=['Weak flow or the temperature keeps changing', 'The shower valve drips or leaks', 'The pump is noisy, cuts out or won\'t start', 'You want a rainfall shower or a more modern valve'],
        what=[
            ('New showers', 'Mixer and rainfall showers, risers and shower heads fitted and tested.'),
            ('Valves', 'Faulty or leaking shower valves replaced, including concealed valves.'),
            ('Pumps and processors', 'Shower pumps and digital shower processors replaced. Pumps suit systems fed from a cold water tank, so we check your system first.'),
        ],
        faqs=[
            ('Will a pump fix my weak shower?', 'It can if your hot and cold water come from a tank in the loft. Pumps shouldn\'t draw straight from the mains, so we check how your water is supplied first.'),
            ('Can you fit an electric shower?', 'We fit the plumbing. The electrical connection has to be done by a registered electrician, which we can arrange.'),
            ('Can you take a shower off for tiling and refit it?', 'Yes. We\'ve done this in Bexhill: shower off, tiling done, then the shower, riser and screen refitted.'),
        ],
    ),
    dict(
        slug='shower-screens-and-trays', nav='Shower screens and trays', service='Shower screen and tray replacement', parent='bathrooms',
        title='Shower Screen & Shower Tray Replacement | East Sussex | C&B',
        desc='Leaking shower tray, cracked tray or a shower screen that\'s failing? We replace shower trays, screens and bath screens across East Sussex. Call 07534 632490.',
        h1='Shower screens and trays',
        lead='Leaks round a shower tray or screen do their damage out of sight, under the floor and in the ceiling below. We replace trays, screens and bath screens and seal them properly.',
        signs=['Water on the floor after a shower', 'Black or peeling silicone round the tray', 'The tray flexes, creaks or is cracked', 'Screen hinges or seals have failed'],
        what=[
            ('Shower trays', 'Old tray out, new tray bedded properly so it can\'t flex, then sealed.'),
            ('Shower and bath screens', 'Shower enclosures and bath screens replaced and sealed.'),
            ('Bath panels', 'Bath panels replaced, with a timber support where needed so they stay put.'),
        ],
        faqs=[
            ('Can I just reseal my shower?', 'If the tray is solid and the leak is only the sealant, resealing can be enough. If the tray moves or is cracked, it needs replacing or the new seal will fail.'),
            ('Will you match my tiles?', 'We work around your existing tiles where we can and make good afterwards.'),
            ('Do you replace bath screens too?', 'Yes, along with bath panels and bath taps.'),
        ],
    ),
    dict(
        slug='radiators-and-trvs', nav='Radiators not heating, TRVs and lockshields', service='Radiator valve and TRV replacement', parent='heating-and-boilers',
        title='Radiator Not Heating? TRV & Lockshield Replacement | East Sussex | C&B',
        desc='Cold radiators, stuck TRVs or valves that do nothing? We replace thermostatic radiator valves and lockshields, and protect your system with inhibitor, across East Sussex. Call 07534 632490.',
        h1='Radiators not heating, TRVs and lockshields',
        lead='One cold radiator, or a valve that doesn\'t seem to do anything, is usually a stuck or worn valve, air in the system or a system that needs balancing. We find the cause and fix it.',
        signs=['A radiator is cold at the top (often air) or at the bottom (often sludge)', 'One radiator stays cold while the rest are hot', 'Turning the TRV makes no difference', 'Valves are leaking or crusted round the spindle'],
        what=[
            ('TRVs', 'Thermostatic radiator valves replaced, so each room heats to the level you set.'),
            ('Lockshields', 'Lockshield valves replaced and the system balanced so every radiator gets its share of heat.'),
            ('Inhibitor', 'Inhibitor added to the heating water to protect the system against corrosion and sludge.'),
        ],
        faqs=[
            ('What\'s a TRV?', 'A thermostatic radiator valve, the numbered knob on the radiator. It turns that radiator down when the room reaches the temperature you\'ve set.'),
            ('What\'s a lockshield?', 'The valve on the other end of the radiator, usually under a plain cap. It\'s set once to balance the system and then left alone.'),
            ('Can you replace all my radiator valves at once?', 'Yes. We\'ve replaced full sets of six TRVs in one visit in both Hastings and St Leonards.'),
        ],
    ),
    dict(
        slug='boiler-servicing', nav='Boiler servicing and gas safety', service='Boiler servicing', parent='heating-and-boilers',
        title='Boiler Servicing & Gas Engineer | Gas Safe Registered | East Sussex | C&B',
        desc='Boiler servicing and gas work across East Sussex by our Gas Safe registered engineer. Keep your boiler safe, efficient and within warranty. Call 07534 632490.',
        h1='Boiler servicing and gas safety',
        lead='A yearly service keeps your boiler safe and running efficiently, and most manufacturers need one to keep the warranty valid. All our gas work is done by our own Gas Safe registered engineer.',
        signs=['It\'s more than a year since the boiler was last serviced', 'The boiler pressure keeps dropping', 'It\'s making new noises or showing error codes', 'Hot water or heating has become unreliable'],
        what=[
            ('Servicing', 'The boiler checked, cleaned and tested to the manufacturer\'s instructions.'),
            ('Repairs and replacements', 'Faults found and fixed, and boiler replacements with the work registered so you get your compliance certificate.'),
            ('Gas safety', 'All gas work by our Gas Safe registered engineer. You can check our registration on the Gas Safe Register.'),
        ],
        faqs=[
            ('How often should a boiler be serviced?', 'Once a year. Most manufacturers need a yearly service to keep the warranty valid.'),
            ('I can smell gas. What should I do?', 'Don\'t use switches or flames, open windows, turn off the gas at the meter if you can, and call the National Gas Emergency Service on 0800 111 999.'),
            ('Is your engineer Gas Safe registered?', 'Yes. All our gas work is done by our own Gas Safe registered engineer.'),
        ],
    ),
    dict(
        slug='bathroom-renovation', nav='Bathroom renovations', service='Bathroom renovation', parent='bathrooms',
        title='Bathroom Renovations & Refits in Bexhill, Hastings, St Leonards | C&B',
        desc='Complete bathroom renovations across East Sussex: tiling, baths, showers, toilets, grab rails and pumps, by one team. Fixed price before we start. Call 07534 632490.',
        h1='Bathroom renovations',
        lead='A full bathroom renovation, or just the parts that need doing. One team for the plumbing, tiling and making good, with a fixed price before we start.',
        signs=['Leaks, failed seals or tiles coming away', 'An old suite you want replacing', 'You need grab rails or an easier-to-use bathroom', 'Weak water pressure to the bath or shower'],
        what=[
            ('Complete renovations', 'Strip out, new bath, shower, toilet and basin, tiling and making good.'),
            ('Concealed cisterns and boxing', 'Pipework hidden behind tiled boxing, with concealed cisterns and isolation valves.'),
            ('Pumps and pressure', 'Pumps fitted where the system suits one, so the bath fills faster and the shower works properly.'),
        ],
        faqs=[
            ('Do you do the tiling?', 'Yes. Tiling is part of our bathroom work.'),
            ('Can you fit grab rails?', 'Yes, as part of a renovation or on their own.'),
            ('Who does the electrics?', 'Bathroom electrics, such as lights and extractor fans, are done by a registered electrician we work with.'),
        ],
    ),
    dict(
        slug='leaking-pipes', nav='Leaking pipes and soil stacks', service='Pipe and leak repairs', parent='plumbing',
        title='Leaking Pipe Repairs, Soil Stacks & Isolation Valves | East Sussex | C&B',
        desc='Leaking pipes, soil stacks and waste pipes repaired, and isolation valves fitted so you can turn off the water at each appliance. East Sussex. Call 07534 632490.',
        h1='Leaking pipes and soil stacks',
        lead='Leaks from pipework, waste pipes and soil stacks, including the ones hidden in lofts and behind boxing. We find them, fix them, and fit isolation valves so a future leak is easier to stop.',
        signs=['Damp patches on walls or ceilings', 'Dripping or staining in the loft', 'A smell of drains indoors, which can mean a leaking soil stack', 'Water you can hear running when nothing is on'],
        what=[
            ('Pipe repairs', 'Leaking joints and sections of pipe replaced.'),
            ('Soil stacks and wastes', 'Leaking sections of soil stack and waste pipe replaced, including in lofts.'),
            ('Isolation valves', 'Valves fitted at taps, toilets and appliances, so you can turn the water off at one spot without shutting off the whole house.'),
        ],
        faqs=[
            ('Where is my stopcock?', 'Usually under the kitchen sink, or where the water main comes into the house. It\'s worth finding it before you need it.'),
            ('Who do I call for a leak outside my property?', 'Your water company. Southern Water covers the Hastings area (0800 820 999) and South East Water covers most of the rest of East Sussex (0333 000 3330).'),
            ('What is an isolation valve?', 'A small valve on the pipe to a tap, toilet or appliance. Turning it lets you stop the water to that one item.'),
        ],
    ),
]
SERVICES = [
    dict(
        slug='air-conditioning',
        nav='Air conditioning',
        title='Air Conditioning Installation & Servicing in East Sussex | C&B',
        desc='Air conditioning supplied, fitted and serviced across East Sussex and Kent by an F-Gas certified engineer. Split systems that cool and heat. Fixed prices. Call 07534 632490.',
        h1='Air conditioning installation in East Sussex',
        lead='Wall-mounted split systems that keep a room cool in summer and warm in winter, sized properly for the space and fitted neatly. All air conditioning work is done by our own F-Gas certified engineer.',
        service='Air conditioning installation and servicing',
        sections=[
            ('New air conditioning', 'We supply and fit wall-mounted split systems for single rooms or several rooms. We look at the size of the room, where the outdoor unit can go and how the pipework will run, then recommend a system that suits the space rather than the biggest one going.'),
            ('Heating as well as cooling', 'A modern split system works as a heat pump, so the same unit can warm a room in winter as well as cool it in summer. Most systems can be controlled from your phone.'),
            ('Servicing and repairs', 'Already have air conditioning? We service and repair existing systems, so they keep running efficiently.'),
            ('Who does the work', 'Air conditioning systems contain refrigerant gas, which can only be handled by a certified engineer. Our engineer who carries out all of our air conditioning work is F-Gas certified.'),
        ],
        faqs=[
            ('Can air conditioning heat my home too?', 'Yes. Split systems are heat pumps, so they can heat as well as cool. Many people use them as the main heat for a conservatory, office or bedroom.'),
            ('Do you service systems you didn\'t fit?', 'Yes. Give us the make and model if you have it, and we\'ll let you know what\'s involved.'),
            ('How much does it cost?', 'It depends on the room, the system and where the units can go. We visit, look at it properly and give you a fixed price before any work starts.'),
        ],
    ),
    dict(
        slug='heating-and-boilers',
        nav='Heating and boilers',
        title='Boilers, Heating & Radiators in East Sussex | C&B',
        desc='Boiler and central heating work across East Sussex and Kent by a Gas Safe registered engineer: boiler swaps, servicing, radiators, TRVs and pumps. Fixed prices. Call 07534 632490.',
        h1='Heating and boiler engineers in East Sussex',
        lead='From a new boiler to a radiator that won\'t warm up. All gas work is done by our own Gas Safe registered engineer.',
        service='Boiler and central heating work',
        sections=[
            ('Boilers', 'Boiler replacements and servicing. When we replace a boiler, we register the work so you get the Building Regulations compliance certificate you\'ll need when you sell the house.'),
            ('Radiators, towel rails and TRVs', 'New radiators and towel rails, moving radiators, and swapping old valves for thermostatic radiator valves (TRVs) so each room heats to the temperature you want.'),
            ('Pumps, valves and controls', 'Faulty pumps, sticking valves, and heating controls that don\'t do what they should. We can also add inhibitor to protect the system from corrosion and sludge.'),
            ('Gas safety', 'By law, gas work must be done by a Gas Safe registered engineer. Our own engineer does all of our gas work, and you can check our registration on the Gas Safe Register.'),
        ],
        faqs=[
            ('One of my radiators won\'t warm up. Can you help?', 'Yes. It\'s often air in the system, a stuck valve or a system that needs balancing, and it\'s usually a quick fix once we\'ve found the cause.'),
            ('Do you service boilers?', 'Yes. An annual service keeps the boiler safe and running efficiently, and most manufacturers need one to keep the warranty valid.'),
            ('Are you Gas Safe registered?', 'Yes. All gas work is done by our own Gas Safe registered engineer. You can check our registration on the Gas Safe Register before we start.'),
        ],
    ),
    dict(
        slug='bathrooms',
        nav='Bathrooms',
        title='Bathroom & Shower Room Fitting in East Sussex | C&B',
        desc='Bathroom and shower room refits across East Sussex and Kent: tiling, showers, trays, screens, toilets, basins and baths. Fixed price before we start. Call 07534 632490.',
        h1='Bathroom fitters in East Sussex',
        lead='Complete bathroom and shower room refits, or just the part that needs doing, finished neatly and sealed properly. One team for the plumbing, tiling and making good.',
        service='Bathroom and shower room refits',
        sections=[
            ('Complete refits', 'We strip out the old bathroom and fit the new one, including the plumbing, tiling and making good. We can supply everything, or fit what you\'ve chosen yourself.'),
            ('Showers', 'New showers, including mixer and rainfall showers, plus shower trays, screens and riser rails. If your water pressure is low, we can fit a shower pump.'),
            ('Toilets, basins and baths', 'Close-coupled and concealed-cistern toilets, basins, vanity units, baths and bath panels, with new taps and wastes.'),
            ('Electrics', 'Bathrooms have strict rules for electrical work, so any electrics, such as a new light or an extractor fan, are done by a registered electrician we work with.'),
        ],
        faqs=[
            ('Can you just replace the shower or the toilet?', 'Yes. Plenty of our work is one part of a bathroom: a new shower, a replacement tray and screen, or a new toilet.'),
            ('Do you do the tiling?', 'Yes. We do the tiling ourselves as part of a refit, as well as smaller jobs like replacing damaged tiles.'),
            ('Can I supply my own suite?', 'Yes. We\'re happy to fit a suite or shower you\'ve bought, and we can advise on what to buy before you order.'),
        ],
    ),
    dict(
        slug='plumbing',
        nav='Plumbing',
        title='Plumber in Bexhill, Hastings & Eastbourne | C&B',
        desc='Local plumbers covering Bexhill, Hastings, St Leonards, Eastbourne and East Sussex: leaks, taps, toilets, sinks, wastes, valves and shower pumps. Small jobs welcome. Call 07534 632490.',
        h1='Plumbers in Bexhill, Hastings and Eastbourne',
        lead='The everyday plumbing jobs, sorted quickly and properly so they stay sorted. Small jobs are welcome.',
        service='Plumbing repairs and installations',
        sections=[
            ('Leaks and drips', 'Leaking traps, wastes, joints and pipework found and fixed, including under sinks, behind baths and in the loft.'),
            ('Taps and sinks', 'New kitchen and bathroom taps, sinks and basins, outside taps, and washers and cartridges replaced on taps that won\'t stop dripping.'),
            ('Toilets and cisterns', 'Running cisterns, leaking toilets and replacement toilets, including concealed cisterns.'),
            ('Valves, pipework and pumps', 'Isolation valves fitted so you can turn the water off at each appliance, pipework moved or replaced, and shower pumps repaired or replaced.'),
        ],
        faqs=[
            ('Do you do small jobs?', 'Yes. A dripping tap, a leaking trap or a running toilet is all in a day\'s work for us.'),
            ('Something is leaking now. What should I do?', 'Turn the water off at the stopcock (often under the kitchen sink), then call us. We\'ll tell you honestly how soon we can get to you.'),
            ('Which areas do you cover?', f'East Sussex and Kent, including {TOWNS_LINE}.'),
        ],
    ),
]


# ---------------------------------------------------------------------------
# Real Checkatrade reviews (first name + initial, job, postcode district). Update the count as reviews come in.
# ---------------------------------------------------------------------------
CHECKATRADE = dict(url='https://www.checkatrade.com/trades/cunninghambaker', score='10', count=19)
REVIEWS = [
    dict(quote='Kitchen taps replaced. Friendly, efficient and good advice given. Would use again.', name='Lyn P', job='Plumbing', district='BN21'),
    dict(quote='They were flexible around our availability.', name='Matt P', job='Bathroom fitting', district='TN38'),
    dict(quote='Arrived on time and were very efficient.', name='Alison S', job='Shower repair', district='TN39'),
]

# Icons (24x24, stroked) for the service rows
ICONS = {
    'plumbing': 'M3 12V8h11v4H3zm5-4V4M5 4h6m3 5h4q4 0 4 4v3h-4v-2q0-2-2-2h-2M4 12v4H1V5h3v3m16 11v2',
    'heating-and-boilers': 'M12 2c1 6-6 7-3 12 2-1 4-3 5-6 4 3 6 6 5 9a7.5 7.5 0 0 1-14-1c-1-5 4-8 7-14z',
    'bathrooms': 'M2 12h20M3 12q0 7 5 7h8q5 0 5-7M5 12V5a2 2 0 0 1 4 0m-2 1h4M7 19l-1 2m11-2 1 2',
    'air-conditioning': 'M12 2v20M3.3 7l17.4 10M3.3 17 20.7 7M9 4l3 3 3-3M9 20l3-3 3 3M3 10l4-1-1-4m12 14-1-4 4-1M3 14l4 1-1 4M18 5l-1 4 4 1',
    'building-work': 'M3 21V9l9-7 9 7v12H3m6 0v-8h6v8',
}
# Order and one-line summaries for the service rows
SERVICE_ROWS = [
    ('plumbing', 'Plumbing', 'Leak repairs, taps, toilets and pipework'),
    ('heating-and-boilers', 'Heating and boilers', 'Boiler servicing, replacements and radiators'),
    ('bathrooms', 'Bathrooms', 'Refits, tiling and walk-in showers'),
    ('air-conditioning', 'Air conditioning', 'Single and multi-room systems'),
    ('building-work', 'Building work', 'Carpentry, stud walls and brickwork'),
]

# "Help us bring the right parts": what to tell us, per service
TIPS = {
    'plumbing': [
        ('Leaks under the sink', 'Let us know if it drips all the time or only when you empty the sink. That helps us work out what to bring.'),
        ('Taps and toilets', 'A tap that won\'t turn off or a toilet that keeps filling can often be repaired without replacing the whole fitting.'),
        ('New kitchens', 'Send over your kitchen plan so we can see where the sink, dishwasher and washing machine need to go.'),
    ],
    'heating-and-boilers': [
        ('Boiler servicing and replacement', 'If you know the make and model, include it in your enquiry. For a replacement, tell us how many bathrooms you have and where the boiler sits now.'),
        ('Cold radiators', 'Let us know how many radiators are affected and whether you\'re still getting hot water.'),
        ('Moving a radiator', 'Changing the layout of a room? Show us where you\'d like the radiator and we\'ll talk through the pipework.'),
    ],
    'bathrooms': [
        ('Keeping part of your bathroom', 'Tell us what you\'d like to keep. We can replace individual fittings and work around the rest of the room.'),
        ('Choosing a shower', 'Send us a link to the one you like. We can check it suits your plumbing before you order it.'),
        ('Planning a full refit', 'Start with a few photos and a rough budget. Tell us what bothers you about the room now and what you\'d like to change.'),
    ],
    'air-conditioning': [
        ('Choosing a unit', 'Room dimensions, windows and the direction they face help us work out what size unit you need.'),
        ('Where it goes', 'We\'ll look at the best place for the indoor unit and where the outdoor unit and pipework can go.'),
        ('Repairs and servicing', 'If you already have a unit, include the make and model and any error code in your message.'),
    ],
    'building-work': [
        ('Carpentry', 'We can box in exposed pipes and build stud walls as part of a bathroom refit.'),
        ('Brickwork', 'We also take on small brickwork repairs. Tell us where the damage is and roughly how much needs repairing.'),
        ('Finishing the room', 'Ask us to include the tiling and any repairs to the walls in your bathroom quote.'),
    ],
}

BUILDING = dict(
    slug='building-work',
    nav='Building work',
    title='Carpentry, Stud Walls & Small Building Work in East Sussex | C&B',
    desc='Boxing in, stud walls, carpentry, small brickwork repairs, tiling and making good across East Sussex and Kent, often alongside a bathroom or heating job. Call 07534 632490.',
    h1='Carpentry and small building work',
    lead='Carpentry, stud walls, small brickwork repairs and making good. Usually alongside a bathroom or heating job, so it\'s all in one quote and one team.',
    service='Carpentry and small building work',
    sections=[
        ('Boxing in and stud walls', 'Exposed pipes boxed in neatly, and stud walls built to make space for a new layout, a concealed cistern or a shower.'),
        ('Carpentry', 'Bath panel supports, cupboards hung, and the timber work that comes with moving a bathroom or kitchen around.'),
        ('Small brickwork repairs', 'Small brickwork repairs. Tell us where the damage is and roughly how much needs repairing, and we\'ll let you know if it\'s one for us.'),
        ('Tiling and making good', 'Tiling, filling and making good after plumbing and heating work, so the room is finished properly rather than left for someone else.'),
    ],
    faqs=[
        ('Do you only do building work alongside plumbing?', 'Mostly it\'s part of a bathroom or heating job, but we\'re happy to look at small standalone jobs too. Call and tell us what it is.'),
        ('Can you box in pipes and tile over it?', 'Yes. We\'ve boxed in a concealed cistern and its new pipework and tiled the boxing in Bexhill.'),
        ('How big a building job do you take on?', 'Smaller jobs: boxing in, stud walls, carpentry, tiling and small brickwork repairs. Tell us what it is and we\'ll say honestly if it\'s one for us.'),
    ],
)
SERVICES.append(BUILDING)

# What to tell us, per common job (shown on the job pages)
TELL = {
    'tap-replacement': 'Tell us which tap it is, whether it drips from the spout or leaks underneath, and send a photo of the tap and the pipes below it if you can.',
    'leak-under-sink': 'Let us know if it drips all the time or only when you empty the sink. That helps us work out what to bring.',
    'toilets': 'Tell us whether it keeps running, won\'t flush first time or is leaking, and whether it\'s a normal or a concealed cistern.',
    'showers': 'Send us a link to the shower you like. We can check it suits your plumbing before you order it. For a fault, tell us the make and what it\'s doing.',
    'shower-screens-and-trays': 'Tell us where the water is getting out, whether the tray moves when you stand on it, and send a photo of the corner where it leaks.',
    'radiators-and-trvs': 'Let us know how many radiators are affected and whether you\'re still getting hot water.',
    'boiler-servicing': 'If you know the make and model, include it in your enquiry, along with when it was last serviced.',
    'bathroom-renovation': 'Start with a few photos and a rough budget. Tell us what bothers you about the room now and what you\'d like to change.',
    'leaking-pipes': 'Tell us where you can see the water or staining, and whether it\'s worse when a tap is running, a toilet is flushed or the heating is on.',
}
