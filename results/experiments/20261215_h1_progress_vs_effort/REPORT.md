# H1 · Le moment de l'effort signé ne relève pas CUT

Chaque heure close décrit la position du centre de masse de ses variations positives et négatives sur douze pas. Enveloppe OHLC, proportions signées et rotation de trois pas comme témoins. 8 756 heures de TRAIN 2019 ; mêmes cibles et seuils 2020/21 (8 760 / 8 759), couverture complète.

| Bras | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,819 % | 53,813 % |
| OHLC | 56,819 % | 53,813 % |
| Proportions signées | 56,726 % | 53,415 % |
| Centres ordonnés | 56,819 % | 53,300 % |
| Centres après rotation | 56,770 % | 53,414 % |

Centres ordonnés : 73 réparations/73 dégradations puis 60/105. IC mensuels du gain contre CUT : [−0,178 ; +0,159] puis [−0,781 ; −0,265] points. Brier légèrement meilleur en 2020 (0,244179 contre 0,244248), pire en 2021 (0,248400 contre 0,248218). La mise en ordre change le symbole mais ne transfère pas en direction. Seule l'information de trois heures closes est lue, contrôle sur une bougie future et rejet d'une lacune exécutés.

Rejouer `PYTHONPATH=chemin/corpus python check.py chemin/corpus/input chemin/corpus/exotic54/private_predictions.npz` en environnement CPU mono-thread. Données Bitstamp M1 2019–21 et références figées ; empreintes dans metrics.json. Tests locaux, aucune réserve ni sortie individuelle.
