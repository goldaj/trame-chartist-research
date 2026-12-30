# Excursions contiguës du résidu inter-actifs J+1

**Conclusion : aucune promotion.** L'ordre des excursions du résidu n'améliore pas LAST de manière robuste. Voir [préenregistrement](PREREGISTRATION.md). Réserve 2022–2026 fermée.

## Méthode
Même corpus Kraken BTC/ETH/XRP/LTC, 16 empreintes SHA-256 vérifiées, 148 dates TRAIN et fenêtres 2019, 2020–21. Code sur huit jours clôturés : amplitude du meilleur intervalle positif et négatif contigu, ordre de fin selon l'égalité spécifiée, sur les retours natifs ou sur le résidu du facteur médian des trois autres actifs. Les coefficients de classes sont appris sur TRAIN, cinq observations par classe sinon LAST. FACTOR-ORDER décrit le facteur sans résidu, RES-BAG retire la contiguïté, REV inverse l'ordre résiduel, LAG7 retarde la médiane de sept jours. Les plafonds par cellule connaissent les réponses : ils ne sont pas des modèles causaux. Le support est TRAIN seul, pas TRAIN+CAL. Les champs distinctNativeOrder comparent les codes entiers ; pour JOINT, les alphabets sont de tailles différentes et ce compte n'est pas une distance de sémantique.

24/24 BA du parent turnover restituées (LAST/COUNT/RES-Q). 72 scores nouveaux, 96 au total. 6 561 mots synthétiques, vérification brute/linéaire, inversion et échelle, 188 préfixes, vérification de la conservation résidu+facteur. Deux exécutions identiques (3,165 s et 2,994 s), SHA-256 a02c758a368796a39e7421b4fe9f3c3d0a184e6345adcd2ff7f52708744e192f du JSON produit par le script. Le JSON publié est une sérialisation des mêmes agrégats, sans données brutes. Python 3.12.16, NumPy 2.3.5. Voir backtest.py pour l'ordre des six répertoires d'entrée et les empreintes des fichiers.

## Scores
BA %, b = borne basse unilatérale 95% de la différence en points (bootstrap circulaire 30 jours, 1 000 tirages), R/D = réparations/dommages contre LAST ajusté.

