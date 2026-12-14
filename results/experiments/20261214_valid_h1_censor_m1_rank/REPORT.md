# VALID · Le rang de la forme M1 ne transfère pas non plus

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur les seuls désaccords CUT/CENSOR, **2 027 en 2020 et 1 829 en 2021**, le score de forme des cinq dernières minutes gardées donne une AUROC de **0,493 / 0,517** ; la forme du bloc précédent donne **0,482 / 0,518**. Le classement du bloc récent n’isole donc pas systématiquement les bonnes bascules.

| Filtre récent, tous les résultats sur les 8 760 origines annuelles | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Seuil causal : 90e percentile du TRAIN | 56,655 % (25/41) | 53,823 % (30/29) |
| Meilleurs 10 % par score de l’année (diagnostic) | 56,534 % (88/114) | 53,857 % (93/89) |
| Meilleurs 25 % par score de l’année (diagnostic) | 56,093 % (221/285) | 53,803 % (228/229) |

Au seuil appris en TRAIN, **33,76 %** des rotations appariées font au moins aussi bien en 2021, et **88,43 %** en 2020. Les deux quotas annuels connaissent les scores futurs du bloc, pas leurs labels ; ils servent à isoler le rang et ne sont pas déployables. On peut exclure cette forme M1 comme routeur transférable sans incriminer seulement son seuil. Le [plafond rétrospectif de CENSOR](../20261214_valid_h1_censor_isolate/REPORT.md) ne change pas. Il reste à chercher une autre information observable, ou à traiter le désaccord comme une zone d’incertitude plutôt qu’une instruction de bascule. Registre pré-2022, réserve fermée, aucun prix ni prévision unitaire publiée.

Rejeu : `python check.py CUT54.npz CENSOR115.npz DOSSIER_BITSTAMP_M1` avec empreintes dans le code.