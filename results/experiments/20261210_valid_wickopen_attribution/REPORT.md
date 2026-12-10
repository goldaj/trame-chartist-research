# VALID · Les voisins de WICKSHIELD corrigent trop fort quand aucun motif n’est présent

Sur les sorties gelées de D1-861, on sépare les 644 jours dont le préfixe contient un motif validé et les 1 182 jours sans motif. Les contributions s’additionnent sur la cohorte entière : ce ne sont pas des scores calculés sur un sous-échantillon choisi.

| Décodeur | Avec motif : corrections/dégradations, contribution BA | Sans motif : corrections/dégradations, contribution BA |
|---|---:|---:|
| Voisins proches | 88 / 91, +0,042 point | 125 / 183, −2,950 points |
| Ridge | 7 / 13, −0,305 point | 13 / 31, −0,966 point |

Les voisins déplacent les probabilités de **2,66 points** en moyenne absolue, contre **0,28 point** pour Ridge. Même quand TWIN est à plus d’un point de son seuil, les voisins corrigent 126 décisions et en dégradent 145 ; Ridge n’en change aucune à cette marge. La perte principale des voisins ne vient pas des préfixes ayant un motif, mais le +0,042 point observé avec motif est trop petit pour sélectionner un routage sur ce lot. Ce diagnostic ne prouve pas qu’il suffirait de régler l’amplitude ; refaire une comparaison préspécifiée sur un nouveau support si cette piste est reprise.

Aucun nouvel ajustement, réserve fermée, deux lectures identiques. Reproduction après avoir rejoué D1-861 pour son archive privée : `PYTHONPATH=. python research/trame_parallel/valid_wickopen_attribution.py`.
