# WORLD : la dernière décimale ne suffit pas à réconcilier la paire

| Année | Jours | Oppositions nominales | Oppositions certaines sous tolérance | Bandes natif/croisé disjointes ouverture / clôture | Bandes de variation disjointes |
|---|---:|---:|---:|---:|---:|
| 2018 | 365 | 13 | 13 | 361 / 364 | 360 |
| 2019 | 365 | 13 | 11 | 357 / 359 | 360 |

Cette perturbation de ±une demi-décimale du fichier est une hypothèse descriptive. En particulier, le format CSV des minutes n’est pas un registre des ticks ni un horodatage de la dernière transaction. Un résidu persistant peut encore provenir d’horloges différentes ou d’un prix de dernier échange peu frais, et ne suffit pas à rendre le signal indépendant. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Pas de score et réserve fermée.
