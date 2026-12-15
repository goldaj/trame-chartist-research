# BTC H+1 : sortir de 5 pb avant de qualifier un retour à 1 pb

Le filtre à deux seuils produit bien un sous-ensemble des retours de l’ancien filtre sur chacun des trois slots. Dans le dernier slot il retient 1 749/1 920 retours en 2020 puis 1 384/1 444 en 2021. L’ancien bras et les repères sont reproduits exactement, sans réajuster le modèle.

| Bras | 2020 BA | 2021 BA |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Sortie 1 pb, retour 1 pb | 56,535 % | 53,375 % |
| Sortie 5 pb, retour 1 pb | 56,575 % | 53,146 % |
| Deux seuils après rotation | 56,597 % | 53,249 % |

Le vrai découpage fait 175 corrections / 198 dégâts puis 150 / 209 et sous-performe son témoin dans les deux lots. IC95 mensuel vs CUT [−0,588 ; +0,145] puis [−1,123 ; −0,237] point. Cette définition écarte les micro-excursions sans établir de signal. Réserve fermée.
