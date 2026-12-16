# BTC J+1 : l’oracle du menu de phase dépasse 60 %, sauf en 2021

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Sur **1 461 jours**, un arbitre qui **connaîtrait déjà la vraie direction** pourrait atteindre **61,98 %** avec les votes du menu réel, contre **54,01 %** pour TWIN. Il dispose de 118 réparations possibles (39 baisses, 79 hausses) et rencontre aussi **161 jours où au moins une alternative abîme une décision correcte de TWIN**. Rien ne dit comment faire le tri avant la clôture. Les modèles sans connaissance future restent sous TWIN.

| Lot | TWIN | Oracle du menu réel |
|---|---:|---:|
| 2018 | 49,92 % | 62,35 % |
| 2019 | 52,50 % | 62,89 % |
| 2020 | 56,65 % | 62,31 % |
| 2021 | 55,70 % | **59,51 %** |
| Ensemble | 54,01 % | 61,98 % |

Le simple seul donne au mieux 55,73 %. L’ajout de la rotation aléatoire augmente artificiellement le plafond à 64,34 % : un témoin sans sens de l’heure découvre lui aussi des bonnes bascules par hasard. Ce n’est donc pas une preuve d’un effet de la phase. La phase réelle offre 52 corrections exclusives dans son menu, les amplitudes seules 11 et le simple 5. Sous pondération des deux classes, il faudrait au moins 84 corrections parfaites sans contrainte de menu, ou au moins 88 si l’on ne choisit que parmi les 118 réparations réellement proposées et que l’on n’introduit aucune erreur. En 2021, l’oracle lui-même ne permet pas de franchir 60 % : il faut une source de nouvelles corrections.

Même entraînement historique, mêmes seuils, aucune nouvelle estimation avec les réponses. L’oracle ne consulte la vérité que pour mesurer la marge possible, pas pour établir une règle utilisable. Aucune donnée individuelle publiée et pas d’accès à la réserve 2022–2026. Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run.py <cache pré-2022>`.
