# D1-236 ISOBARS : les quatre tranches d’activité ne battent pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_236_ISOBARS.md) gelé à `4455f76aeaa0f2d5d129d6b4a66f5d74ff2dc4a2` ; huit champs issus de quatre tranches de masse approchée égale, conservant les contributions horaires. 1 826 jours Bitstamp 2017–21 ; mêmes plis que TWIN et embargo 20 jours.

Le candidat donne **54,224 %**, contre **54,521 %** pour TWIN, **53,690 %** pour les tranches en temps uniforme et **53,283 %** pour le décalage. 44 décisions changées. IC95 % apparié vs TWIN [−0,996 ; +0,407] point et une année sur cinq gagnée. Brier 0,247727 contre 0,247736. Découper selon le volume change la représentation mais ne donne pas un meilleur score directionnel ici ; le fractionnement à l’intérieur de l’heure est une interpolation, pas une observation.

`python -m research.s3r_d1.isobars_d1_236 --out daily236` ; deux replays CPU identiques. Fixtures conservation, échelle, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
