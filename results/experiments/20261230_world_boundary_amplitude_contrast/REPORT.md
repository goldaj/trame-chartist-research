# Contraste d'amplitude frontal — WORLD D1

**Verdict : non promu.** [Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/tree/c6a84aab2541b04889d0bdd6b4cfbdb7670bf510/results/experiments/20261230_world_boundary_amplitude_contrast/), 88/88 BA du parent identiques, 64 nouveaux scores, 152 évaluations/rejeux. Une amplitude relative distincte à même rang est mathématiquement possible, mais aucune amélioration robuste contre LAST et COUNT dans ces fenêtres. 16 blobs vérifiés, 148 dates TRAIN, 365/731 dates de test par actif ; réserve fermée.

## BTC récent (2020–21)

| Règle | BA % | Borne gain LAST (pp) | Borne gain COUNT (pp) | Soutien /731 | R/D vs LAST | Plafond libre % | Plafond soutenu % |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — | — | — |
| COUNT | 57,365 | — | — | — | — | — | — |
| DIFF-FLUX parent | 55,195 | -4,651 | -5,049 | 641 | 70/73 | 58,606 | 57,362 |
| OWN-AMP | 55,440 | -3,727 | -4,346 | 731 | 60/63 | 57,362 | 57,362 |
| PEER-AMP | 52,888 | -6,665 | -7,056 | 601 | 80/108 | 57,435 | 57,435 |
| DIFF-AMP | 55,422 | -4,491 | -4,931 | 596 | 73/74 | 57,932 | 57,362 |
| RES-AMP | 53,221 | -8,605 | -8,202 | 567 | 142/157 | 57,362 | 57,362 |
| FLUX-AMPMAG | 56,075 | -2,585 | -3,709 | 317 | 28/32 | 58,471 | 57,362 |
| JOINT-AMP | 55,296 | -4,129 | -4,456 | 587 | 72/74 | 57,653 | 57,362 |
| AMP-ROT | 55,986 | -3,461 | -3,668 | 618 | 50/51 | 57,362 | 57,362 |
| AMP-LAG7 | 56,933 | -2,128 | -2,576 | 647 | 42/38 | 57,919 | 57,571 |

Les codes d'amplitude propre et pairs diffèrent sur 383/731 origines, le code propre amplitude/rang sur 344/731. DIFF-AMP non nul sur 731, répartition 71/281/0/315/64 ; 73 réparations uniquement en classe 1 et 74 dommages uniquement en classe 0. FLUX-AMPMAG obtient 56,075 % (28R/32D, toutes séparées par classe) mais soutien 317/731 ; plafond soutenu exact LAST. Le témoin AMP-LAG7 atteint 56,933 % avec 42R/38D, borne négative et plafond soutenu 57,571 %. Ne pas transformer les 4 corrections nettes en amélioration de BA, les classes ne sont pas de même taille.

## Transport

| Actif/fenêtre | LAST | COUNT | OWN-AMP | PEER-AMP | DIFF-AMP | RES-AMP | FLUX-AMPMAG | JOINT-AMP | AMP-ROT | AMP-LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,651 | 50,825 | 53,749 | 45,724 | 51,657 | 52,984 | 51,041 | 50,044 | 50,392 |
| BTC 2020–21 | 57,362 | 57,365 | 55,440 | 52,888 | 55,422 | 53,221 | 56,075 | 55,296 | 55,986 | 56,933 |
| ETH 2019 | 56,510 | 52,652 | 52,382 | 58,705 | 51,604 | 56,638 | 54,158 | 56,567 | 53,510 | 50,466 |
| ETH 2020–21 | 55,271 | 57,356 | 51,628 | 52,742 | 53,417 | 54,704 | 51,942 | 53,201 | 52,566 | 47,906 |
| XRP 2019 | 58,100 | 56,267 | 50,867 | 58,167 | 56,297 | 56,086 | 58,100 | 57,104 | 53,401 | 52,345 |
| XRP 2020–21 | 56,684 | 55,998 | 51,216 | 54,777 | 55,409 | 54,129 | 56,684 | 55,005 | 52,071 | 48,298 |
| LTC 2019 | 53,709 | 54,557 | 50,826 | 52,177 | 51,539 | 54,655 | 50,901 | 53,423 | 50,113 | 53,108 |
| LTC 2020–21 | 53,245 | 51,372 | 54,970 | 52,173 | 50,901 | 51,220 | 51,141 | 52,168 | 54,396 | 53,011 |

2/64 alias décisionnels LAST ; 0/64 borne positive LAST, 3/64 COUNT, 0 les deux, 0 BA ≥60 %. Maximum BA ETH 2019 PEER-AMP 58,705 %, borne absolue 55,001 %, puis 52,742 % sur fenêtre récente. XRP 2019 RES-AMP plafond soutenu 60,339 % sur 271/365, réel 56,086 %. Seule capacité conditionnelle rétrospective, non décision causale. En BTC récent toutes les bornes vs LAST sont négatives. CUT 55,308 % H1 et TWIN 56,317 % J1 restent descriptifs sans appariement exact. Aucun retuning.

## Reproduction

6 561 paires ternaires + contre-exemple de même rang et amplitude différente, 188 préfixes recalculés sans suffixe, invariance à échelle positive/réversion/miroir, antisymétrie du code de différence. Seize SHA et contrôle calendrier/OHLC exact. Deux exécutions indépendantes identiques bit à bit, 5,925 s et 5,867 s, Python 3.12.16, NumPy 2.3.5, un CPU et timeout 60 s. SHA-256 de sortie indentée `2bfa22d710df1b5aaa9bc443e9fe2eb5425074c511ee0196b0f8cda276e50fa7` ; JSON agrégé publié, sérialisation différente. Commande `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21`. Aucun prix ou résultat individuel publié, aucune ouverture de réserve 2022–26, aucun ordre ni conclusion financière.
