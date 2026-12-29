# J+1 · Séparer l'aire du temps et du volume ne suffit pas au transfert

[Protocole avant essai](PROTOCOL.md), version `629488117b31c7b961d45f91f6cabc4c2b1e46b7`. FNV source pré-2022 exact, 59 049 fixtures entières, 32 628 différences de signe du résidu après rotation dans la fixture. Identité additive exacte et inversion temporelle contrôlées ; 116 préfixes, deux replays identiques 9,896/9,713 s. 78 scores, 12/12 BA LAST/COUNT8 parent exactes, 66 nouveaux. Aucun accès réserve.

| Fenêtre | LAST | COUNT8 | TIME | AREA | RESIDUAL | TIME-RES | ASSOC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 55.274 % | 43.626 % | 44.325 % | 47.079 % | 51.636 % | 52.732 % |
| 2016 | 46.932 % | 54.954 % | 47.244 % | 47.170 % | 45.348 % | 42.033 % | 45.293 % |
| 2017 | 53.403 % | 49.180 % | 50.623 % | 51.959 % | 46.998 % | 50.177 % | 50.864 % |
| 2018 | 55.632 % | 51.347 % | 53.676 % | 53.603 % | 51.500 % | 52.580 % | 50.751 % |
| 2019 | 48.995 % | 50.239 % | 55.310 % | 54.046 % | 56.357 % | 53.348 % | 52.398 % |
| 2020–21 | 57.362 % | 52.992 % | 51.488 % | 50.930 % | 49.521 % | 50.584 % | 55.692 % |

**2019 :** RESIDUAL 56,357 % vs LAST 48,995 %, 112R85D, bornes +0,549 point LAST et +1,411 COUNT8. Mais contre TIME 55,310 %, borne −3,923 ; AREA 54,046 %, −2,635 ; ROT +4,805, REV +0,253, LAG7 −1,451, ASSOC −2,160. Le résidu distingue l'ordre des volumes, sans isoler un gain face à tous les contrôles. TIME-RES 53,348 %, inférieur au temps seul et au placebo TIME-REV (54,595 %).

**2020–21 :** RESIDUAL 49,521 % contre LAST 57,362 %, 153R208D, borne −13,437 ; TIME 51,488 %, −6,787, AREA 50,930 %, −6,019, ROT 53,489 %, −9,151. ASSOC 55,692 % (vs LAST −2,985), supérieur au résidu ; TIME-RES 50,584 %, borne −3,733 vs TIME. Codes RESIDUAL différents d'AREA sur 328/731 origines, de TIME 406, des témoins ROT/REV/LAG7 503/457/303. Six états TRAIN et six test, zéro code inédit. 13/13 vecteurs distincts : l'absence de gain ne vient pas d'une invariance générale du code. Pas de transport de l'avantage ponctuel 2019, aucun retune. [Code](run.js) · [Agrégats](metrics.json).
