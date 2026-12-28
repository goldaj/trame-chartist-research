# Couplage transversal des énergies range/net J+1
Protocole avant calcul : 6118f2d1810e4bbace04b33356b34d4dfdf6d2aa. 16 SHA, calendrier commun et bornes 2018–2021 vérifiés, 64 fixtures, 20 triplets légaux ; 24/64 associations diffèrent après rotation malgré marges identiques. TRAIN 326 puis 691, DEV 365 puis 731 par actif. Les scores COUNT reproduisent à l'arrondi les huit références du précédent test calendrier (le nombre de TRAIN est légèrement réduit, donc pas une reproduction des probabilités ou une identité des décisions affirmée sans vecteur).

| Actif / fenêtre | LAST | COUNT | R | N | MARGINS | COUPLE | ROT | LAG | COUPLE : borne vs COUNT / MARGINS / ROT (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| BTC 2019–2019 | 51,005 | 51,968 | 52,317 | 53,100 | 54,296 | 54,562 | 54,213 | 54,098 | -3,343 / -0,472 / -0,847 |
| BTC 2020–2021 | 57,362 | 59,011 | 50,131 | 54,904 | 51,905 | 51,678 | 51,574 | 53,483 | -11,425 / -0,643 / -0,828 |
| ETH 2019–2019 | 56,510 | 53,396 | 53,552 | 51,357 | 54,346 | 54,081 | 53,816 | 53,373 | -2,846 / -0,785 / -0,781 |
| ETH 2020–2021 | 55,271 | 55,506 | 54,358 | 53,004 | 52,867 | 53,267 | 52,687 | 51,540 | -5,239 / -0,763 / -0,254 |
| XRP 2019–2019 | 58,100 | 56,689 | 54,970 | 56,131 | 59,412 | 59,487 | 59,849 | 57,647 | -2,813 / -0,575 / -1,794 |
| XRP 2020–2021 | 56,684 | 57,029 | 56,029 | 56,492 | 56,014 | 56,594 | 55,237 | 56,527 | -3,510 / -0,136 / 0,259 |
| LTC 2019–2019 | 53,709 | 54,332 | 55,188 | 56,577 | 54,962 | 54,429 | 54,429 | 55,863 | -4,677 / -1,109 / -0,854 |
| LTC 2020–2021 | 53,245 | 51,533 | 47,722 | 47,619 | 46,926 | 47,315 | 47,361 | 46,430 | -7,232 / -0,405 / -1,124 |

**Résultat.** BTC 2019, COUPLE 54,562 % contre COUNT 51,968 % (63 réparations/53 dommages, borne −3,343 pp) ; MARGINS 54,296 % et ROT 54,213 %. En 2020/21, COUPLE 51,678 % contre COUNT 59,011 % (126R/183H, −11,425 pp), 152/731 intersections changent avec la rotation et 196 avec le lag. L'information de couplage n'est pas algébriquement redondante, mais ni utile ni transportée ici. XRP 2020/21 dépasse ROT en borne (+0,259 pp) mais pas MARGINS (−0,136) ou COUNT (−3,510). Aucune borne positive COUPLE vs COUNT dans les huit fenêtres, pas de promotion. Modèle très fragmenté (160 états légaux contre 8), NLL équilibrée BTC 0,813 vs 0,689 récente : la richesse seule ne résout pas la rareté. Ne pas ajuster les seuils/longueurs après coup. TWIN 56,317 % descriptif seulement ; aucun 60 % confirmé.

64 évaluations, 8 fenêtres et 8 bras, pas d'expériences indépendantes. [Code](run.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP2018-21> <LTC2018-21>`. Aucune réserve ni sortie individuelle publiée.
