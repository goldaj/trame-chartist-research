# D1-234 SOFTEDGE : amortir les faibles variations en TRAIN dégrade la direction

[Protocole](../../../research/s3r_d1/PROTOCOL_234_SOFTEDGE.md) gelé à `aea16adc554cbe45f6edd601bcdf0c7190b805e0` ; mêmes 14 champs, seuil et jours que TWIN. Seule la cible TRAIN des bras candidats est amortie selon l’amplitude, sans retrait de cas ni changement de direction binaire à l’évaluation. 1 826 jours Bitstamp 2017–21, cinq plis annuels, embargo 20 jours.

Le candidat donne **52,750 %**, contre **54,521 %** pour TWIN, **52,016 %** pour l’amortissement uniforme et **50,505 %** pour les poids tournés. 240 décisions changées. IC95 % apparié vs TWIN [−3,316 ; −0,203] points, une année sur cinq gagnée. Brier 0,248299 contre 0,247736. Un amortissement uniforme peut déplacer les probabilités par rapport au seuil gelé, mais il n’a pas été recalibré post hoc. Ce test n'établit pas l'effet de tous les schémas de pondération.

`python -m research.s3r_d1.softedge_d1_234 --out daily234` ; deux replays CPU identiques. Fixtures d’échelle, facteurs désalignés et cas d’amplitude nulle. Aucun vecteur individuel publié ni réserve ouverte.
