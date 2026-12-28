# Apprentissage en ligne sur COUNT multi-actifs

Préenregistrement `9a9cefdae4aab668e82695fd7528101caa078939`, 32 fixtures PA, 16 SHA-256 validés, 80 évaluations. 346/711 TRAIN et 365/731 DEV selon fenêtre. Même support pour dix bras par cible. Après chaque prévision la vraie réponse révélée met les comptes/poids à jour ; aucune information future. Pas de nouvel ajustement d'hyperparamètre.

| Cible/fenêtre | LAST | COUNT | COUNT online | PA cell gelé | PA cell online | AVG gelé | AVG online | PA linéaire gelé | PA linéaire online | PA cell retard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 | 51.968 | 51.968 | 51.968 | 49.228 | 51.968 | 51.968 | 51.005 | 48.699 | 49.228 |
| ETH 2019 | 56.510 | 53.396 | 54.502 | 53.396 | 54.541 | 53.396 | 53.190 | 55.413 | 55.697 | 54.541 |
| XRP 2019 | 58.100 | 56.689 | 56.176 | 56.689 | 56.433 | 57.345 | 57.021 | 57.474 | 56.410 | 56.433 |
| LTC 2019 | 53.709 | 53.724 | 55.248 | 53.724 | 53.138 | 53.949 | 53.724 | 53.724 | 52.725 | 53.138 |
| BTC 2020 | 57.362 | 59.011 | 59.063 | 59.011 | 58.640 | 59.011 | 59.011 | 57.362 | 57.166 | 58.514 |
| ETH 2020 | 55.271 | 55.506 | 57.054 | 55.506 | 53.670 | 58.394 | 57.579 | 55.271 | 53.368 | 53.904 |
| XRP 2020 | 56.684 | 57.029 | 56.570 | 57.029 | 57.162 | 57.538 | 57.668 | 58.278 | 56.888 | 57.162 |
| LTC 2020 | 53.245 | 51.533 | 53.088 | 51.533 | 52.641 | 51.986 | 52.992 | 54.710 | 52.646 | 52.382 |

BA en %. BTC récent : COUNT-ONLINE 59,063 % contre COUNT 59,011 %, une seule prévision nette supplémentaire, borne descriptive −0,517 pp. PA cell online 58,640 %, une prévision nette perdue ; PA moyen gelé et online reproduisent COUNT. En 2019 COUNT online identique tandis que PA cell dégrade 9 décisions nettes. BTC ne valide pas l'apprentissage en ligne. ETH récent COUNT online 57,054 %, +10 correctes nettes et borne +0,399 pp vs COUNT. Cependant 2019 la borne est négative. AVG cell **gelé** 58,394 %, +19 nettes vs COUNT, borne +1,209 pp, supérieur à AVG online 57,579 %, +14 nettes ; le gain ne prouve pas l'utilité de l'actualisation. LTC COUNT online +12 correctes nettes et borne +0,200 pp vs COUNT, mais 53,088 % inférieur à LAST 53,245 %. Le PA linéaire gelé atteint 54,710 %, online 52,646 %. XRP PA cell online +4 correctes nettes vs COUNT mais borne négative. Certains scores COUNT sont différents des anciens lots à amorce plus courte, les comparaisons restent internes. Les quatre cibles sont corrélées, pas des répétitions indépendantes. Les dates historiques ont déjà été explorées : pas de promotion, pas de rapprochement à TWIN apparié. Données Bitstamp préexistantes, recherche non commerciale, aucune redistribution de prix, poids ni décisions par origine.

Reproduction : `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP LTC` avec archives natives SHA-256 dans code. Les métriques JSON donnent les bornes, changements et réparations par classe.