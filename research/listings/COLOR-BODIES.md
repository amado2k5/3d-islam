# Colour-body checks (multicolour packages)

tools/check_color_bodies.py: each colour body checked on its own (watertight, winding, shells, colour regions narrower than 0.8 mm per layer), plus pairwise overlap and the volume match with the single-body file. Geometry stays private.

| Model | Size | Result | Issues | Bodies |
|---|---|---|---|---|
| al-aqsa-qibli | large-210 | PASS | - | base: wt=y shells=1 vol=118.7cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=4 vol=84.1cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=1 vol=694.3cm3 narrow=0.00% (9 mm3) |
| al-aqsa-qibli | main-170 | PASS | - | base: wt=y shells=1 vol=63.0cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=4 vol=44.6cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=1 vol=368.3cm3 narrow=0.00% (7 mm3) |
| al-azhar | large-210 | PASS | - | base: wt=y shells=1 vol=127.0cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=1 vol=363.8cm3 narrow=0.00% (3 mm3) / tips: wt=y shells=6 vol=0.2cm3 narrow=0.00% (0 mm3) |
| al-azhar | main-170 | PASS | - | base: wt=y shells=1 vol=67.4cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=1 vol=193.0cm3 narrow=0.00% (2 mm3) / tips: wt=y shells=6 vol=0.1cm3 narrow=0.00% (0 mm3) |
| al-nuri-mosul | large-210 | PASS | - | base: wt=y shells=1 vol=160.5cm3 narrow=0.00% (0 mm3) / brick: wt=y shells=2 vol=254.2cm3 narrow=0.00% (1 mm3) / dome: wt=y shells=2 vol=11.4cm3 narrow=0.00% (0 mm3) |
| al-nuri-mosul | main-170 | PASS | - | base: wt=y shells=1 vol=85.2cm3 narrow=0.00% (0 mm3) / brick: wt=y shells=2 vol=134.8cm3 narrow=0.00% (1 mm3) / dome: wt=y shells=2 vol=6.1cm3 narrow=0.00% (0 mm3) |
| al-qarawiyyin | large-210 | PASS | - | base: wt=y shells=1 vol=144.7cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=15 vol=48.1cm3 narrow=0.01% (6 mm3) / walls: wt=y shells=2 vol=290.4cm3 narrow=0.00% (0 mm3) |
| al-qarawiyyin | main-170 | PASS | - | base: wt=y shells=1 vol=76.8cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=15 vol=25.5cm3 narrow=0.02% (6 mm3) / walls: wt=y shells=2 vol=154.1cm3 narrow=0.00% (0 mm3) |
| arabesque-girih-tile | native | PASS | - | strap: wt=y shells=6 vol=10.6cm3 narrow=0.00% (0 mm3) / tile: wt=y shells=5 vol=48.2cm3 narrow=0.01% (3 mm3) |
| badshahi | large-210 | PASS | - | base: wt=y shells=1 vol=111.3cm3 narrow=0.00% (0 mm3) / marble: wt=y shells=13 vol=19.0cm3 narrow=0.00% (0 mm3) / red: wt=y shells=1 vol=127.7cm3 narrow=0.00% (1 mm3) |
| badshahi | main-170 | PASS | - | base: wt=y shells=1 vol=59.1cm3 narrow=0.00% (0 mm3) / marble: wt=y shells=13 vol=10.1cm3 narrow=0.00% (0 mm3) / red: wt=y shells=1 vol=67.7cm3 narrow=0.00% (1 mm3) |
| bibi-khanym | large-210 | PASS | - | base: wt=y shells=1 vol=111.7cm3 narrow=0.00% (0 mm3) / brick: wt=y shells=1 vol=237.8cm3 narrow=0.00% (2 mm3) / tile: wt=y shells=12 vol=128.4cm3 narrow=0.00% (2 mm3) |
| bibi-khanym | main-170 | PASS | - | base: wt=y shells=1 vol=59.3cm3 narrow=0.00% (0 mm3) / brick: wt=y shells=1 vol=126.2cm3 narrow=0.00% (2 mm3) / tile: wt=y shells=12 vol=68.1cm3 narrow=0.00% (2 mm3) |
| blue-mosque | large-210 | PASS | - | base: wt=y shells=1 vol=96.8cm3 narrow=0.00% (0 mm3) / lead: wt=y shells=32 vol=25.6cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=8 vol=270.9cm3 narrow=0.00% (1 mm3) |
| blue-mosque | main-170 | PASS | - | base: wt=y shells=1 vol=51.4cm3 narrow=0.00% (0 mm3) / lead: wt=y shells=32 vol=13.6cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=8 vol=143.7cm3 narrow=0.00% (1 mm3) |
| cordoba | large-210 | PASS | - | base: wt=y shells=1 vol=125.2cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=20 vol=41.9cm3 narrow=0.00% (1 mm3) / stone: wt=y shells=3 vol=283.7cm3 narrow=0.01% (29 mm3) |
| cordoba | main-170 | PASS | - | base: wt=y shells=1 vol=66.4cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=20 vol=22.2cm3 narrow=0.00% (1 mm3) / stone: wt=y shells=3 vol=150.5cm3 narrow=0.01% (19 mm3) |
| djenne | large-210 | PASS | - | base: wt=y shells=1 vol=144.2cm3 narrow=0.00% (0 mm3) / mud: wt=y shells=1 vol=507.3cm3 narrow=0.00% (11 mm3) |
| djenne | main-170 | PASS | - | base: wt=y shells=1 vol=76.5cm3 narrow=0.00% (0 mm3) / mud: wt=y shells=1 vol=269.1cm3 narrow=0.00% (9 mm3) |
| dome-of-the-rock | large-210 | PASS | - | base: wt=y shells=1 vol=190.5cm3 narrow=0.00% (0 mm3) / gold: wt=y shells=1 vol=127.5cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=1 vol=157.1cm3 narrow=0.00% (0 mm3) / walls: wt=y shells=2 vol=1301.0cm3 narrow=0.00% (27 mm3) |
| dome-of-the-rock | main-170 | PASS | - | base: wt=y shells=1 vol=101.0cm3 narrow=0.00% (0 mm3) / gold: wt=y shells=1 vol=67.7cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=1 vol=83.4cm3 narrow=0.00% (0 mm3) / walls: wt=y shells=2 vol=690.2cm3 narrow=0.00% (21 mm3) |
| great-mosque-kairouan | large-210 | PASS | - | base: wt=y shells=1 vol=105.9cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=1 vol=262.9cm3 narrow=0.00% (3 mm3) |
| great-mosque-kairouan | main-170 | PASS | - | base: wt=y shells=1 vol=56.2cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=1 vol=139.5cm3 narrow=0.00% (3 mm3) |
| great-mosque-samarra | large-210 | PASS | - | base: wt=y shells=1 vol=91.7cm3 narrow=0.00% (0 mm3) / brick: wt=y shells=2 vol=27.3cm3 narrow=0.00% (0 mm3) |
| great-mosque-samarra | main-170 | PASS | - | base: wt=y shells=1 vol=48.6cm3 narrow=0.00% (0 mm3) / brick: wt=y shells=2 vol=14.5cm3 narrow=0.00% (0 mm3) |
| hagia-sophia | large-210 | PASS | - | base: wt=y shells=1 vol=160.5cm3 narrow=0.00% (0 mm3) / lead: wt=y shells=7 vol=67.3cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=5 vol=1070.9cm3 narrow=0.00% (7 mm3) |
| hagia-sophia | main-170 | PASS | - | base: wt=y shells=1 vol=85.1cm3 narrow=0.00% (0 mm3) / lead: wt=y shells=7 vol=35.7cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=5 vol=568.1cm3 narrow=0.00% (6 mm3) |
| ibn-tulun | large-210 | PASS | - | base: wt=y shells=1 vol=162.6cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=2 vol=167.8cm3 narrow=0.00% (6 mm3) |
| ibn-tulun | main-170 | PASS | - | base: wt=y shells=1 vol=86.3cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=2 vol=89.0cm3 narrow=0.01% (5 mm3) |
| imam-mosque-isfahan | large-210 | PASS | - | base: wt=y shells=1 vol=137.7cm3 narrow=0.00% (0 mm3) / tile: wt=y shells=10 vol=97.5cm3 narrow=0.00% (0 mm3) / walls: wt=y shells=3 vol=301.9cm3 narrow=0.00% (1 mm3) |
| imam-mosque-isfahan | main-170 | PASS | - | base: wt=y shells=1 vol=73.1cm3 narrow=0.00% (0 mm3) / tile: wt=y shells=10 vol=51.7cm3 narrow=0.00% (0 mm3) / walls: wt=y shells=3 vol=160.2cm3 narrow=0.00% (1 mm3) |
| inv-armillary | large-210 | PASS | - | rings: wt=y shells=1 vol=143.7cm3 narrow=0.00% (3 mm3) / stand: wt=y shells=1 vol=141.1cm3 narrow=0.00% (0 mm3) |
| inv-armillary | main-170 | PASS | - | rings: wt=y shells=1 vol=51.1cm3 narrow=0.00% (2 mm3) / stand: wt=y shells=1 vol=50.1cm3 narrow=0.00% (0 mm3) |
| inv-celestial-globe | large-210 | PASS | - | globe: wt=y shells=1 vol=3246.1cm3 narrow=0.00% (2 mm3) / stand: wt=y shells=1 vol=209.0cm3 narrow=0.00% (0 mm3) |
| inv-celestial-globe | main-170 | PASS | - | globe: wt=y shells=1 vol=1190.4cm3 narrow=0.00% (2 mm3) / stand: wt=y shells=1 vol=76.7cm3 narrow=0.00% (0 mm3) |
| inv-jazari-elephant | large-210 | PASS | - | gold: wt=y shells=2 vol=60.2cm3 narrow=0.00% (0 mm3) / grey: wt=y shells=1 vol=800.5cm3 narrow=0.00% (2 mm3) / red: wt=y shells=1 vol=361.0cm3 narrow=0.00% (0 mm3) |
| inv-jazari-elephant | main-170 | PASS | - | gold: wt=y shells=2 vol=21.4cm3 narrow=0.00% (0 mm3) / grey: wt=y shells=1 vol=284.5cm3 narrow=0.00% (1 mm3) / red: wt=y shells=1 vol=128.3cm3 narrow=0.00% (0 mm3) |
| jama-masjid-delhi | large-210 | PASS | - | base: wt=y shells=1 vol=146.2cm3 narrow=0.00% (0 mm3) / marble: wt=y shells=14 vol=39.3cm3 narrow=0.00% (0 mm3) / red: wt=y shells=5 vol=383.4cm3 narrow=0.00% (1 mm3) |
| jama-masjid-delhi | main-170 | PASS | - | base: wt=y shells=1 vol=77.5cm3 narrow=0.00% (0 mm3) / marble: wt=y shells=14 vol=20.8cm3 narrow=0.00% (0 mm3) / red: wt=y shells=5 vol=203.4cm3 narrow=0.00% (1 mm3) |
| masjid-an-nabawi | large-210 | PASS | - | base: wt=y shells=1 vol=109.6cm3 narrow=0.00% (0 mm3) / building: wt=y shells=1 vol=255.2cm3 narrow=0.01% (14 mm3) / green: wt=y shells=1 vol=0.7cm3 narrow=0.00% (0 mm3) / metal: wt=y shells=11 vol=0.3cm3 narrow=0.00% (0 mm3) |
| masjid-an-nabawi | main-170 | PASS | - | base: wt=y shells=1 vol=58.1cm3 narrow=0.00% (0 mm3) / building: wt=y shells=1 vol=135.4cm3 narrow=0.01% (12 mm3) / green: wt=y shells=1 vol=0.4cm3 narrow=0.00% (0 mm3) / metal: wt=y shells=11 vol=0.2cm3 narrow=0.00% (0 mm3) |
| muhammad-ali | large-210 | PASS | - | base: wt=y shells=1 vol=86.5cm3 narrow=0.00% (0 mm3) / lead: wt=y shells=26 vol=14.0cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=1 vol=227.9cm3 narrow=0.00% (1 mm3) |
| muhammad-ali | main-170 | PASS | - | base: wt=y shells=1 vol=45.9cm3 narrow=0.00% (0 mm3) / lead: wt=y shells=26 vol=7.4cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=1 vol=120.9cm3 narrow=0.00% (0 mm3) |
| quba-mosque | large-210 | PASS | - | base: wt=y shells=1 vol=105.7cm3 narrow=0.00% (0 mm3) / building: wt=y shells=1 vol=380.8cm3 narrow=0.00% (16 mm3) / metal: wt=y shells=4 vol=0.2cm3 narrow=0.00% (0 mm3) |
| quba-mosque | main-170 | PASS | - | base: wt=y shells=1 vol=56.1cm3 narrow=0.00% (0 mm3) / building: wt=y shells=1 vol=202.0cm3 narrow=0.01% (14 mm3) / metal: wt=y shells=4 vol=0.1cm3 narrow=0.00% (0 mm3) |
| req-green-dome | large-x1.4 | PASS | - | base: wt=y shells=1 vol=101.2cm3 narrow=0.00% (0 mm3) / gold: wt=y shells=1 vol=0.9cm3 narrow=0.00% (0 mm3) / green: wt=y shells=1 vol=235.8cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=1 vol=600.8cm3 narrow=0.00% (2 mm3) |
| req-green-dome | native | PASS | - | base: wt=y shells=1 vol=36.9cm3 narrow=0.00% (0 mm3) / gold: wt=y shells=1 vol=0.3cm3 narrow=0.00% (0 mm3) / green: wt=y shells=1 vol=85.9cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=1 vol=219.0cm3 narrow=0.00% (2 mm3) |
| req-kaaba | large-x1.4 | PASS | - | base: wt=y shells=1 vol=211.2cm3 narrow=0.00% (0 mm3) / black: wt=y shells=2 vol=3494.4cm3 narrow=0.00% (5 mm3) / gold: wt=y shells=3 vol=237.2cm3 narrow=0.00% (0 mm3) |
| req-kaaba | native | PASS | - | base: wt=y shells=1 vol=77.0cm3 narrow=0.00% (0 mm3) / black: wt=y shells=2 vol=1273.5cm3 narrow=0.00% (4 mm3) / gold: wt=y shells=3 vol=86.4cm3 narrow=0.00% (0 mm3) |
| selimiye | large-210 | PASS | - | base: wt=y shells=1 vol=113.4cm3 narrow=0.00% (0 mm3) / lead: wt=y shells=29 vol=20.5cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=2 vol=353.9cm3 narrow=0.00% (1 mm3) |
| selimiye | main-170 | PASS | - | base: wt=y shells=1 vol=60.1cm3 narrow=0.00% (0 mm3) / lead: wt=y shells=29 vol=10.9cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=2 vol=187.7cm3 narrow=0.00% (1 mm3) |
| sheikh-lotfollah | large-210 | PASS | - | base: wt=y shells=1 vol=174.1cm3 narrow=0.00% (0 mm3) / dome: wt=y shells=1 vol=168.7cm3 narrow=0.00% (0 mm3) / tile: wt=y shells=3 vol=130.1cm3 narrow=0.00% (3 mm3) / walls: wt=y shells=1 vol=742.9cm3 narrow=0.00% (9 mm3) |
| sheikh-lotfollah | main-170 | PASS | - | base: wt=y shells=1 vol=92.4cm3 narrow=0.00% (0 mm3) / dome: wt=y shells=1 vol=89.5cm3 narrow=0.00% (0 mm3) / tile: wt=y shells=3 vol=69.0cm3 narrow=0.00% (3 mm3) / walls: wt=y shells=1 vol=394.1cm3 narrow=0.00% (7 mm3) |
| suleymaniye | large-210 | PASS | - | base: wt=y shells=1 vol=107.8cm3 narrow=0.00% (0 mm3) / lead: wt=y shells=37 vol=39.8cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=6 vol=275.8cm3 narrow=0.00% (0 mm3) |
| suleymaniye | main-170 | PASS | - | base: wt=y shells=1 vol=57.2cm3 narrow=0.00% (0 mm3) / lead: wt=y shells=37 vol=21.1cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=6 vol=146.3cm3 narrow=0.00% (0 mm3) |
| sultan-hassan | large-210 | PASS | - | base: wt=y shells=1 vol=129.8cm3 narrow=0.00% (0 mm3) / dome: wt=y shells=4 vol=19.7cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=4 vol=681.8cm3 narrow=0.00% (2 mm3) |
| sultan-hassan | main-170 | PASS | - | base: wt=y shells=1 vol=68.9cm3 narrow=0.00% (0 mm3) / dome: wt=y shells=4 vol=10.5cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=4 vol=361.7cm3 narrow=0.00% (1 mm3) |
| umayyad-mosque | large-210 | PASS | - | base: wt=y shells=1 vol=105.6cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=9 vol=31.7cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=2 vol=217.2cm3 narrow=0.01% (22 mm3) |
| umayyad-mosque | main-170 | PASS | - | base: wt=y shells=1 vol=56.0cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=9 vol=16.8cm3 narrow=0.00% (0 mm3) / stone: wt=y shells=2 vol=115.2cm3 narrow=0.00% (4 mm3) |
| xian-great-mosque | large-210 | PASS | - | base: wt=y shells=1 vol=57.7cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=6 vol=19.8cm3 narrow=0.00% (0 mm3) / walls: wt=y shells=4 vol=55.8cm3 narrow=0.00% (1 mm3) |
| xian-great-mosque | main-170 | PASS | - | base: wt=y shells=1 vol=30.6cm3 narrow=0.00% (0 mm3) / roof: wt=y shells=6 vol=10.5cm3 narrow=0.00% (0 mm3) / walls: wt=y shells=4 vol=29.6cm3 narrow=0.00% (0 mm3) |
| zeena-bunting | native | PASS | - | flag: wt=y shells=2 vol=26.8cm3 narrow=0.00% (0 mm3) / motif: wt=y shells=2 vol=1.6cm3 narrow=0.01% (0 mm3) |
| zeena-crescent-star | large-210 | PASS | - | base: wt=y shells=1 vol=92.5cm3 narrow=0.00% (0 mm3) / moon: wt=y shells=1 vol=276.1cm3 narrow=0.00% (0 mm3) |
| zeena-crescent-star | main-170 | PASS | - | base: wt=y shells=1 vol=38.7cm3 narrow=0.00% (0 mm3) / moon: wt=y shells=1 vol=115.6cm3 narrow=0.00% (0 mm3) |
| zeena-eid-sign | native | PASS | - | plate: wt=y shells=1 vol=43.0cm3 narrow=0.00% (0 mm3) / text: wt=y shells=10 vol=4.5cm3 narrow=0.00% (0 mm3) |
