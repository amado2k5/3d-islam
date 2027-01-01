# Meshy prompts: next batch (mosques 11-20)

How to use them: Meshy image-to-3D (multi-image) with text guidance. Upload the primary image plus 2-3 others. Negative prompt: people, cars, cranes, scaffolding, trees, text, thin wires, floating parts, surrounding buildings.

After generating: run tools/local_repair.py at 170 and 210 mm; only a PASS goes on to a test print. Sale files stay private.
If Meshy output fails validation, a parametric generator in tools/generators/ is the fallback (as done for 14 models so far).

## hagia-sophia

**Prompt:** Architectural scale model of Hagia Sophia, Istanbul, current form: massive shallow central dome ringed by 40 small arched windows, two half-domes east and west, huge buttresses, pink-ochre plastered walls, four slender Ottoman minarets with pencil caps at the corners; flat base. Solid, watertight, thick walls, minarets at least 2.5 mm, no floating parts, printable.

**Reference images** (Wikimedia Commons; check the licence on each file page before commercial use):
- primary: File:Hagia Sophia from Northwest, 2024.jpg. CC0, 2024-08-10. https://commons.wikimedia.org/wiki/File:Hagia_Sophia_from_Northwest,_2024.jpg
- west: File:The Hagia Sophia Grand Mosque, Istanbul, Türkiye (53807697806).jpg. CC0, Taken on 1. https://commons.wikimedia.org/wiki/File:The_Hagia_Sophia_Grand_Mosque,_Istanbul,_T%C3%BCrkiye_(53807697806).jpg
- 2025: File:Aja Sofija.jpg. CC0, 2025-08-16. https://commons.wikimedia.org/wiki/File:Aja_Sofija.jpg
- aerial: File:Fatihistanbul.jpg. CC0, 2022-07-19. https://commons.wikimedia.org/wiki/File:Fatihistanbul.jpg
- 2024: File:Ayasofya’nın dış bölümü.jpg. CC BY 4.0, 2024-07-17. https://commons.wikimedia.org/wiki/File:Ayasofya%E2%80%99n%C4%B1n_d%C4%B1%C5%9F_b%C3%B6l%C3%BCm%C3%BC.jpg

## suleymaniye

**Prompt:** Architectural scale model of the Süleymaniye Mosque, Istanbul: grey stone, large central dome with two half-domes and cascading small domes, arcaded forecourt with domed porticoes, four tall minarets with ten balconies in total and lead pencil caps; flat base. Solid, watertight, thick walls, no floating parts, printable.

**Reference images** (Wikimedia Commons; check the licence on each file page before commercial use):
- primary: File:SüleymaniyeMosqueIstanbul.jpg. CC0, 2022-07-16. https://commons.wikimedia.org/wiki/File:S%C3%BCleymaniyeMosqueIstanbul.jpg
- side: File:Süleymaniye Mosque (29070456258).jpg. CC BY 2.0, 2018-05-28. https://commons.wikimedia.org/wiki/File:S%C3%BCleymaniye_Mosque_(29070456258).jpg
- skyline: File:Istanbul 2018 (39872531725).jpg. CC BY 2.0, 2018-03-08. https://commons.wikimedia.org/wiki/File:Istanbul_2018_(39872531725).jpg
- courtyard-facade: File:Süleymaniye Mosque (42041577335).jpg. CC BY 2.0, 2018-05-28. https://commons.wikimedia.org/wiki/File:S%C3%BCleymaniye_Mosque_(42041577335).jpg

## blue-mosque

**Prompt:** Architectural scale model of the Sultan Ahmed (Blue) Mosque, Istanbul: cascading grey lead domes (central dome, four half-domes, smaller domes), six slender minarets with balconies and pencil caps, arcaded forecourt with small domes; flat base. Solid, watertight, thick walls, minarets at least 2.5 mm, no floating parts, printable.

**Reference images** (Wikimedia Commons; check the licence on each file page before commercial use):
- primary: File:Sultan Ahmed I Mosque in 2026 01.jpg. CC BY 4.0, 2026-08-20. https://commons.wikimedia.org/wiki/File:Sultan_Ahmed_I_Mosque_in_2026_01.jpg
- domes: File:Sultan Ahmed I Mosque in 2026 10.jpg. CC BY 4.0, 2026-08-20. https://commons.wikimedia.org/wiki/File:Sultan_Ahmed_I_Mosque_in_2026_10.jpg
- courtyard-minarets: File:Sultan Ahmed I Mosque in 2026 08.jpg. CC BY 4.0, 2026-08-20. https://commons.wikimedia.org/wiki/File:Sultan_Ahmed_I_Mosque_in_2026_08.jpg
- fountain: File:Sultan Ahmed I Mosque in 2026 05.jpg. CC BY 4.0, 2026-08-20. https://commons.wikimedia.org/wiki/File:Sultan_Ahmed_I_Mosque_in_2026_05.jpg
- Gap: no single exterior view shows all 6 minarets; add an aerial photo if one is found.

