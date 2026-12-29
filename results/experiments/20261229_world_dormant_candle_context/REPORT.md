# Désaccords inactifs et contexte de bougie — plafond étendu, sélection non démontrée

Préenregistrement `d58f533e82b1d409b49c40c3f4f7bd852f2e4642`. 280/280 BA parent et 8/8 oracles repris exactement (écart 0), 64 scores nouveaux, 2 plafonds diagnostiques supplémentaires par fenêtre. 16 SHA, 4 867 fixtures (3 714 héritées + 1 153 dédiées), 372 préfixes, deux replays de 15,249 et 14,291 s, sorties complètes identiques SHA-256 `f685ace9c6f8bd4078ef4297967042c8c6b6f460e9f7c32f9c3f76f1ec073782`. La reconstruction nominale au début du TEST coïncide exactement avec celle du parent ; deuxième moitié de CAL prédite en ombre avant mise à jour des compteurs. Aucune réserve 2022–26. Agrégats uniquement. Les plafonds sont rétrospectifs et ne sont pas des stratégies.

## Disponibilité des réparations inactives

| Actif / fenêtre | Nominal % | Désaccords inactifs R/D | Plafond ajouts seuls % | Ajouts + veto parfait % |
|---|---:|---:|---:|---:|
| BTC 2019 | 51.022 | 38/33 | 61.393 | 64.151 |
| BTC 2020–21 | 58.891 | 59/73 | 66.793 | 69.049 |
| ETH 2019 | 55.031 | 29/36 | 62.722 | 64.995 |
| ETH 2020–21 | 56.404 | 55/55 | 64.542 | 65.813 |
| XRP 2019 | 55.407 | 29/23 | 62.956 | 68.982 |
| XRP 2020–21 | 57.433 | 48/63 | 64.236 | 66.758 |
| LTC 2019 | 54.407 | 20/20 | 59.850 | 64.835 |
| LTC 2020–21 | 53.661 | 25/41 | 57.284 | 62.253 |

Les 71 désaccords dormants de BTC 2019 contiennent 38 réparations et 33 dommages (diagnostic indépendant de la sélection) ; le plafond du veto seul 53,781 % était insuffisant, mais le plafond des ajouts sans veto est 61,393 %. En 2020–21, 132 désaccords dormants (59 R / 73 D) portent ce plafond à 66,793 %. Il existe donc des réparations accessibles même si la qualité moyenne du donneur hors activation ne suffit pas. Le plafond combiné atteint 64,151 % puis 69,049 % ; il égale ici l'oracle des deux experts. Ce contrôle valide uniquement le budget de décisions potentielles. La classe réelle est inconnue à l'origine.

## Huit sélecteurs causaux — résultats

Chaque cellule BA est évaluée sur la cohorte complète sans abstention. R/D additionnels vs décision nominale, bornes différentielles en points de pourcentage.

### BTC 2019, 365 jours

LAST 51.005 %, PEER 52.368 %, nominal 51.022 %.

| Bras | BA % | R/D ajoutés | Borne vs nominal | Borne vs LAST | Borne vs PEER |
|---|---:|---:|---:|---:|---:|
| DORM-ALL | 51.022 | 0/0 | 0.000 | -2.202 | -5.229 |
| DORM-RANK | 50.240 | 2/5 | -1.945 | -2.858 | -5.578 |
| DORM-SHAPE | 50.756 | 5/6 | -1.370 | -2.776 | -5.238 |
| DORM-JOINT | 51.587 | 6/4 | -0.548 | -1.870 | -4.637 |
| DORM-RANK-LAG7 | 51.055 | 2/2 | -0.744 | -2.214 | -4.947 |
| DORM-SHAPE-LAG7 | 50.207 | 6/9 | -2.166 | -3.433 | -5.877 |
| DORM-JOINT-DELAY7 | 51.304 | 5/4 | -0.769 | -2.197 | -4.918 |
| DORM-INVERT | 52.335 | 24/19 | -1.759 | -2.420 | -1.789 |

### BTC 2020–21, 731 jours

LAST 57.362 %, PEER 56.740 %, nominal 58.891 %.

| Bras | BA % | R/D ajoutés | Borne vs nominal | Borne vs LAST | Borne vs PEER |
|---|---:|---:|---:|---:|---:|
| DORM-ALL | 58.891 | 0/0 | 0.000 | 0.178 | -0.700 |
| DORM-RANK | 58.765 | 0/1 | -0.378 | -0.066 | -0.827 |
| DORM-SHAPE | 58.097 | 28/31 | -2.577 | -1.470 | -0.804 |
| DORM-JOINT | 57.671 | 29/35 | -2.879 | -1.835 | -1.322 |
| DORM-RANK-LAG7 | 58.364 | 10/14 | -1.584 | -0.847 | -0.818 |
| DORM-SHAPE-LAG7 | 58.364 | 0/4 | -1.061 | -0.695 | -1.315 |
| DORM-JOINT-DELAY7 | 57.696 | 27/33 | -2.837 | -1.803 | -1.327 |
| DORM-INVERT | 58.511 | 29/33 | -2.364 | -1.529 | -0.073 |

