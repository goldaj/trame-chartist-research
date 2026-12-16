# VALID — Le petit gain du consensus horaire ne résiste pas aux mois

Règle causale inchangée : retourner la direction de CUT seulement quand les deux experts volume et analogues la contredisent. Hors consensus, probabilité CUT ; en consensus, moyenne des deux scores au même seuil. Les points des deux années sont comparés sur les mêmes 8 760 heures et les intervalles sont appariés par rééchantillonnage mensuel.

| Lot | Gain directionnel sur CUT, points et intervalle 95 % | Janv.–juin / juil.–déc. | Mois positifs / nuls / négatifs |
|---|---:|---:|---:|
| 2020 | +0,108 [−0,218 ; +0,435] | +0,168 / +0,029 | 5 / 2 / 5 |
| 2021 | +0,285 [−0,372 ; +0,997] | +0,929 / −0,352 | 7 / 0 / 5 |

Le Brier baisse de 0,000070 et 0,000166, mais les intervalles correspondants incluent aussi zéro. En 2021, l’avantage directionnel moyen ne se retrouve pas au second semestre. Le menu possède de vraies corrections complémentaires, mais ni leur intersection simple ni leur couverture d’oracle ne constituent de gain robuste. Ne pas promouvoir la règle d’accord seule.

[Protocole](PROTOCOL.md) · [Calcul](check.py) · [Agrégats](metrics.json) · [Contributions des experts](../20261216_valid_h1_analog_volume_overlap_exact/REPORT.md). Rejouer `python check.py overlap.py volume.py analog.py parent.py base.py bornes.json` depuis le dossier contenant `input/`. Aucun nouveau fit, réserve fermée.
