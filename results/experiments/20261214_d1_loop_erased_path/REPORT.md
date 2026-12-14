# J+1 : effacement des boucles, transfert du mécanisme horaire

[Protocole gelé](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| Ajustement | Test UTC | Jours | TWIN | Pile | Aire brute, même front | Résidu | Pas fermant | Premier front brut | Borne 5 % pile − TWIN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| long (1093 jours) | 2020 | 366 | 56.696 % | 57.492 % | 54.276 % | 56.135 % | 56.754 % | 55.161 % | -0.766 pt |
| long (1093 jours) | 2021 | 364 | 55.838 % | 54.703 % | 52.797 % | 53.664 % | 54.165 % | 54.446 % | -2.469 pt |
| near (365 jours) | 2021 | 364 | 55.838 % | 52.283 % | 52.821 % | 55.838 % | 51.441 % | 53.676 % | -6.675 pt |

En 2020, la pile corrige 10 prédictions et en dégrade 7 ; en 2021 le même ajustement ne se transfère pas (5 corrections, 9 dégradations). Les trois bornes de la pile sont négatives. Le résidu de la version récente est à égalité en précision en 2021 (2/2), malgré un Brier légèrement meilleur. La comparaison d’aire au même front isole l’effacement, mais ne valide pas de pouvoir prédictif hors échantillon.

Sur les tests longs, 175 et 155 tokens stricts sont émis, contre 273 et 260 bruts ; les signes pile/brut divergent à front commun sur 7 et 10 jours. Les zéros de score d’aire ne sont pas assimilés à l’absence d’un token. Les agrégats comptent séparément émissions et changements de décision. Le dernier jour dont la clôture serait en 2022 est exclu. Cible, seuil et jours sont identiques à TWIN pour chaque comparaison. Pas de signal de 60 % confirmé ni de sélection d’un bras après observation.

Réexécution : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py <répertoire des minutes publiques> <prédictions de référence TWIN>` ; les empreintes exactes sont dans le code. Aucune valeur de prix ni prévision unitaire publiée.
