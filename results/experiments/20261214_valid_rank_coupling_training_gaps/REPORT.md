# VALID — Ici, le TRAIN change le sens de la relation, pas un détail du seuil

Sur les 363 origines 2021 communes, **aucune** n’est dans le trou non observé qui encadre un des seuils appris. Remplacer chacun des seuils par le milieu du trou ou sa borne observée conserve toutes les décisions de TRAIN, puis change **zéro** décision en 2021. Malgré cela, passer de 364 à 1 453 jours de TRAIN fait changer beaucoup de prévisions :

| Champ | Signe de pente court → long | Décisions changées | Hors des deux trous |
|---|---|---:|---:|
| Couplage rendement–volume | − → + | 347 | 347 |
| Volumes tournés | + → + | 14 | 14 |
| Amplitudes | + → + | 28 | 28 |
| Ordre temporel | − → + | 344 | 344 |

Pour les deux lignes qui inversent la pente, il faut étudier le transfert du **sens** du signal entre périodes, pas raffiner la coordonnée ou l'intervalle de seuil autour d'un mot rare. Les différences avec pente stable peuvent venir de seuils appris sur des rangs distincts. Aucune étiquette 2021 ni probabilité du repère n’a été lue, donc les nombres ne disent pas quelles décisions sont meilleures.

Gel `0c24cb60ee7ba4b432d279ff492085e3fc4ab440`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2013.gz BITSTAMP_2014.gz BITSTAMP_2015.gz BITSTAMP_2016.gz BITSTAMP_2021.gz TWIN_GELÉ.npz` (NumPy, scikit-learn). SHA épinglés, réserve exclue.
