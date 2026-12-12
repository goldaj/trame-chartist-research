# H+1 : l’accord des échéances ne relève pas CUT de façon démontrée

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Origine des données](../20261212_world_deribit_trades_extension/REPORT.md). Huit jours avant 2022, 184 origines communes. Aucun entraînement, choix de signe ou ajustement de seuil ; CUT repris sur les autres heures.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées | Intervalle descriptif de différence vs CUT (points) |
|---|---:|---:|---:|---:|
| CUT | 54,406 % | 0,247458 | – | – |
| Comptage, candidat | 54,441 % | 0,246870 | 14 / 14 | [−3,88 ; +4,37] |
| Quantité, témoin | 55,949 % | 0,246721 | 17 / 14 | [−4,76 ; +7,90] |
| Une voix retardée | 54,335 % | 0,248804 | 14 / 14 | [−5,97 ; +5,56] |

La quantité a un avantage brut de **1,54 point** sur ce lot, mais seulement trois erreurs nettes évitées, intervalle compatible avec aucune amélioration, huit blocs. Ne pas la promouvoir (ni reparamétrer sur ces mêmes dates). Sur 43 800 origines, CUT 55,714 % ; repli du témoin quantité **55,721 %**. Un oracle sans erreur qui corrige uniquement ses 47 heures d'émission atteindrait **55,764 %** sur cette cohorte, pas 60 %. Ce plafond porte uniquement sur cette couverture discontinue, pas sur des archives continues. La valeur de marché de la lecture n'est pas établie. Aucun fichier source, label individuel ou ordre publié.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_h1_deribit_expiry_duet_pilot/check.py results/experiments/20261212_gram_option_duet_transfer/check.py results/experiments/20261212_gram_option_expiry_duet/check.py RÉPERTOIRE_DÉCOUVERTE RÉPERTOIRE_HUIT_DATES`.