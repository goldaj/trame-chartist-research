# H1-307 DEEPINK : plus large et plus long ne bat pas CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_307_DEEPINK.md) gelé à `942b6c8cd264e6bc5a1d611894dc97f0eb3932be` ; mêmes 17 champs et mêmes lots par graine entre largeurs, checkpoints à 20 et 80 pas dans le même fit. Bitstamp 2017–21, 43 800 origines, cinq plis annuels et embargo 20 h. 2017 sans historique résiduel suffisant est conservé intact.

| Bras | Paramètres | Pas | Direction équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|---:|---:|
| CUT | – | – | 55,714 % | 0,245642 | 0 |
| Surcouche linéaire | 17 | – | 55,586 % | 0,245633 | 715 |
| Réseau étroit | 153 | 20 | 55,528 % | 0,245811 | 1 692 |
| Réseau étroit | 153 | 80 | 55,467 % | 0,245924 | 1 943 |
| Réseau large | 1 217 | 20 | 55,507 % | 0,245795 | 1 118 |
| Réseau large | 1 217 | 80 | 55,451 % | 0,245891 | 1 706 |

Huit fois plus de paramètres environ, quatre fois plus de pas. Différence large–court à large–long : −0,056 point (long moins court), IC95 % apparié [−0,185 ; +0,071]. Le large–long est à −0,264 point vs CUT [−0,442 ; −0,097], sans gain établi. Les différences de largeur à durée fixe ne sont pas séparées de zéro. Aucun usage de GPU ; environ 1,78 s mur pour l'ensemble des deux replays sur le CPU, pas une mesure de coût par bras. Le résultat ne généralise pas à de nouvelles données, ni à tous les modèles.

`python -m research.s3r_exotic.deepink_h1_307 --out exotic307` ; deux replays CPU identiques. Fixtures des checkpoints, échelle, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