| Actif | Période | Variante | BA | b LAST | b COUNT | R/D | Support | Oracle soutenu |
|---|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | LAST | 51,005 | — | — | — | — | — |
| BTC | 2019 | COUNT | 51,651 | — | — | — | — | — |
| BTC | 2019 | RES-Q | 51,005 | 0,000 | -3,619 | 0/0 | 365/365 | 54,413 |
| BTC | 2019 | NAT-EXC | 46,983 | -10,151 | -10,293 | 72/87 | 365/365 | 53,902 |
| BTC | 2019 | NAT-ORDER | 51,005 | 0,000 | -3,619 | 0/0 | 364/365 | 56,293 |
| BTC | 2019 | RES-EXC | 50,225 | -2,655 | -5,421 | 13/15 | 365/365 | 55,375 |
| BTC | 2019 | RES-ORDER | 51,005 | 0,000 | -3,619 | 0/0 | 355/365 | 51,791 |
| BTC | 2019 | RES-JOINT | 51,005 | 0,000 | -3,619 | 0/0 | 219/365 | 54,147 |
| BTC | 2019 | FACTOR-ORDER | 51,005 | 0,000 | -3,619 | 0/0 | 365/365 | 55,794 |
| BTC | 2019 | RES-BAG | 49,743 | -3,363 | -5,567 | 8/12 | 345/365 | 57,137 |
| BTC | 2019 | RES-ORDER-REV | 51,005 | 0,000 | -3,619 | 0/0 | 355/365 | 52,219 |
| BTC | 2019 | RES-ORDER-LAG7 | 51,005 | 0,000 | -3,619 | 0/0 | 363/365 | 57,788 |
| BTC | 2020–21 | LAST | 57,362 | — | — | — | — | — |
| BTC | 2020–21 | COUNT | 57,365 | — | — | — | — | — |
| BTC | 2020–21 | RES-Q | 57,362 | 0,000 | -2,303 | 0/0 | 731/731 | 57,362 |
| BTC | 2020–21 | NAT-EXC | 49,622 | -12,113 | -12,148 | 137/191 | 731/731 | 57,657 |
| BTC | 2020–21 | NAT-ORDER | 57,362 | 0,000 | -2,303 | 0/0 | 727/731 | 57,362 |
| BTC | 2020–21 | RES-EXC | 55,428 | -3,621 | -4,493 | 36/43 | 731/731 | 57,362 |
| BTC | 2020–21 | RES-ORDER | 57,362 | 0,000 | -2,303 | 0/0 | 726/731 | 57,362 |
| BTC | 2020–21 | RES-JOINT | 57,362 | 0,000 | -2,303 | 0/0 | 425/731 | 57,969 |
| BTC | 2020–21 | FACTOR-ORDER | 57,362 | 0,000 | -2,303 | 0/0 | 727/731 | 57,362 |
| BTC | 2020–21 | RES-BAG | 54,748 | -4,667 | -5,358 | 27/40 | 669/731 | 57,362 |
| BTC | 2020–21 | RES-ORDER-REV | 57,362 | 0,000 | -2,303 | 0/0 | 726/731 | 57,362 |
| BTC | 2020–21 | RES-ORDER-LAG7 | 57,362 | 0,000 | -2,303 | 0/0 | 729/731 | 57,362 |
| ETH | 2019 | LAST | 56,510 | — | — | — | — | — |
| ETH | 2019 | COUNT | 52,652 | — | — | — | — | — |
| ETH | 2019 | RES-Q | 53,818 | -6,400 | -2,522 | 36/43 | 365/365 | 56,510 |
| ETH | 2019 | NAT-EXC | 53,678 | -8,338 | -4,622 | 47/58 | 365/365 | 56,510 |
| ETH | 2019 | NAT-ORDER | 56,510 | 0,000 | 0,528 | 0/0 | 364/365 | 56,510 |
| ETH | 2019 | RES-EXC | 54,070 | -8,482 | -4,529 | 64/73 | 365/365 | 56,510 |
| ETH | 2019 | RES-ORDER | 56,510 | 0,000 | 0,528 | 0/0 | 365/365 | 56,510 |
| ETH | 2019 | RES-JOINT | 53,620 | -8,638 | -5,037 | 76/87 | 219/365 | 56,687 |
| ETH | 2019 | FACTOR-ORDER | 56,510 | 0,000 | 0,528 | 0/0 | 365/365 | 56,510 |
| ETH | 2019 | RES-BAG | 56,833 | -5,218 | -1,441 | 56/55 | 365/365 | 56,833 |
| ETH | 2019 | RES-ORDER-REV | 51,085 | -9,204 | -4,793 | 45/61 | 365/365 | 56,510 |
| ETH | 2019 | RES-ORDER-LAG7 | 56,510 | 0,000 | 0,528 | 0/0 | 364/365 | 56,510 |
| ETH | 2020–21 | LAST | 55,271 | — | — | — | — | — |
| ETH | 2020–21 | COUNT | 57,356 | — | — | — | — | — |
| ETH | 2020–21 | RES-Q | 52,546 | -5,321 | -7,804 | 59/94 | 731/731 | 55,449 |
| ETH | 2020–21 | NAT-EXC | 51,638 | -7,985 | -10,023 | 144/163 | 731/731 | 55,271 |
| ETH | 2020–21 | NAT-ORDER | 55,271 | 0,000 | -4,131 | 0/0 | 729/731 | 55,271 |
| ETH | 2020–21 | RES-EXC | 50,698 | -8,775 | -10,847 | 149/178 | 731/731 | 55,271 |
| ETH | 2020–21 | RES-ORDER | 55,271 | 0,000 | -4,131 | 0/0 | 723/731 | 55,271 |
| ETH | 2020–21 | RES-JOINT | 52,109 | -7,000 | -8,739 | 165/174 | 428/731 | 55,271 |
| ETH | 2020–21 | FACTOR-ORDER | 55,271 | 0,000 | -4,131 | 0/0 | 725/731 | 55,271 |
| ETH | 2020–21 | RES-BAG | 51,141 | -8,240 | -10,319 | 136/159 | 731/731 | 55,575 |
| ETH | 2020–21 | RES-ORDER-REV | 50,307 | -7,120 | -9,581 | 68/123 | 723/731 | 55,271 |
| ETH | 2020–21 | RES-ORDER-LAG7 | 55,271 | 0,000 | -4,131 | 0/0 | 726/731 | 55,271 |
| XRP | 2019 | LAST | 58,100 | — | — | — | — | — |
| XRP | 2019 | COUNT | 56,267 | — | — | — | — | — |
| XRP | 2019 | RES-Q | 50,558 | -14,228 | -13,137 | 89/119 | 365/365 | 58,100 |
| XRP | 2019 | NAT-EXC | 51,267 | -13,119 | -11,948 | 85/109 | 365/365 | 58,100 |
| XRP | 2019 | NAT-ORDER | 58,100 | 0,000 | -1,278 | 0/0 | 365/365 | 58,281 |
| XRP | 2019 | RES-EXC | 53,137 | -8,968 | -8,440 | 63/80 | 365/365 | 58,100 |
| XRP | 2019 | RES-ORDER | 58,100 | 0,000 | -1,278 | 0/0 | 365/365 | 58,100 |
| XRP | 2019 | RES-JOINT | 54,668 | -7,217 | -6,238 | 52/57 | 210/365 | 58,658 |
| XRP | 2019 | FACTOR-ORDER | 58,100 | 0,000 | -1,278 | 0/0 | 365/365 | 58,100 |
| XRP | 2019 | RES-BAG | 53,982 | -6,992 | -5,715 | 39/48 | 328/365 | 58,100 |
| XRP | 2019 | RES-ORDER-REV | 58,100 | 0,000 | -1,278 | 0/0 | 365/365 | 58,100 |
| XRP | 2019 | RES-ORDER-LAG7 | 57,217 | -3,696 | -3,747 | 39/37 | 359/365 | 58,100 |
| XRP | 2020–21 | LAST | 56,684 | — | — | — | — | — |
| XRP | 2020–21 | COUNT | 55,998 | — | — | — | — | — |
| XRP | 2020–21 | RES-Q | 49,312 | -11,552 | -10,578 | 158/206 | 731/731 | 56,684 |
| XRP | 2020–21 | NAT-EXC | 50,378 | -10,356 | -9,350 | 135/180 | 731/731 | 56,684 |
| XRP | 2020–21 | NAT-ORDER | 56,684 | 0,000 | -1,261 | 0/0 | 728/731 | 56,684 |
| XRP | 2020–21 | RES-EXC | 53,197 | -7,097 | -6,061 | 132/155 | 731/731 | 56,684 |
| XRP | 2020–21 | RES-ORDER | 56,684 | 0,000 | -1,261 | 0/0 | 728/731 | 56,684 |
| XRP | 2020–21 | RES-JOINT | 51,566 | -7,300 | -6,897 | 63/110 | 397/731 | 56,684 |
| XRP | 2020–21 | FACTOR-ORDER | 56,684 | 0,000 | -1,261 | 0/0 | 727/731 | 56,684 |
| XRP | 2020–21 | RES-BAG | 51,405 | -7,809 | -6,998 | 61/109 | 671/731 | 56,684 |
| XRP | 2020–21 | RES-ORDER-REV | 56,684 | 0,000 | -1,261 | 0/0 | 728/731 | 56,684 |
| XRP | 2020–21 | RES-ORDER-LAG7 | 53,704 | -4,825 | -4,391 | 42/70 | 728/731 | 56,684 |
| LTC | 2019 | LAST | 53,709 | — | — | — | — | — |
| LTC | 2019 | COUNT | 54,557 | — | — | — | — | — |
| LTC | 2019 | RES-Q | 53,498 | -3,230 | -4,052 | 28/28 | 365/365 | 54,032 |
| LTC | 2019 | NAT-EXC | 51,667 | -6,126 | -6,475 | 68/75 | 317/365 | 53,926 |
| LTC | 2019 | NAT-ORDER | 53,709 | 0,000 | -3,429 | 0/0 | 365/365 | 55,323 |
| LTC | 2019 | RES-EXC | 50,743 | -5,477 | -6,824 | 25/35 | 365/365 | 54,047 |
| LTC | 2019 | RES-ORDER | 53,251 | -4,299 | -4,220 | 61/61 | 361/365 | 53,709 |
| LTC | 2019 | RES-JOINT | 54,917 | -0,976 | -2,464 | 24/19 | 229/365 | 55,781 |
| LTC | 2019 | FACTOR-ORDER | 53,438 | -3,261 | -4,139 | 36/36 | 365/365 | 54,827 |
| LTC | 2019 | RES-BAG | 50,863 | -6,667 | -7,150 | 46/55 | 365/365 | 53,784 |
| LTC | 2019 | RES-ORDER-REV | 53,709 | 0,000 | -3,429 | 0/0 | 361/365 | 54,827 |
| LTC | 2019 | RES-ORDER-LAG7 | 53,709 | 0,000 | -3,429 | 0/0 | 297/365 | 53,709 |
| LTC | 2020–21 | LAST | 53,245 | — | — | — | — | — |
| LTC | 2020–21 | COUNT | 51,372 | — | — | — | — | — |
| LTC | 2020–21 | RES-Q | 52,735 | -2,426 | -1,527 | 51/61 | 731/731 | 53,978 |
| LTC | 2020–21 | NAT-EXC | 48,632 | -8,266 | -6,639 | 131/164 | 625/731 | 54,193 |
| LTC | 2020–21 | NAT-ORDER | 53,245 | 0,000 | -0,458 | 0/0 | 723/731 | 53,245 |
| LTC | 2020–21 | RES-EXC | 52,763 | -1,833 | -1,039 | 36/44 | 731/731 | 54,482 |
| LTC | 2020–21 | RES-ORDER | 53,261 | -2,807 | -0,853 | 102/114 | 724/731 | 53,261 |
| LTC | 2020–21 | RES-JOINT | 53,815 | -1,615 | -0,365 | 37/37 | 497/731 | 53,815 |
| LTC | 2020–21 | FACTOR-ORDER | 51,791 | -3,838 | -2,493 | 57/75 | 724/731 | 53,245 |
| LTC | 2020–21 | RES-BAG | 51,572 | -4,085 | -2,947 | 68/89 | 731/731 | 54,452 |
| LTC | 2020–21 | RES-ORDER-REV | 53,245 | 0,000 | -0,458 | 0/0 | 724/731 | 53,915 |
| LTC | 2020–21 | RES-ORDER-LAG7 | 53,245 | 0,000 | -0,458 | 0/0 | 576/731 | 53,245 |

