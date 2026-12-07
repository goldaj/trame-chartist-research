# H1-229 WORKPRINT

**55,695 %** pour emploi et chômage publiés ensemble, sous **55,714 %** pour CUT. Sans leur produit : **55,679 %** ; valeurs du communiqué précédent aux mêmes dates : **55,684 %**. Δ vs CUT −0,019 point, IC95 % apparié mensuel [−0,062 ; +0,024] points. Une année favorable sur cinq ; 89 décisions changent (0,203 % de masse équilibrée), trop peu même toutes correctes pour atteindre 60 %. Brier 0,245648 contre 0,245642 ; aucun apport établi.

48 communiqués qualifiés sur 60, six exclus pour correction annoncée avant l'en-tête numérique et six pour syntaxe de l'emploi non reconnue. 32 marqueurs avec quatre publications consécutives précédentes ; 2 304 origines éligibles, 2 160 ajustées. Sur celles-ci, le candidat fait 56,85 % contre 57,24 %. Les états 2020 ne sont pas représentés par ce filtre de séquences continues, ce qui empêche une conclusion sur la crise sanitaire. Vérification du fuseau et +90 minutes par date d'embargo, distincte d'une preuve de première diffusion. Aucun consensus, aucun indicateur rétrospectif révisé. [Index BLS](https://www.bls.gov/bls/news-release/empsit.htm).

Deux exécutions, métriques et archive privée identiques ; fixtures extraction, fuseaux, trou de mois, échelle, édition future. Réserves 2022–26 intactes. [Manifeste et valeurs BLS épinglées](employment-headline-2017-2021.json) · [Collecteur](/research/s3r_exotic/workprint_source.py) · [Protocole avant calcul](/research/s3r_exotic/PROTOCOL_229_WORKPRINT.md) · [Code](/research/s3r_exotic/workprint_h1_229.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.workprint_h1_229 --private results/experiments/20261207_s3r_exotic_workprint/employment-headline-2017-2021.json --out exotic229
```
