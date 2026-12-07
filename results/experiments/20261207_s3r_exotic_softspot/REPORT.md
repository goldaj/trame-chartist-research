# H1-315 SOFTSPOT : amortir le résidu des petits mouvements ne bat pas CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_315_SOFTSPOT.md) gelé à `d45609d8d35235dc7c98adcca027451a30731c70` ; seuls les résidus TRAIN changent. Même seuil et même cible binaire. 43 800 origines Bitstamp 2017–21 ; ridge mensuelle, embargo 20 h.

Le candidat donne **55,534 %** contre **55,714 % CUT**, **55,581 %** pour l’amortissement uniforme et **55,598 %** avec les facteurs tournés. 763 décisions changées. IC95 % apparié vs CUT [−0,281 ; −0,081] point ; Brier 0,245562 vs 0,245642. Améliorer légèrement la calibration ne suffit pas à mieux prévoir la direction.

`python -m research.s3r_exotic.softspot_h1_315 --out exotic315` ; deux replays CPU identiques. La fixture active a été renforcée à 950 échantillons de formation pour réellement exercer le fit ; cible nulle, futur et couverture vérifiés sans changement de la règle de calcul. Aucun vecteur individuel publié ni réserve ouverte.
