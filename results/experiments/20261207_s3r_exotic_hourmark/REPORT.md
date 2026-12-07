# H1-324 HOURMARK : La comparaison à la semaine ne bat pas CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_324_HOURMARK.md), gelé à `f3f2e16b4dff8c429c2f6d6fd011756568a0a46b`.

Huit champs de BIRTHMARK sur les huit jours mobiles, aucune réutilisation d'un score ou label D1. 43 800 origines Bitstamp 2017–21 ; mêmes fenêtres, entraînements passés et embargo. **55,591 %** contre **55,714 % CUT**, 55,792 % pour l’historique fusionné et 55,745 % pour l’historique décalé, 1 666 décisions changées pour le candidat. IC95 % apparié vs CUT [−0,309 ; +0,075] point. Brier 0,245536 vs 0,245642 ; le témoin fusionné lui-même légèrement devant en brut n'est pas le test principal et n’est pas confirmé. Aucun gain qualifié.

`python -m research.s3r_exotic.hourmark_h1_324 --out exotic324` ; deux replays CPU identiques. Aucun événement, prix ni vecteur individuel publié ni réserve ouverte.
