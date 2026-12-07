# H1-312 HOURISOBAR : le temps en volume ne bat pas le délai en heures

[Protocole](../../../research/s3r_exotic/PROTOCOL_312_HOURISOBAR.md) gelé à `da0fc4c48f7f1591e882921ff086312831f63ca9` ; huit champs de D1-236 sur les 32 dernières heures, sans réutiliser de score quotidien. 43 800 origines Bitstamp 2017–21 ; 43 056 avec calibrage éligible. Embargo 20 h.

Le candidat donne **55,666 %** (277 décisions changées), **55,697 %** pour les tranches uniformes et **55,711 %** pour le volume décalé contre **55,714 % CUT**. Différence appariée vs CUT [−0,126 ; +0,029] point. Brier 0,245611 vs 0,245642 ; pas de gain directionnel. La subdivision intra-horaire reste une interpolation, pas de l'information minute ou une observation du carnet.

`python -m research.s3r_exotic.hourisobar_h1_312 --out exotic312` ; deux replays CPU identiques. Fixtures d’échelle prix et volume, témoins, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
