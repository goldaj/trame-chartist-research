# VALID · Diversifier les jours des analogues ne répare pas la prévision

Dans le [modèle à 64 voisins horaires](../20261215_h1_analog_four_hour_words/REPORT.md), la médiane des jours distincts varie selon le jeton : **31/33 jours** (résumé seul, 2020/2021), **54/56** (mot ordonné) et **41/43** (mot trié). Pour le résumé, **4 872/8 759** voisinages en 2020 et **3 715/8 759** en 2021 représentent moins de 32 jours. Le mot ordonné diversifiait déjà les dates, sans avantage sur CUT.

| Variante | 2020, heures / jours distincts | 2021, heures / jours distincts |
| --- | ---: | ---: |
| Résumé seul | 56,004 % / 56,140 % | 53,160 % / 52,739 % |
| Mot ordonné | 55,374 % / 55,699 % | 53,597 % / 53,558 % |
| Mot trié | 56,437 % / 56,612 % | 53,233 % / 53,175 % |
| CUT | 56,825 % | 53,813 % |

L'écart jours distincts contre heures sur le mot ordonné a pour IC95 **[−0,269 ; +0,984]** et **[−0,566 ; +0,529]** points. Le 64e voisin distinct est plus éloigné (écart médian +0,032/+0,030 pour ce mot), ce qui peut compenser le gain de diversité. L'essai établit la concentration initiale du voisinage, mais pas un effet positif de sa suppression ni l'indépendance des fenêtres entre deux dates adjacentes.

Rejouer au checkout TRAME avec `PYTHONPATH=. python check.py <pilote analogues épinglé> <squelette graphe H1 épinglé>`, un fil CPU. Aucun réglage du seuil ni modification du score de référence. Pas de réserve ni données individuelles.