## selimiye

**Prompt:** Architectural scale model of the Selimiye Mosque, Edirne: one very large central dome on an octagonal base with eight buttress turrets, four very tall slender fluted minarets with three balconies each at the corners, domed forecourt; flat base. Solid, watertight, thick walls, minarets at least 2.5 mm, printable.

**Reference images** (Wikimedia Commons; check the licence on each file page before commercial use):
- primary: File:Selimiye Cami, Mimar Sinan'ın Ustalık Eseri 2015.jpg. CC0, 2015-02-01. https://commons.wikimedia.org/wiki/File:Selimiye_Cami,_Mimar_Sinan%27%C4%B1n_Ustal%C4%B1k_Eseri_2015.jpg
- front: File:Selimiye camii.JPG. Public domain, 2006-09-19. https://commons.wikimedia.org/wiki/File:Selimiye_camii.JPG
- side: File:Bahçeden Selimiye... - panoramio.jpg. CC BY 3.0, Taken on 7. https://commons.wikimedia.org/wiki/File:Bah%C3%A7eden_Selimiye..._-_panoramio.jpg
- 2026: File:Selimiye Camii 05.jpg. CC BY-SA 4.0, 2026-11-05. https://commons.wikimedia.org/wiki/File:Selimiye_Camii_05.jpg

## imam-mosque-isfahan

**Prompt:** Architectural scale model of the Shah (Imam) Mosque, Isfahan: turquoise tiled bulbous double dome on a high drum, tall iwan portal flanked by two minarets, four-iwan courtyard with arcades, second pair of minarets on the qibla iwan; flat base. Solid, watertight, thick walls, no floating parts, printable.

**Reference images** (Wikimedia Commons; check the licence on each file page before commercial use):
- primary: File:Masjed-e Shah (20848992680).jpg. CC BY 2.0, 2015-08-14. https://commons.wikimedia.org/wiki/File:Masjed-e_Shah_(20848992680).jpg
- courtyard: File:Courtyard iwans Shah Mosque Isfahan 2014 (2).jpg. CC BY 3.0 pl, 2014-04-07. https://commons.wikimedia.org/wiki/File:Courtyard_iwans_Shah_Mosque_Isfahan_2014_(2).jpg
- iwan-dome: File:Courtyard iwan Shah Mosque Isfahan 2014 (3).jpg. CC BY 3.0 pl, 2014-04-07. https://commons.wikimedia.org/wiki/File:Courtyard_iwan_Shah_Mosque_Isfahan_2014_(3).jpg
- iwan-2017: File:2017-09-5 Iran, Esfahan, Shah Mosque.jpg. CC BY 4.0, 2017-09-05. https://commons.wikimedia.org/wiki/File:2017-09-5_Iran,_Esfahan,_Shah_Mosque.jpg

## sheikh-lotfollah

**Prompt:** Architectural scale model of the Sheikh Lotfollah Mosque, Isfahan: single cream-and-turquoise tiled dome on a low drum, no minarets, square chamber, recessed tiled entrance portal; flat base. Solid, watertight, thick walls, printable.

**Reference images** (Wikimedia Commons; check the licence on each file page before commercial use):
- primary: File:Masjed-e Sheikh Lotfollah (20849085198).jpg. CC BY 2.0, Taken on 1. https://commons.wikimedia.org/wiki/File:Masjed-e_Sheikh_Lotfollah_(20849085198).jpg
- front-2008: File:That Glorious Dome, Masjid-i Shaykh Lotfallah (14473711682).jpg. CC BY 2.0, 2008-10-11. https://commons.wikimedia.org/wiki/File:That_Glorious_Dome,_Masjid-i_Shaykh_Lotfallah_(14473711682).jpg
- dome: File:Masjed-e Sheikh Lotfollah (21010909456).jpg. CC BY 2.0, Taken on 1. https://commons.wikimedia.org/wiki/File:Masjed-e_Sheikh_Lotfollah_(21010909456).jpg
- dome-3q: File:Masjed-e-Sheikh Lotfallah (2060320333).jpg. CC BY 2.0, 2007-11-08. https://commons.wikimedia.org/wiki/File:Masjed-e-Sheikh_Lotfallah_(2060320333).jpg

## djenne

**Prompt:** Architectural scale model of the Great Mosque of Djenné, Mali: mud-brick walls with rounded buttresses and pinnacles, three tower-like minarets on the qibla facade with egg-shaped finials, protruding palm beams (torons) as short stubs at least 1.5 mm thick, raised platform; flat base. Solid, watertight, printable.

