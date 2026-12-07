# D1-155 POLICYMIX

**54,12 %** en croisant les chiffres d'inflation et d'emploi déjà publiés, sous **54,52 %** pour TWIN, **54,16 %** pour le témoin sans interaction macro, au-dessus du témoin emploi retardé (**53,39 %**). Δ vs TWIN −0,399 point, IC95 % apparié mensuel [−1,974 ; +1,107], une année favorable sur cinq. 113 décisions changées (6,13 % de masse équilibrée), trop peu même en les corrigeant toutes pour atteindre 70 %. Brier 0,248041 contre 0,247736. Aucun gain établi.

27 mois communs, 755 clôtures éligibles, 628 ajustables. Dans ces fenêtres, 51,82 % contre 53,20 % pour TWIN. La jointure ne devient disponible qu'après la dernière des deux publications et ne couvre pas les origines 2020 dans cette méthode de qualification. Les deux états ne sont pas des surprises économistes, ni une preuve de l'effet causal de la politique monétaire.

1 826 clôtures 2017–21 ; deux exécutions, métriques et archive privée identiques ; fixtures calendrier de jonction, dernière disponibilité, expiration, trou, échelle et édition future. Réserves 2022–26 intactes. [CPI épinglé](../20261207_s3r_exotic_cpiletter/cpi-headline-2017-2021.json) · [Emploi épinglé](../20261207_s3r_exotic_workprint/employment-headline-2017-2021.json) · [Protocole avant calcul](/research/s3r_d1/PROTOCOL_155_POLICYMIX.md) · [Code](/research/s3r_d1/policymix_d1_155.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.policymix_d1_155 --private results/experiments/20261207_s3r_exotic_cpiletter/cpi-headline-2017-2021.json --labor results/experiments/20261207_s3r_exotic_workprint/employment-headline-2017-2021.json --out daily155
```
