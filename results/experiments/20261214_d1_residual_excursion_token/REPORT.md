# J+1 : l’effacement complet ne transfère pas

**55,008 % contre 55,838 % TWIN sur 364 jours 2021** (4 réparations, 7 dégradations ; Q05 de l’écart −2,223 points). La permutation locale, 55,558 %, fait moins mal sur le même support. Le gain de calibration est minime (Brier 0,249935 contre 0,249992) et ne se traduit pas en gain directionnel.

| TRAIN | Test | TWIN | Effacement | Retrait du pic | Retour à 1 | Paires permutées |
|---|---|---:|---:|---:|---:|---:|
| 2017–19 (1 088) | 2020, 366 j | 56,696 % | 55,339 % | 57,314 % | 56,843 % | 55,339 % |
| 2017–19 | 2021, 364 j | 55,838 % | 55,008 % | 54,189 % | 55,289 % | 55,558 % |
| 2020 (364) | 2021, 364 j | 55,838 % | 52,199 % | 53,555 % | 51,087 % | 52,785 % |

Le meilleur bras 2020 (retrait du pic) ne passe pas sa borne (−0,904 point) et ne transfère pas. Les fenêtres complètes sont 365/366 et 361/364 ; émissions en 2021 : 295, 205, 226, 296. L'effacement et le retrait donnent des décisions différentes sur 25 jours en 2021 (poids longs). La cadence change : même budget d’observations, pas même attribution à la seule frontière. Aucun candidat retenu ; réserve fermée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py <Kraken_H1_pre_2022> <TWIN_pre_2022>`. Les empreintes des deux entrées sont dans le code. Seuls agrégats publiés.
