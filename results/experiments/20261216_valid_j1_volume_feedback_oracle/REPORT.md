# VALID — Apprendre à chaque clôture ouvre peu d’erreurs inédites sur ce token

Les 366 cas de 2020 et 365 cas de 2021 sont ceux du [pilote volume relatif](../20261216_d1_relative_volume_rank_feedback/REPORT.md), sans nouvel ajustement. Les cinq séries de décisions sont distinctes. Les seuils sont natifs et les votes comparés sont à quatre probabilités moyennées.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Moyenne causale avec retour immédiat | 54,171 % | 53,731 % |
| Moyenne causale avec masque tourné à la place du retour immédiat | 55,118 % | 54,266 % |
| Oracle sans expert immédiat | 71,115 % | 68,816 % |
| Oracle avec expert immédiat | 72,536 % | 69,912 % |
| Oracle avec masque tourné à la place | 73,741 % | 70,474 % |

En ayant les réponses, l’expert immédiat ajoute 6 réparations qui manquaient à tout le menu en 2020 (toutes des hausses), puis 4 en 2021 (2 dans chaque classe). Gain brut +1,422 puis +1,097 points, intervalles descriptifs par mois [+0,244 ; +2,871] puis [0,000 ; +2,375]. Le bras immédiat et le retardé réparent tous les deux les mêmes 35 erreurs de TWIN chaque année ; l’immédiat en ajoute 8 et 5 par rapport au retard seul, le tardif en ajoute 5 et 3 par rapport à l’immédiat seul. Pour atteindre 60 % dans le seul scénario sans nouvelle erreur, il faudrait récupérer 21,08 % / 30,27 % du poids réparable découvert par cet oracle.

Le témoin tourné fait pourtant monter davantage le plafond et le vote causal reste sous TWIN. **Un plafond plus élevé peut simplement signaler davantage de désaccords, pas une meilleure information sur quand corriger.** Ce résultat n’écarte pas l’apprentissage à chaque clôture dans les autres stratégies. Il écarte ici l’usage du plafond comme argument en faveur de cette variante précise.

`python check.py volume.py parent.py loader.py` ; garde d’empreinte sur les trois sources, mêmes fenêtres UTC, réserve fermée, aucun chiffre par cas publié. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
