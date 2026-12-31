# J+1 — alignement flexible des demi-mots

[Protocole](PROTOCOL.md) gelé au commit `3924878c36fca323c47038090f1f66b45ffd62a1`; [code](run.js) et [agrégats](metrics.json). Deux reprises V8 CPU unique 48.051/47.679 s, JSON brut FNV64 `a2db8be757f790a5`. 432/432 agrégats parent strictement identiques, 36 nouveaux scores, 468 évaluations/rejeux. 6 561 mots synthétiques, 1 776/1 776/3 828 différences des trois codes contre permutation ; 3 792 mots ont un gain d'alignement non nul par rapport aux égalités de position. 116 contrôles préfixes. Ce n'est pas une nouvelle information de marché mais une nouvelle représentation du mot déjà disponible.

**En 2015**, ALIGN-EXCESS donne 53,850 % contre LAST44,059 et permutation48,628, 64R/27D, b+5,521 pp LAST et +0,264 permutation, mais COUNT8 55,274 (borne −7,301). Le signal ne se transporte pas : 2020–21 50,765 % contre LAST57,362, COUNT8 52,992, permutation51,800 ; 180R/229D (77R/95D classe0,103R/134D classe1), bornes −11,133/−5,380/−4,517 pp. Le meilleur vrai résultat est EXCESS2018 54,699 (LAST55,632). ALIGN-OPP en 2018 semble préférable à sa permutation (b+1,068) mais pas à LAST ou COUNT. Les six caps doubles récents sont exactement LAST. Maximum global 54,699 %, cap58,563 permutation EXCESS2018 (joué51,152). 7/36 bornes positives LAST, 1 COUNT (placebo), 0 conjointes, 2 alias, zéro BA/cap≥60. Pas de promotion. L'alignement tolérant un décalage n'a pas apporté le classement causal des erreurs recherché.

## 2015

LAST 44.059 %, COUNT8 55.274 %, n=365.

| Bras | BA % | R/D vs LAST | Borne LAST pp | Borne COUNT pp | Cap double % | Soutien double |
|---|---:|---:|---:|---:|---:|---:|
| ALIGN-SAME | 46.135 | 13/6 | 0.827 | -15.275 | 55.426 | 357/365 |
| ALIGN-SAME-PERM | 45.902 | 15/9 | 0.494 | -15.302 | 54.308 | 355/365 |
| ALIGN-OPP | 49.343 | 99/80 | -1.437 | -11.319 | 55.940 | 355/365 |
| ALIGN-OPP-PERM | 52.218 | 107/78 | 2.247 | -7.880 | 57.355 | 354/365 |
| ALIGN-EXCESS | 53.850 | 64/27 | 5.521 | -7.301 | 58.197 | 362/365 |
| ALIGN-EXCESS-PERM | 48.628 | 84/68 | 0.592 | -12.400 | 57.985 | 362/365 |

## 2016

LAST 46.932 %, COUNT8 54.954 %, n=366.

| Bras | BA % | R/D vs LAST | Borne LAST pp | Borne COUNT pp | Cap double % | Soutien double |
|---|---:|---:|---:|---:|---:|---:|
| ALIGN-SAME | 46.932 | 0/0 | 0.000 | -13.006 | 57.454 | 352/366 |
| ALIGN-SAME-PERM | 48.507 | 53/63 | -2.122 | -11.193 | 56.044 | 352/366 |
| ALIGN-OPP | 51.603 | 69/57 | 0.118 | -8.268 | 54.945 | 353/366 |
| ALIGN-OPP-PERM | 52.885 | 79/63 | 1.280 | -5.899 | 54.222 | 355/366 |
| ALIGN-EXCESS | 49.176 | 53/37 | -1.171 | -10.760 | 56.291 | 365/366 |
| ALIGN-EXCESS-PERM | 46.932 | 0/0 | 0.000 | -13.006 | 53.388 | 365/366 |

## 2017

LAST 53.403 %, COUNT8 49.180 %, n=365.

