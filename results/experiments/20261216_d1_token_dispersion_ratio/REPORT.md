# J+1 · Le ratio de dispersion horaire ne se réplique pas au quotidien

| Exactitude du token (signe TWIN et quartile absolu) | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| Trois régimes de dispersion, compteur mis à jour | 13,66 % | **18,36 %** |
| Ratio contemporain, distribution mise à jour | 16,67 % | 16,71 % |
| Ratio contemporain, distribution figée | 15,85 % | 16,99 % |
| Ratio avec échelle retardée de sept jours | **18,85 %** | 16,44 % |

La conversion en quartiles absolus gagne **11 tokens** face au compteur direct en 2020 [écart apparié mensuel +0,27 ; +6,03 points], en perd **6** en 2021 [−4,62 ; +1,67] et ne bat pas le décalage d’une semaine sur les deux lots (−8 et +1). Elle détériore aussi la log-perte face au compteur direct deux ans de suite (1,3724→1,3934 et 1,3739→1,3988), et n’émet jamais le troisième quartile avec mise à jour. Apprendre après la réponse donne seulement **+3 puis −1** tokens exacts contre le ratio figé.

Ce résultat ne transpose pas la meilleure calibration du [ratio horaire](../20261216_h1_token_ratio_cdf/REPORT.md) : l’unité diffère (dispersion intrajournalière contre médiane horaire) et le filtre ne doit pas migrer à J+1 tel quel. TWIN reste **56,65 %/55,70 %** sur ce support. Précontrôle UTC (jour normal et deux changements d’heure) et mutation du futur passés. La réserve est intacte.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis le dossier des entrées qualifiées.
