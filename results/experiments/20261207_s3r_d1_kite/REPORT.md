# D1-231 KITE : les transitions prix–activité ne battent pas leurs marges

[Protocole](../../../research/s3r_d1/PROTOCOL_231_KITE.md) gelé à `083f0652e0298e39fb9376abd8444e1b02c963ec` ; 16 transitions lissées entre quatre états (direction et volume relatif). 1 826 jours Bitstamp 2017–21 ; mêmes plis que TWIN et embargo 20 jours.

Le candidat donne **54,063 %**, contre **54,521 %** pour TWIN, **54,521 %** pour les seules marges et **54,300 %** pour la permutation par parité. Seize décisions changées pour le candidat, quatre pour le témoin marginal. IC95 % apparié vs TWIN [−0,934 ; −0,015] point et aucune année sur cinq gagnée. Brier 0,247748 contre 0,247736. La syntaxe des transitions n’apporte pas de gain dans cette version.

`python -m research.s3r_d1.kite_d1_231 --out daily231` ; deux replays CPU identiques. Fixtures marges identiques à transitions différentes, échelle, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