| Bras | BA % | R/D vs LAST | Borne LAST pp | Borne COUNT pp | Cap double % | Soutien double |
|---|---:|---:|---:|---:|---:|---:|
| ALIGN-SAME | 47.595 | 90/125 | -10.288 | -8.286 | 53.481 | 351/365 |
| ALIGN-SAME-PERM | 48.484 | 65/105 | -8.801 | -6.626 | 53.878 | 350/365 |
| ALIGN-OPP | 50.545 | 85/103 | -7.320 | -5.491 | 54.292 | 356/365 |
| ALIGN-OPP-PERM | 51.574 | 85/99 | -6.167 | -3.390 | 53.629 | 355/365 |
| ALIGN-EXCESS | 50.069 | 75/96 | -7.735 | -4.451 | 53.556 | 360/365 |
| ALIGN-EXCESS-PERM | 49.561 | 88/114 | -8.291 | -5.851 | 53.698 | 364/365 |

## 2018

LAST 55.632 %, COUNT8 51.347 %, n=365.

| Bras | BA % | R/D vs LAST | Borne LAST pp | Borne COUNT pp | Cap double % | Soutien double |
|---|---:|---:|---:|---:|---:|---:|
| ALIGN-SAME | 52.685 | 51/62 | -6.387 | -1.824 | 55.632 | 350/365 |
| ALIGN-SAME-PERM | 50.656 | 47/65 | -9.233 | -4.490 | 55.632 | 350/365 |
| ALIGN-OPP | 53.828 | 37/45 | -5.008 | -1.371 | 55.632 | 355/365 |
| ALIGN-OPP-PERM | 48.327 | 80/106 | -12.251 | -8.770 | 57.139 | 354/365 |
| ALIGN-EXCESS | 54.699 | 85/88 | -7.409 | -1.166 | 55.944 | 362/365 |
| ALIGN-EXCESS-PERM | 51.152 | 78/94 | -10.286 | -5.983 | 58.563 | 356/365 |

## 2019

LAST 48.995 %, COUNT8 50.239 %, n=365.

| Bras | BA % | R/D vs LAST | Borne LAST pp | Borne COUNT pp | Cap double % | Soutien double |
|---|---:|---:|---:|---:|---:|---:|
| ALIGN-SAME | 49.178 | 119/118 | -7.100 | -7.152 | 53.285 | 355/365 |
| ALIGN-SAME-PERM | 48.990 | 71/74 | -5.117 | -6.520 | 53.219 | 351/365 |
| ALIGN-OPP | 49.693 | 108/105 | -5.770 | -4.887 | 52.901 | 349/365 |
| ALIGN-OPP-PERM | 47.931 | 85/89 | -7.445 | -6.955 | 53.235 | 356/365 |
| ALIGN-EXCESS | 47.962 | 89/94 | -7.615 | -5.676 | 54.212 | 359/365 |
| ALIGN-EXCESS-PERM | 54.261 | 100/82 | -0.611 | 0.053 | 57.254 | 358/365 |

## 2020–2021

LAST 57.362 %, COUNT8 52.992 %, n=731.

| Bras | BA % | R/D vs LAST | Borne LAST pp | Borne COUNT pp | Cap double % | Soutien double |
|---|---:|---:|---:|---:|---:|---:|
| ALIGN-SAME | 50.581 | 120/165 | -10.440 | -6.429 | 57.362 | 703/731 |
| ALIGN-SAME-PERM | 53.093 | 71/88 | -6.454 | -3.034 | 57.362 | 702/731 |
| ALIGN-OPP | 50.767 | 143/183 | -11.017 | -5.380 | 57.362 | 706/731 |
| ALIGN-OPP-PERM | 46.913 | 152/226 | -15.696 | -10.300 | 57.362 | 704/731 |
| ALIGN-EXCESS | 50.765 | 180/229 | -11.133 | -5.380 | 57.362 | 724/731 |
| ALIGN-EXCESS-PERM | 51.800 | 123/162 | -9.324 | -4.198 | 57.362 | 724/731 |

Rejouer `node run.js <CSV source, lignes 1–3654>` ; empreinte vérifiée, réserve fermée, aucun prix, résultat par cas ou poids publié. TWIN gelé descriptif sans vecteurs exacts. Aucune conclusion financière.