## Interprétation et décision

- BTC 2020–21 : NAT-EXC 49,622 %, RES-EXC 55,428 %, gain robuste sur le natif faible (+1,977 pp borne), mais 36 réparations classe 1 et 43 dommages classe 0 contre LAST 57,362 %, borne −3,621 pp. Le support intégral 731/731 ne garantit pas de bon classement des cellules ; plafond soutenu exact LAST.
- RES-ORDER génère 392 codes différents de NAT-ORDER (même alphabet), 726/731 dates soutenues, **zéro décision changée** contre LAST. Son témoin REV et le témoin LAG7 reproduisent LAST. RES-JOINT : 425/731 soutenues, plafond 57,969 %, réel 57,362 %, aucune différence de décision. En 2019 les mêmes ordres se ramènent également à LAST (51,005 %). La variante résiduelle ne fournit pas de signal directionnel supplémentaire.
- XRP 2019 : le meilleur plafond libre de tout le lot, RES-JOINT 59,638 %, reste inférieur à 60 % ; soutenu 58,658 % (210/365). Réel 54,668 %, 52 R et 57 D, b −7,217 LAST. Le maximum réel du panel, 58,100 %, est une réplique LAST. LTC JOINT 54,917 en 2019 puis 53,815 en 2020–21, bornes LAST −0,976 et −1,615 pp, pas de transport robuste.
- 34/72 répliques exactes de LAST. 0/72 bornes positives LAST, 4 contre COUNT (toutes des alias LAST), 0/72 atteignent 60 %. Aucun plafond, libre ou soutenu, n'atteint 60 %. Aucune preuve d'avantage de ces nouvelles cellules.

**Arrêt de cette famille sur ce panel, sans nouveau seuil.** Poursuivre les autres grammaires et l'analyse des informations nouvelles, pas la réoptimisation de ce lot.
