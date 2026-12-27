# Signe des pairs · Test causal de tous les couples

64 ajustements/rejeux, 16 SHA Bitstamp natifs 2018–21, quatre actifs, fixtures OK. 361 TRAIN/365 TEST 2019, 726/731 en 2020/21, mêmes dates que diagnostic oracle. Les labels de TEST avaient été lus pour diagnostic avant le protocole : ce lot est une **vérification exploratoire de transport**, non indépendant ; aucune sélection d'un pair, comparaisons toutes fixées, réserve fermée. TWIN gelé non apparié, aucun ordre ni gain financier déduit.

| Cible | TEST | LAST | MAJ | COUNT | FULL | PAIR-01 | PAIR-02 | PAIR-12 | LAG-FULL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 % | 51.005 % | 51.968 % | 51.420 % | 51.354 % | 49.674 % | 50.639 % | 50.523 % |
| ETH | 2019 | 56.510 % | 54.276 % | 53.396 % | 53.689 % | 54.385 % | 53.278 % | 56.696 % | 56.794 % |
| XRP | 2019 | 58.100 % | 58.937 % | 56.267 % | 57.119 % | 57.572 % | 57.051 % | 57.655 % | 54.796 % |
| LTC | 2019 | 53.709 % | 53.311 % | 53.086 % | 56.344 % | 56.164 % | 55.788 % | 53.168 % | 52.538 % |
| BTC | 2020–2021 | 57.362 % | 57.362 % | 59.011 % | 57.515 % | 58.110 % | 58.517 % | 57.736 % | 56.372 % |
| ETH | 2020–2021 | 55.271 % | 57.538 % | 55.506 % | 53.158 % | 55.492 % | 55.672 % | 54.401 % | 54.746 % |
| XRP | 2020–2021 | 56.684 % | 57.538 % | 57.029 % | 56.366 % | 56.480 % | 58.037 % | 53.794 % | 55.555 % |
| LTC | 2020–2021 | 53.245 % | 54.245 % | 51.533 % | 53.628 % | 53.496 % | 55.018 % | 52.971 % | 54.985 % |

**Résultat intéressant BTC 2020/21 : COUNT 59,011 %** (vs LAST/MAJ 57,362 %, +1,649 pp, borne descriptive +0,725 pp ; 22 décisions modifiées, 16 réparations et 6 dégradations). Bat également LAG-FULL 56,372 %, borne +0,650 pp. Mais en 2019 COUNT 51,968 % vs LAST 51,005 % (+0,963 pp, borne −0,940 pp ; 10 réparations, 7 dégradations), ce n'est pas une réplication confirmée. Oracle COUNT récent 59,495 %, donc la simplicité capte une grande partie de ce plafond empirique ; plafond du couple XRP/LTC 60,270 % se réduit à **57,736 % causal**, 37 réparations/35 dégradations, borne −1,390 pp. Aucune des trois paires n'a de borne positive vs LAST sur les deux fenêtres. FULL 57,515 %, borne −1,390 pp. L'augmentation du vocabulaire peut dégrader la généralisation par rapport au compte de pairs en hausse (0..3).

ETH récent MAJ 57,538 % (borne +0,893 pp) déjà connu, COUNT ne le dépasse pas ; XRP et LTC aucun gain transporté. **COUNT BTC est une piste exploratoire, pas un 60 % confirmé** et pas une comparaison appariée aux anciennes références CUT/TWIN. Ne pas modifier le nombre de signes ou seuil sur les mêmes dates. La suite rigoureuse consiste à vérifier la stabilité interannuelle et l'activation réelle à critères fixes, sans reconstruire un oracle ni ouvrir réserve. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
