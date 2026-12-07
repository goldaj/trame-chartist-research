# D1-246 RHEOSTAT : les variations relatives à la veille ne battent pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_246_RHEOSTAT.md) gelé à `13f3b02765e491fae9318ae4ddfaf08bbca52eae` ; six champs de contraste interjour et d’efficacité signée par fenêtre de huit heures. 1 826 jours Bitstamp 2017–21 ; mêmes plis que TWIN et embargo 20 jours.

Le candidat donne **54,122 %** contre **54,521 % TWIN**, **53,987 %** pour l'efficacité non modulée et **53,724 %** si la veille est décalée. 96 décisions changées. IC95 % apparié vs TWIN [−1,534 ; +0,681] point et deux années sur cinq gagnées. Brier 0,247800 contre 0,247736. Aucun gain qualifié.

`python -m research.s3r_d1.rheostat_d1_246 --out daily246` ; deux replays CPU identiques. Fixtures cas plat, échelle, décalage, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
