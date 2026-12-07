# D1-242 PERISCOPE : L’énergie des hausses et baisses ne bat pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_242_PERISCOPE.md), gelé à `9f5217e9cfeffa12b13180eb4acce2c58d5e38f7`.

Six champs : bilans positifs/négatifs par moitié de journée, en énergie quadratique ou variation absolue. 1 826 jours Bitstamp 2017–21 ; mêmes plis que TWIN et embargo 20 jours. **54,343 %** contre **54,521 % TWIN**, 53,402 % pour la parité et 52,572 % pour le déphasage, 135 décisions changées. IC95 % apparié vs TWIN [−1,708 ; +1,299] point, deux années sur cinq gagnées. Brier 0,247694 contre 0,247736. Le contraste entre moitiés est linéairement redondant avec leurs deux champs ; le compter comme six valeurs mais pas six degrés indépendants. Aucun gain qualifié.

`python -m research.s3r_d1.periscope_d1_242 --out daily242` ; deux replays CPU identiques. Aucun événement, prix ni vecteur individuel publié ni réserve ouverte.
