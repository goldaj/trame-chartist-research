# H1-226 CPILETTER

**55,733 %** pour l'accélération du CPI tel qu'il apparaît dans les communiqués BLS archivés, contre **55,714 %** pour CUT. Le chiffre brut donne **55,731 %** et l'accélération retardée d'un mois **55,690 %**. Δ vs CUT +0,019 point, IC95 % apparié mensuel [−0,030 ; +0,070] points, quatre années favorables sur cinq face à CUT mais seulement deux face au chiffre brut. Brier 0,245644 contre 0,245642 ; **aucun gain établi**. Les 106 directions modifiées pèsent 0,243 % ; trop peu même si elles étaient toutes corrigées pour atteindre 60 % sur ces 43 800 origines.

56 communiqués qualifiés sur 60, quatre écartés pour correction annoncée. Vérification des fuseaux ET/EST/EDT avant évaluation ; pas de modification des règles après les prix. 44 marqueurs avec les quatre communiqués mensuels précédents disponibles donnent 3 168 origines éligibles dans chaque bras, 3 024 ajustées. Sur celles-ci, le candidat fait 56,55 % contre 56,28 %, chiffre brut 56,51 %. La mesure compare des chiffres de communiqués (pas de série CPI rétropolée), sans appeler cela une surprise par rapport à un consensus ni certifier toute l'histoire des révisions. L'heure d'embargo est vérifiée dans la lettre, comme dans [cet exemple officiel](https://www.bls.gov/news.release/archives/cpi_02102021.htm), puis retardée de 90 minutes.

Deux exécutions, métriques et archive privée identiques ; fixtures hausse/baisse/plat, fuseaux, trou de mois et futur. Réserves 2022–26 intactes. [Manifeste épinglé des sources BLS](cpi-headline-2017-2021.json) · [Collecteur](/research/s3r_exotic/cpiletter_source.py) · [Protocole avant calcul](/research/s3r_exotic/PROTOCOL_226_CPILETTER.md) · [Code](/research/s3r_exotic/cpiletter_h1_226.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.cpiletter_h1_226 --private results/experiments/20261207_s3r_exotic_cpiletter/cpi-headline-2017-2021.json --out exotic226
```
