# H1-321 HOURSPOOL : l’aire prix–activité ne bat pas CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_321_HOURSPOOL.md) gelé à `181a3ed2d441de8c11efbad88b309a330218a2a3` ; six champs de D1-230 sur les dernières 12/24 heures, sans réutiliser de score quotidien. 43 800 origines Bitstamp 2017–21 ; 43 056 avec calibrage éligible. Embargo 20 h.

Le candidat donne **55,685 %** (41 décisions changées), **55,694 %** pour les seules amplitudes et **55,707 %** pour les volumes décalés contre **55,714 % CUT**. Différence appariée vs CUT [−0,055 ; −0,002] point. Brier 0,245637 vs 0,245642 ; pas de gain directionnel.

`python -m research.s3r_exotic.hourspool_h1_321 --out exotic321` ; deux replays CPU identiques. Fixtures d’échelle prix et volume, témoins, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