### ETH 2019, 365 jours

LAST 56.510 %, PEER 52.593 %, nominal 55.031 %.

| Bras | BA % | R/D ajoutés | Borne vs nominal | Borne vs LAST | Borne vs PEER |
|---|---:|---:|---:|---:|---:|
| DORM-ALL | 52.680 | 5/13 | -4.125 | -5.639 | -2.993 |
| DORM-RANK | 52.984 | 4/11 | -3.705 | -5.577 | -2.233 |
| DORM-SHAPE | 54.326 | 8/10 | -2.066 | -4.520 | -1.069 |
| DORM-JOINT | 54.101 | 5/8 | -2.594 | -4.686 | -0.874 |
| DORM-RANK-LAG7 | 53.944 | 17/20 | -3.752 | -5.465 | -0.625 |
| DORM-SHAPE-LAG7 | 54.610 | 7/8 | -1.659 | -3.962 | -0.625 |
| DORM-JOINT-DELAY7 | 54.120 | 4/7 | -2.500 | -4.489 | -1.006 |
| DORM-INVERT | 54.630 | 9/10 | -2.567 | -4.418 | -0.200 |

### ETH 2020–21, 731 jours

LAST 55.271 %, PEER 57.646 %, nominal 56.404 %.

| Bras | BA % | R/D ajoutés | Borne vs nominal | Borne vs LAST | Borne vs PEER |
|---|---:|---:|---:|---:|---:|
| DORM-ALL | 56.155 | 0/2 | -0.743 | -0.014 | -3.472 |
| DORM-RANK | 56.596 | 26/30 | -1.260 | -0.340 | -2.864 |
| DORM-SHAPE | 56.873 | 11/9 | -0.363 | 0.369 | -2.803 |
| DORM-JOINT | 56.306 | 21/26 | -1.720 | -0.761 | -3.327 |
| DORM-RANK-LAG7 | 56.762 | 26/28 | -0.855 | -0.072 | -2.504 |
| DORM-SHAPE-LAG7 | 55.699 | 7/14 | -1.858 | -0.984 | -4.025 |
| DORM-JOINT-DELAY7 | 56.279 | 20/25 | -1.646 | -0.718 | -3.486 |
| DORM-INVERT | 57.743 | 34/29 | -0.516 | 0.569 | -1.375 |

### XRP 2019, 365 jours

LAST 58.100 %, PEER 56.267 %, nominal 55.407 %.

| Bras | BA % | R/D ajoutés | Borne vs nominal | Borne vs LAST | Borne vs PEER |
|---|---:|---:|---:|---:|---:|
| DORM-ALL | 56.267 | 29/23 | -1.788 | -4.955 | 0.000 |
| DORM-RANK | 55.317 | 23/21 | -2.706 | -5.712 | -2.512 |
| DORM-SHAPE | 54.879 | 17/17 | -3.034 | -6.181 | -3.125 |
| DORM-JOINT | 55.068 | 12/12 | -2.050 | -5.747 | -2.766 |
| DORM-RANK-LAG7 | 53.854 | 15/19 | -3.790 | -7.290 | -3.823 |
| DORM-SHAPE-LAG7 | 54.404 | 15/17 | -2.825 | -6.392 | -3.144 |
| DORM-JOINT-DELAY7 | 55.106 | 11/11 | -2.093 | -5.709 | -2.746 |
| DORM-INVERT | 55.626 | 2/1 | -0.323 | -4.894 | -3.102 |

### XRP 2020–21, 731 jours

LAST 56.684 %, PEER 55.998 %, nominal 57.433 %.

| Bras | BA % | R/D ajoutés | Borne vs nominal | Borne vs LAST | Borne vs PEER |
|---|---:|---:|---:|---:|---:|
| DORM-ALL | 55.332 | 24/42 | -3.784 | -3.486 | -2.141 |
| DORM-RANK | 55.493 | 25/42 | -3.622 | -3.400 | -1.668 |
| DORM-SHAPE | 56.103 | 31/44 | -3.001 | -2.591 | -1.183 |
| DORM-JOINT | 55.607 | 22/38 | -3.197 | -2.922 | -1.791 |
| DORM-RANK-LAG7 | 56.828 | 36/44 | -2.424 | -1.948 | -0.062 |
| DORM-SHAPE-LAG7 | 55.271 | 21/39 | -3.731 | -3.520 | -2.065 |
| DORM-JOINT-DELAY7 | 55.736 | 22/37 | -3.049 | -2.824 | -1.686 |
| DORM-INVERT | 57.679 | 25/25 | -1.079 | -0.807 | 0.401 |

