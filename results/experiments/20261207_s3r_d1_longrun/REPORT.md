# D1-243 LONGRUN : persistance du flux, +0,279 point brut non confirmé

[Protocole](../../../research/s3r_d1/PROTOCOL_243_LONGRUN.md) gelé à `670ba6af3fda782b90873cbd0205096f9fbda73a` ; huit champs de marge et persistance de la pression dans quatre sessions Binance, retard d'une heure. 1 562 jours éligibles et 1 430 ajustés sur 1 826 ; TWIN inchangé ailleurs.

Sur tous les jours : **54,800 %** contre **54,521 % TWIN**, **54,461 %** après permutation et **54,681 %** avec deux heures de recul pour la comparaison. 26 décisions changées. IC95 % apparié vs TWIN [−0,207 ; +0,809] point ; le gain ne tient pas au seuil corrigé et ne dépasse pas le témoin lag2 de façon établie. Sur les jours ajustés : 54,508 % contre 54,179 %, IC95 % apparié [−0,280 ; +0,995] point. Brier descriptivement meilleur (0,247609 contre 0,247736 sur l'ensemble). Aucun gain qualifié ou indépendant. Ce sont des bougies H1 signées, pas les événements individuels de RUNPRINT.

`python -m research.s3r_d1.longrun_d1_243 --out daily243` ; deux replays CPU identiques. Paires temporelles et cache vérifiés ; échelle, poids, trou et causalité en fixture. Aucun vecteur individuel publié ni réserve ouverte.
