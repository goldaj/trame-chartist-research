# H+1 — Le graphe d’ordre des trois familles ne bat ni CUT ni les rangs simples

Les familles sont fortes hausses, fortes baisses, autres corps. Les soldes de précédence réels diffèrent des rangs temporels dans **2 465 puis 2 487** fenêtres ; la rotation en change 7 543 puis 7 575. Les cycles stricts n’apparaissent que **28/8 760 puis 25/8 760** fois : environ 0,3 % de chaque année. Champs définis avant l’origine, mêmes heures en 2020/2021.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Bilan sans ordre | 56,142 % | 53,645 % |
| Précédence des trois classes | 55,918 % | 53,347 % |
| Rangs des positions moyennes | 56,003 % | 53,708 % |
| Précédence tournée | 55,571 % | **53,843 %** |

Le candidat perd 0,913 point en 2020, IC [-1,645 ; -0,137], et 0,460 point en 2021 [-1,416 ; +0,452]. Le Brier se dégrade les deux ans, intervalles d’écart excluant zéro. En 2021 il corrige 831 décisions de CUT mais en dégrade 872. Les trois codes ont le même budget nominal de trois relations ternaires et exactement les mêmes observations ; les rangs simples visitent moins d’états (220/224 contre 373/369), différence pratique qui interdit de leur attribuer une capacité égale. La rotation (371/374) demeure le témoin le plus proche pour la taille et ne confirme pas le sens du gain. Aucun transfert retenu. CUT global reste 55,714 % sur 43 800 origines.

Vérifications : 26 279 origines initiales TRAIN, fenêtre historique épinglée, mutation du label futur du parent, témoin synthétique cyclique qui ne peut être rendu par des rangs. Rejeu CPU un fil : `python check.py parent.py loader.py`, [parent](../20261216_h1_minute_halves_vote/check.py) `e7f10f315261c42d0c0324501eac38d6bacb5002`, chargeur `10c6180e85ec6d893f128f902da9568d4825835b`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
