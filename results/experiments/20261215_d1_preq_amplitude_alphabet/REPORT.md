# J+1 — Le gain de token au seuil médian ne se généralise pas aux terciles

Le codage garde quatre symboles : sens × amplitude faible/forte. Le seuil est appris sur TRAIN, puis figé. 730 jours évalués en 2018–19 et 731 en 2020–21. Toutes les décisions de sens de TWIN sont conservées : 51,32 % et 56,32 % de précision équilibrée sur ces deux lots, et non les références globales. La comparaison ci-dessous porte sur le top-1 du token exact, pas sur le sens.

| Période | Seuil TRAIN | Amplitudes fortes au test | Intervalles : gain en points [IC95 %] | Volume signé : gain en points [IC95 %] |
|---|---|---:|---:|---:|
| 2018–19 | Tercile bas | 57,67 % | -0,27 [-1,79 ; 1,36] | 0,82 [-2,19 ; 4,13] |
| 2018–19 | Médiane | 39,73 % | 3,84 [0,41 ; 7,36] | 0,82 [-2,06 ; 3,81] |
| 2018–19 | Tercile haut | 26,03 % | 0,00 [-2,32 ; 2,18] | 1,23 [-0,69 ; 3,01] |
| 2020–21 | Tercile bas | 67,99 % | -0,68 [-2,44 ; 0,84] | -0,41 [-1,63 ; 0,69] |
| 2020–21 | Médiane | 48,70 % | 2,74 [-0,68 ; 6,02] | 0,00 [-2,76 ; 2,73] |
| 2020–21 | Tercile haut | 30,23 % | 1,37 [-1,36 ; 3,97] | 0,27 [-2,45 ; 2,71] |

**Seul Intervalles à la médiane en 2018–19** a un intervalle positif pour le token exact : 29,32 → 33,15 %. Le même test en 2020–21 donne 28,86 → 31,60 %, mais l’intervalle comprend zéro. En 2018–19, le tercile bas améliore la log-loss avec les deux stratégies, sans gain robuste de token exact. En 2020–21, aucun seuil ne donne un gain de log-loss établi. Des top-1 bruts plus élevés sur certains terciles ne sont pas un gain, car les classes et leurs fréquences changent.

**Décision :** garder le seuil médian pour la comparaison déjà annoncée et considérer le gain comme dépendant du codage, non comme une amélioration générale. Ne pas sélectionner un nouveau seuil sur ces mêmes périodes. Pas de nouveau score directionnel, ni d’ouverture de la réserve, ni de conclusion financière.

[Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Depuis la racine du panel : `python check.py BASE.py NATIVE.py`. Les fichiers parent sont épinglés par empreinte Git dans le script.
