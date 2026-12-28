# Ouvertures des pairs J+1 : le vote des corps change peu l'information directionnelle

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 80 évaluations, 16 fichiers natifs vérifiés, 1 176 fixtures exactes. Quatre cibles simultanées, TRAIN 330 puis 695 jours, DEV 365 puis 731 ; dates communes non indépendantes. Les deux canaux d'une bougie fermée sont séparés, sans assimiler l'écart d'ouverture au spread.

| Cible (2020/21) | LAST | COUNT | GAP-VOTE | BODY-VOTE | GAP-DOMINANT | GAP-REL-RANGE | OPPOSE | LAG-GAP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 57,362 % | 59,011 % | 53,017 % | 58,450 % | 58,097 % | 58,885 % | 53,568 % | 54,350 % |
| ETH | 55,271 % | 55,506 % | 52,260 % | 53,311 % | 55,561 % | 55,354 % | 53,999 % | 51,899 % |
| XRP | 56,684 % | 57,029 % | 54,291 % | 55,727 % | 56,831 % | 57,159 % | 54,895 % | 53,847 % |
| LTC | 53,245 % | 51,533 % | 51,146 % | 50,926 % | 52,156 % | 51,533 % | 49,839 % | 48,728 % |

BTC : gap et corps des pairs opposés sur 1 049/2 193 observations pair-jour, gap dominant seulement 57. Le vote des corps diffère du vote binaire close sur 27/731 dates ; la direction change 69 fois pour BODY-VOTE ajusté (effet de réestimation et non simple substitution sur 27 dates). BODY-VOTE 58,450 % vs COUNT 59,011 %, +1 réponse brute nette mais BA inférieure, borne −2,601 pp ; GAP-VOTE 53,017 %, −44 net. GAP-REL-RANGE 58,885 %, une seule bascule dommageable. Pas de gain établi face à COUNT ni de transfert aux autres cibles ; XRP GAP-REL-RANGE +1 net mais borne 0, et borne négative vs LAST. 2019 LAG-GAP BTC 56,209 %, puis 54,350 % en 2020/21. BODY-NET-DELTA est une reparamétrisation exacte de BODY-VOTE lorsque COUNT est connu : le net binaire des trois peers est 2*(COUNT mod 4)−3 ; soustraire cette valeur est bijectif. Un lissage nominal différent peut cependant modifier les probabilités. Leur BA et nombre de bascules sont ici identiques sur les huit fenêtres, sans que cela suffise seul à prouver identité vectorielle. Ne pas traiter les deux bras comme nouvelles informations indépendantes.

Aucun re-tune, aucune promotion, CUT/TWIN descriptifs non appariés, réserve fermée. Code et agrégats seulement ; le premier export stdout était tronqué, le même script figé a été réexécuté vers fichier et le JSON complet vérifié.
