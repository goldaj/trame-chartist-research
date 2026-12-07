# D1-237 COASTLINE : les franchissements de la veille ne battent pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_237_COASTLINE.md) gelé à `f5bfcf267d4afb21f0278bc6e40a14725232b6c1` ; neuf champs de traversées et d’âge aux quartiles du jour précédent. Égalités traitées comme classe basse. 1 826 jours Bitstamp 2017–21 ; mêmes plis que TWIN et embargo 20 jours.

Le candidat donne **53,046 %**, contre **54,521 %** pour TWIN, **52,767 %** pour les fractions régulières du range et **53,698 %** après permutation par parité. 166 décisions changées. IC95 % apparié vs TWIN [−2,802 ; −0,167] points et une année sur cinq gagnée. Brier 0,247901 contre 0,247736. Le seuil empirique journalier n’améliore pas la direction dans ce test.

`python -m research.s3r_d1.coastline_d1_237 --out daily237` ; deux replays CPU identiques. La première fixture de permutation, avec seul dernier point non égal, était invariante par parité ; corrigée avant fit en ajoutant un second point. Tests échelle, égalité, permutation, causalité et trou réussis. Aucun vecteur individuel publié ni réserve ouverte.
