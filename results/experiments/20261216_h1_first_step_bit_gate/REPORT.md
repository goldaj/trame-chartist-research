# H+1 · Le premier mouvement du parcours ne prédit pas mieux le signe suivant

| Précision équilibrée, 8 760 h par lot | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Premier signe, modèle figé | 56,735 % | 53,700 % |
| Premier signe, modèle actualisé | 56,783 % | 53,651 % |
| Signe au milieu, modèle actualisé | 56,849 % | 53,815 % |
| Ordre des extrêmes, modèle actualisé | 56,819 % | 53,678 % |

En estimation actualisée, le premier signe donne **1 réparation pour 5 torts**, puis **18 pour 31**. Les intervalles mensuels appariés restent sous zéro dans les deux lots (−0,084 à −0,012 point et −0,298 à −0,026). Le léger mieux du milieu (+0,019/+0,007 point) est compatible avec zéro et la Brier n’est pas meilleure que la recalibration par le signe CUT seul. La meilleure borne inférieure absolue est **55,97 % et 53,02 %**.

Le [bit synthétique](../20261216_gram_recovery_extrema_bit/REPORT.md) aide à **reconstruire la forme du passé**, mais ce test ne lui donne pas de pouvoir directionnel. Même le [transfert quotidien](../20261216_d1_first_hour_bit_gate/REPORT.md) est sous la référence ou à égalité pour le premier signe actualisé. La fenêtre horaire est strictement passée (une heure de marge), l’ordre est celui des clôtures, non des transactions. Mutation des futurs labels vérifiée, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_h1_token_amplitude_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis le dossier des entrées qualifiées.
