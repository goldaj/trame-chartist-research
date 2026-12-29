# Sélection d'époques par feedback causal J+1

Deux replays identiques sur historique borné au 31 décembre 2021, empreinte vérifiée, 256 fixtures de classement et 116 contrôles des préfixes des features, invariance du choix aux labels artificiellement modifiés du contexte courant. Les décodeurs d'époque sont figés, la sélection peut changer à chaque origine d'après les 90 réponses strictement précédentes et les 90 contextes non étiquetés. Les réponses réellement disponibles après TRAIN sont utilisées sans fuite ; pas de mise à jour des poids. COUNT8 joint du dernier signe et compte, contrairement au transfert H1 simple précédent.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST-FULL | 44.059 | 46.932 | 53.403 | 55.632 | 48.995 | 57.362 |
| COUNT-FULL | 55.274 | 54.954 | 49.180 | 51.347 | 50.239 | 52.992 |
| LAST-RECENT | 44.059 | 53.068 | 46.597 | 55.632 | 48.995 | 57.362 |
| COUNT-RECENT | 54.956 | 54.579 | 49.180 | 52.975 | 49.226 | 53.654 |
| LAST-NEARWORD | 44.059 | 44.487 | 52.005 | 55.632 | 57.570 | 56.286 |
| COUNT-NEARWORD | 53.630 | 52.106 | 47.641 | 52.744 | 54.694 | 55.410 |
| LAST-PASTBA | 44.059 | 51.786 | 48.641 | 52.353 | 52.950 | 55.085 |
| COUNT-PASTBA | 51.683 | 49.002 | 52.189 | 48.495 | 55.077 | 53.740 |
| LAST-ANTIBA | 44.059 | 48.773 | 50.668 | 47.388 | 47.050 | 44.915 |
| COUNT-ANTIBA | 55.109 | 55.467 | 48.178 | 53.329 | 52.150 | 51.338 |
| LAST-JOINT-RANK | 44.059 | 47.930 | 48.656 | 54.804 | 52.950 | 54.984 |
| COUNT-JOINT-RANK | 53.312 | 49.716 | 51.744 | 52.870 | 53.830 | 56.850 |

**2020–21 :** COUNT-JOINT-RANK 56,850 % contre COUNT-FULL 52,992 % (borne +1,465 pp), ANTIBA 51,338 % (borne +0,996 pp), mais LAST 57,362 % (borne −3,423 pp), RECENT 53,654 % (borne −0,582 pp), et NEARWORD 55,410 % (borne −0,689 pp). Son contraste contre LAST donne 113 réparations et 112 dommages : le décompte brut et la balanced accuracy ne pondèrent pas les classes identiquement. 63 changements de bloc pour COUNT-JOINT-RANK ; mois/année choisi diffère du NEARWORD sur 344/731 observations. LAST-PASTBA 55,085 % (32 réparations, 47 dommages) contre LAST 57,362 % ; pourtant il est meilleur que son témoin ANTIBA 44,915 % (borne +2,545 pp). Feedback seul donne une information locale sur les performances relatives, insuffisante pour surpasser la référence.

En 2017, COUNT-PASTBA 52,189 % gagne de justesse contre COUNT-FULL (borne +0,034 pp) et NEARWORD (+0,787 pp), mais sous LAST et non transporté. En 2019 le choix non étiqueté LAST-NEARWORD, déjà mesuré, reste supérieur à PASTBA et JOINT-RANK. Ne pas mélanger le succès relatif à un bras faible et le franchissement de la référence. Aucun bras nouveau ne franchit toutes les bornes sur la période récente. Réserve fermée, aucune promotion. Ne pas multiplier les durées sur ces mêmes fenêtres ; comparer les cas d'alias et la distribution d'erreurs plutôt que rechercher le meilleur réglage.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Métriques](metrics.json)
