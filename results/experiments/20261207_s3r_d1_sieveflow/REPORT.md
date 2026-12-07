# D1-239 SIEVEFLOW : la pression par taille moyenne ne bat pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_239_SIEVEFLOW.md) gelé à `261876b9c14ba8accebc7718fc07e6e9604108e7` ; quatre sessions Binance de six heures, pression des trois heures à taille moyenne haute moins les trois basses. 1 562 jours éligibles et 1 430 ajustés sur 1 826 ; TWIN inchangé ailleurs.

Sur tous les jours : **54,029 %** contre **54,521 % TWIN**, **53,995 %** pour le tri sur volume et **54,309 %** pour le tri horaire. 31 décisions changées. Sur les jours ajustés : 53,552 % contre 54,179 % pour TWIN, IC95 % apparié [−1,367 ; +0,075] point. Brier descriptivement meilleur sur l'ensemble (0,247680 contre 0,247736). Aucun gain directionnel. La taille est une moyenne calculée sur la bougie, sans renseignement sur la taille des exécutions individuelles.

`python -m research.s3r_d1.sieveflow_d1_239 --out daily239` ; deux replays CPU identiques. Paires temporelles et cache vérifiés ; échelle, poids, trou et causalité en fixture. Aucun vecteur individuel publié ni réserve ouverte.