### LTC 2019, 365 jours

LAST 53.709 %, PEER 54.332 %, nominal 54.407 %.

| Bras | BA % | R/D ajoutés | Borne vs nominal | Borne vs LAST | Borne vs PEER |
|---|---:|---:|---:|---:|---:|
| DORM-ALL | 54.332 | 20/20 | -2.060 | -3.001 | 0.000 |
| DORM-RANK | 53.514 | 15/18 | -2.756 | -3.944 | -1.653 |
| DORM-SHAPE | 54.332 | 12/12 | -1.760 | -2.515 | -1.371 |
| DORM-JOINT | 53.814 | 6/8 | -1.729 | -2.573 | -2.496 |
| DORM-RANK-LAG7 | 54.354 | 15/15 | -2.228 | -2.928 | -1.283 |
| DORM-SHAPE-LAG7 | 54.054 | 17/18 | -2.202 | -3.311 | -1.289 |
| DORM-JOINT-DELAY7 | 53.814 | 6/8 | -1.729 | -2.573 | -2.496 |
| DORM-INVERT | 54.399 | 1/1 | -0.599 | -1.817 | -1.877 |

### LTC 2020–21, 731 jours

LAST 53.245 %, PEER 51.973 %, nominal 53.661 %.

| Bras | BA % | R/D ajoutés | Borne vs nominal | Borne vs LAST | Borne vs PEER |
|---|---:|---:|---:|---:|---:|
| DORM-ALL | 52.658 | 19/29 | -2.315 | -2.653 | -0.337 |
| DORM-RANK | 53.183 | 11/16 | -1.462 | -2.014 | 0.125 |
| DORM-SHAPE | 52.825 | 13/21 | -2.323 | -2.762 | -0.240 |
| DORM-JOINT | 53.183 | 11/16 | -1.665 | -1.969 | -0.018 |
| DORM-RANK-LAG7 | 52.871 | 16/24 | -2.038 | -2.326 | -0.128 |
| DORM-SHAPE-LAG7 | 52.658 | 19/29 | -2.322 | -2.647 | -0.063 |
| DORM-JOINT-DELAY7 | 53.183 | 11/16 | -1.665 | -1.969 | -0.018 |
| DORM-INVERT | 52.276 | 11/23 | -2.525 | -2.963 | -0.985 |

## Verdict et prochaine recherche

- BTC 2019, JOINT 51,587 % : six réparations et quatre dommages ajoutés, borne contre nominal −0,548 pp. Le témoin à polarité inverse arrive à 52,335 % avec 24/19 et borne −1,759 ; le retard conjoint 51,304 %. Aucun signal de sélection robuste ni transport.
- BTC récent, ALL ne déclenche rien (nominal inchangé) ; RANK ajoute un dommage seul, SHAPE 28R31D, JOINT 29R35D, ce dernier réduit la BA à 57,671 %. INVERT 58,511 % et délai 57,696 % ; aucun sélecteur n'exploite les 59 réparations avec assez de précision. Le problème est bien l'identification causale, pas seulement la couverture du nominal.
- ETH récent SHAPE 56,873 % (11R9D, borne −0,363 pp vs nominal ; sous PEER57,646). INVERT 57,743 % mais borne −0,516 vs nominal et −1,375 vs PEER. XRP récent INVERT 57,679 % et borne +0,401 vs PEER, mais −1,079 vs nominal et sans transport. LTC 2019 et récent restent sous 60 % même avec ajout parfait seul ; le veto combiné changerait le support rétrospectif, pas le verdict. Aucun des 64 nouveaux bras n'a une borne strictement positive vs nominal.

Ne pas retuner les deux bits de bougie ou le seuil 12 sur ces fenêtres. Le gain structurel attendu est un nouveau discriminateur de réparation dans les désaccords jusque-là dormants, avec témoins appariés et permutation ou lag. Les deux plafonds ajoutés sont 16 diagnostics, non 16 nouveaux modèles ni validations. CUT/TWIN par origine non disponibles, pas d'inférence de rendement. Réserve fermée.

Rejeu : `python run.py trame-j1-bitstamp-source.EogYfw trame-d1-btc-later.6M00oh trame-d1-eth-source.yZZk39 trame-d1-eth-later.NMAzZ5 trame-j1-xrp/daily trame-j1-ltc/daily`. Le fichier metrics.json contient les scores parent, agrégats des huit nouveaux bras et plafonds ; le code produit également les comparaisons complètes, dont le SHA est indiqué ci-dessus.
