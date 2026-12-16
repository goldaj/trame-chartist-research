# VALID — Le score J+1 proche de 60 % cache deux effets différents

Rapprochement des agrégats, sans nouveau fit ni lecture des labels individuels. Les variations nettes par classe ont une solution entière unique avec les effectifs du même lot. Les classes restent désignées par leur effectif.

| Lot | Déplacement seul vs TWIN : jours nets minoritaire / majoritaire | Avec nombre de retours vs TWIN | Effet du nombre de retours seul |
|---|---:|---:|---:|
| 2020 | +13 / −13 | +11 / −2 | **−2 / +11** |
| 2021 | −15 / +1 | −15 / −5 | **0 / −6** |

Contrairement au déplacement seul en 2020 (zéro jour net gagné), les retours gagnent réellement neuf jours nets : +2,46 points de taux brut, +1,96 point de BA contre le déplacement seul. Mais ils le font en réparant la classe majoritaire (+5,21 points de rappel) et en dégradant légèrement la minoritaire (−1,29). En 2021, l’effet sur le rappel majoritaire s’inverse (−3,21 points), et le gros déficit sur la minoritaire vient déjà du correcteur par déplacement (−15 jours). Ce n’est donc ni une simple illusion du score équilibré ni un signal fiable dans les deux classes. Pour la suite, isoler l’effet d’un nouveau descripteur face au même correcteur sans ce descripteur, en plus de TWIN, avant de chercher à le router.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json) · [Backtest source](../20261216_d1_open_revisit_clock/REPORT.md). Audit rétrospectif ; seuil non atteint, réserve fermée.
