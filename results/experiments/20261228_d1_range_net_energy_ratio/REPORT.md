# J+1 · Excursions de range et énergie nette

[Protocole](PROTOCOL.md) 1c55d1445e751c46803d35756cea9f8e64addc7e. 4 096 fixtures positives ×10, erreur maximale 0 dans cet alphabet ; 42 évaluations sur six périodes. Pas de prix après 2021.

| Période | TRAIN | N | LAST | RANGE | NET | RATIO | JOINT | LAG | RELATIVE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1057 | 365 | 44.059 % | 45.766 % | 45.151 % | 47.187 % | 47.781 % | 47.719 % | 44.059 % |
| 2016 | 1422 | 366 | 46.932 % | 54.020 % | 51.731 % | 48.764 % | 51.795 % | 50.925 % | 45.659 % |
| 2017 | 1788 | 365 | 46.597 % | 49.394 % | 49.963 % | 48.867 % | 47.553 % | 47.965 % | 45.800 % |
| 2018 | 2153 | 365 | 44.368 % | 49.877 % | 50.014 % | 53.977 % | 50.114 % | 50.667 % | 50.264 % |
| 2019 | 2518 | 365 | 51.005 % | 50.905 % | 52.945 % | 51.055 % | 51.719 % | 52.331 % | 51.321 % |
| 2020–21 | 2883 | 731 | 57.362 % | 52.723 % | 52.524 % | 51.399 % | 53.309 % | 53.204 % | 57.665 % |

**Attention au support :** les 30 origines initiales supplémentaires nécessaires au calcul de la médiane changent l'apprentissage de LAST. Le score LAST 2018 est 44,368 %, orientation inversée par rapport au témoin des lots à démarrage plus court (55,632 %). Donc les gains apparents 2018 contre LAST ne prouvent pas un apport incrémental réplicable. Tous les bras ici ont un support commun. RATIO 2018 53,977 % (+9,608 pp vs LAST, borne +2,759), mais les bornes contre JOINT, RELATIVE et LAG restent négatives. 2020–21 RATIO 51,399 % (161R/203H, borne −10,543 pp contre LAST), et 95/731 états RANGE et NET discordent. RELATIVE 57,665 % contre LAST 57,362 %, 23 réparations/20 dommages, +0,303 pp, borne −1,227 pp ; il dépasse JOINT (borne +1,861 pp) et LAG (borne +1,555 pp) mais pas LAST de façon établie. Le rapport d'énergie n'est pas un meilleur contexte que ses témoins. Prochain travail, si pertinent, reproduire à support TRAIN commun et non sélectionner les anciennes orientations. TWIN gelé non apparié, aucun 60 % confirmé ; réserve fermée.

[Code](run.js) · [Agrégats](metrics.json)
