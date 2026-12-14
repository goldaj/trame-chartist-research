# D1 · Le produit volume/amplitude se transfère moins bien que son témoin

Sur **365 jours** de 2021, l’interaction vraie atteint **53,237 %** contre **55,698 %** pour TWIN, 6 corrections et 15 nouvelles erreurs. Écart −2,461 points, quantiles 5 % et 95 % par blocs 7 j [−4,576 ; −0,548] points, descriptif. Le produit à volume renversé fait **55,444 %** ; amplitude seule **53,504 %**, volume seul laisse **TWIN inchangé** après sélection d’un coefficient nul sur TRAIN.

Les quatre bras ont la même heure de décision et la même cohorte ; pas nécessairement les mêmes décisions activées. Précontrôle UTC sur trois cas et contrôle synthétique de non-séparabilité passés. La représentation conjointe existe, mais on n’en tire pas de gain avec ce décodeur sur ce lot. Ne pas chercher un nouveau seuil sur les mêmes jours ; aucun accès à la réserve.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py 86400 TRAME_DATA` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).