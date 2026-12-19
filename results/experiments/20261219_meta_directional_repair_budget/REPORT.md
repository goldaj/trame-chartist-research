# Atteindre 60 % en ne changeant que 5 % des décisions demande très peu d’erreurs
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Calcul exact, mené uniquement sur les tables de confusion publiées de [CUT](../20261219_h1_cut_year_confusion/metrics.json) et de [TWIN](../20261219_d1_twin_year_confusion/metrics.json) (sans accès à des prix ni à la réserve).

| Part changée | H+1 : seulement les « hausse » de CUT | J+1 : seulement les « non-hausse » de TWIN |
|---|---|---|
| 1 % | Même sans erreur : plafond 56,33 % | Même sans erreur : plafond 57,20 % |
| 5 % | Au moins **839 bonnes corrections sur 876 (95,78 %)** | Au moins **33 sur 36 (91,67 %)** |
| 10 % | Au moins **1 268 sur 1 752 (72,37 %)** | Au moins **54 sur 73 (73,97 %)** |

À chaque décision modifiée, une réparation ajoute un demi-point de rappel pondéré par le nombre de cas de sa classe ; une dégradation perd le poids de l'autre classe. Les valeurs sont donc des **exigences minimales sur la précision du filtre**, pas des scores. À faible couverture, de belles statistiques sur quelques cas ne suffisent pas. Aucun algorithme n'a sélectionné ces cas, aucun 60 % confirmé. Rejouer `python run.py CUT_confusion.json TWIN_confusion.json`; deux sorties identiques (SHA `3da0b6f6ce1ef0f665a0138c08520927c38c79bf6d3e0ef9bbe4e5af01366418`).