# H+1 — Le vote M1 des deux demi-heures ne fait pas mieux que le déplacement
17 520 cibles horaires, mêmes bougies Bitstamp, même seuil natif de CUT. Une fenêtre entièrement close au moins une heure avant la prévision émet deux votes signés. La granularité 1 minute change **6 482/8 760 puis 6 198/8 760 tokens** par rapport au vote 5 minutes (74,0 % et 70,8 %).

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Vote M1 | 56,281 % | 53,842 % |
| Vote M5 | 55,929 % | 53,327 % |
| Déplacements des deux demi-heures | **56,879 %** | 53,823 % |

M1 bat le vote M5 en direction dans ces deux lots. Mais face à CUT, le vote M1 perd en 2020 et gagne seulement **0,035 point**, soit une direction juste supplémentaire nette sur 8 760, en 2021. Son Brier est plus mauvais que CUT dans les deux lots ; l’intervalle par mois exclut zéro en 2020 seulement. Le déplacement simple est à égalité pratique, et son petit avantage de précision directionnelle sur CUT ne suffit pas à le promouvoir.

Sources M1 épinglées 2019–21, 8 756 amorces, aucun trou interpolé, empreintes et mutation future vérifiées. Rejeu un fil sous verrou H1 : `PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