**Reference images** (Wikimedia Commons; check the licence on each file page before commercial use):
- primary: File:The Great Mosque of Djenné in Mali is the largest mud brick building in the world. (32931594225).jpg. CC BY 2.0, 2009-04-16. https://commons.wikimedia.org/wiki/File:The_Great_Mosque_of_Djenn%C3%A9_in_Mali_is_the_largest_mud_brick_building_in_the_world._(32931594225).jpg
- facade-2005: File:Grand Mosque of Djenne (6863773).jpg. CC BY 2.0, 2005-03-19. https://commons.wikimedia.org/wiki/File:Grand_Mosque_of_Djenne_(6863773).jpg
- entrance: File:Mosque entrance (6862566).jpg. CC BY 2.0, 2005-03-19. https://commons.wikimedia.org/wiki/File:Mosque_entrance_(6862566).jpg
- historic-1909: File:La grande et magnifique mosquée en "banco" de Djenné - Paul Deringère - btv1b101038218.jpg. Public domain, 1909date Q. https://commons.wikimedia.org/wiki/File:La_grande_et_magnifique_mosqu%C3%A9e_en_%22banco%22_de_Djenn%C3%A9_-_Paul_Dering%C3%A8re_-_btv1b101038218.jpg

## badshahi

**Prompt:** Architectural scale model of the Badshahi Mosque, Lahore: red sandstone with white marble inlay, three white marble onion domes on the prayer hall, four tall octagonal corner minarets with solid pavilion tops, large courtyard, grand gateway; flat base. Solid, watertight, thick walls, no floating parts, printable.

**Reference images** (Wikimedia Commons; check the licence on each file page before commercial use):
- primary: File:Badshahi Mosque in Lahore ,Pakistan 06.jpg. CC BY 4.0, 2024-03-07. https://commons.wikimedia.org/wiki/File:Badshahi_Mosque_in_Lahore_,Pakistan_06.jpg
- three-quarter: File:Main chamber of Badshahi Mosque 2006.jpg. CC BY 2.5, 13 May 200. https://commons.wikimedia.org/wiki/File:Main_chamber_of_Badshahi_Mosque_2006.jpg
- elevated: File:Badshahi Masjid @ Walled City @ Lahore (15469795901).jpg. CC BY 2.0, 2014-10-04. https://commons.wikimedia.org/wiki/File:Badshahi_Masjid_@_Walled_City_@_Lahore_(15469795901).jpg
- gateway: File:Badshahi Mosque in Lahore ,Pakistan 03.jpg. CC BY 4.0, 2024-03-07. https://commons.wikimedia.org/wiki/File:Badshahi_Mosque_in_Lahore_,Pakistan_03.jpg

## jama-masjid-delhi

**Prompt:** Architectural scale model of the Jama Masjid, Delhi: red sandstone and white marble, three white marble onion domes with black stripes, two tall striped minarets, raised courtyard on a plinth with three domed gateways reached by wide stairs; flat base. Solid, watertight, thick walls, printable.

**Reference images** (Wikimedia Commons; check the licence on each file page before commercial use):
- primary: File:Jama Masjid inner courtyard, Delhi.jpg. CC BY 2.0, 2010-07-14. https://commons.wikimedia.org/wiki/File:Jama_Masjid_inner_courtyard,_Delhi.jpg
- detail: File:Mosque (572796406).jpg. CC BY 2.0, 2004-08-22. https://commons.wikimedia.org/wiki/File:Mosque_(572796406).jpg
- detail: File:Jama Masjid, Domes and minarets, Old Delhi, India.jpg. CC BY 4.0, 2007-09-27. https://commons.wikimedia.org/wiki/File:Jama_Masjid,_Domes_and_minarets,_Old_Delhi,_India.jpg
- context: File:Jama Masjid evening view.jpg. CC0, 2024-03-20. https://commons.wikimedia.org/wiki/File:Jama_Masjid_evening_view.jpg

## bibi-khanym

**Prompt:** Architectural scale model of the Bibi-Khanym Mosque, Samarkand (restored form): huge iwan portal with two flanking minarets, main sanctuary with a turquoise ribbed dome on a tall drum, two smaller side domes, courtyard with corner minarets; flat base. Solid, watertight, thick walls, printable.

**Reference images** (Wikimedia Commons; check the licence on each file page before commercial use):
- primary: File:Bibixonim masjidi 2023.jpg. CC0, 2023-09-25. https://commons.wikimedia.org/wiki/File:Bibixonim_masjidi_2023.jpg
- detail: File:Bibixonim masjidi Dome 2023.jpg. CC0, 2023-09-25. https://commons.wikimedia.org/wiki/File:Bibixonim_masjidi_Dome_2023.jpg
- detail: File:Bibi-Khanum Mosque.jpg. Public domain, 2010-09-21. https://commons.wikimedia.org/wiki/File:Bibi-Khanum_Mosque.jpg
- context: File:La mosquée Bibi Khanoum (Samarcande, Ouzbékistan) (5649244668).jpg. CC BY 2.0, 2011-03-27. https://commons.wikimedia.org/wiki/File:La_mosqu%C3%A9e_Bibi_Khanoum_(Samarcande,_Ouzb%C3%A9kistan)_(5649244668).jpg
