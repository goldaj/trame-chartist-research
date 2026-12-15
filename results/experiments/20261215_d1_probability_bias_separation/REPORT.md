# J+1 · Mieux noter les probabilités ne veut pas dire mieux prévoir la direction

Un recalage roulant de TWIN à partir des 63 dernières réponses closes ne prédit pas mieux la direction. Le témoin ignorant les 21 dernières réponses admissibles obtient un **Brier un peu meilleur sur les deux lots**, mais fait des prévisions directionnelles moins justes si on conserve le seuil d'origine. Le Brier n'a pas d'intervalle de confiance dans cet essai : ces petits écarts sont exploratoires.

| Bras | 2020 BA | 2021 BA | Brier 2020 / 2021 |
|---|---:|---:|---:|
| TWIN | 56,70 % | 55,84 % | 0,242934 / 0,249992 |
| Recalage, seuil fixe | 53,39 % | 52,86 % | 0,243856 / 0,251108 |
| Même recalage du seuil et de la probabilité | 56,70 % | 55,84 % | 0,243856 / 0,251108 |
| Recalage retardé de 21 réponses, seuil fixe | 53,77 % | 53,62 % | 0,242292 / 0,249817 |

Le recalage récent avec seuil fixe fait passer les hausses prédites de 51,91 % à 58,47 % en 2020, et de 46,98 % à 45,05 % en 2021, sans gain de direction. En 2021, 28 corrections pour 39 dommages. Déplacer en parallèle seuil et probabilité conserve exactement toutes les décisions par construction; cela isole l'essai de calibration. Les 63 cas employables étaient présents pour 366/366 puis 364/364 origines; aucune cible clôturée à l'origine ou au-delà n'entre dans ce recalage. Pas de choix de nouvelle fenêtre après le test.

[Protocole](PROTOCOL.md) gelé au commit `9dc2e92ea652e1b941ec409b08648fbcae14984c`. Garde UTC et fixture de mutation future passées. Rejeu `python check.py <TWIN-gelé.npz>`, [résultats agrégés](metrics.json), [code](check.py). Réserve fermée.