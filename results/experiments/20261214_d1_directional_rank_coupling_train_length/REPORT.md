# J+1 — Un TRAIN quatre fois plus long ne stabilise pas le couplage prix–volume

Sur les mêmes **363 jours 2021**, TWIN local **55,711 %**. TRAIN 2016 : 364 jours ; 2013–16 : 1 453 jours (aucun franchissement de fin d’année).

| Bras | TRAIN 2016 | TRAIN 2013–16 |
|---|---:|---:|
| Couplage ordinal rendement signé–volume | 50,893 % | 48,471 % |
| Volumes tournés de deux tranches | 50,061 % | 50,135 % |
| Amplitudes sans direction et volume | 49,314 % | 48,614 % |
| Rendement classé contre chronologie seule | 47,639 % | 54,740 % |

Le coefficient du couplage change de signe (−0,497→+0,070) et le score baisse sur le même support. Le temps seul progresse mais ne dépasse toujours pas TWIN. La rotation donne un meilleur Brier nominal que le couplage dans les deux réglages ; aucun signal de transfert utile à la décision n’est établi. L’IC95 descriptif du bras voulu en TRAIN long face à TWIN est [−16,478 ; +1,701] points. Vérifications : permutations conjointes et changement d’unité du volume ne modifient pas le couplage ; test des trois fixtures UTC, parité exacte des labels. Ne pas choisir la durée ou le témoin selon cette cohorte.

Gel `44ac09ddbbefcd9a465334b182f195c80c242c81`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2013.gz BITSTAMP_2014.gz BITSTAMP_2015.gz BITSTAMP_2016.gz BITSTAMP_2021.gz TWIN_GELÉ.npz` (NumPy, scikit-learn). Aucune cible réservée ni sortie par origine.
