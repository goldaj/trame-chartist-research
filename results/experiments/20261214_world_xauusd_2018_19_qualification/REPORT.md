# XAU/USD · Deux années de plus, et un biais d’horloge visible en 2019

[Protocole](PROTOCOL.md) · [Collecte](pull.py) · [Code](check.py) · [Agrégats](metrics.json). Deux ZIP officiels qualifiés, bid M1 EST fixe, 2018 et 2019. 2018 n’a aucun doublon ; 2019 comporte 60 répétitions strictement identiques et un saut arrière correspondant, aucun conflit. Ne pas imposer le nombre de doublons de 2020/21 comme règle générique.

| Année | Minutes distinctes | H1 strictes | Fenêtres de 12 H1 | Ancres 16 h NY | Fenêtres de 12 ancres ouvrées |
|---|---:|---:|---:|---:|---:|
| 2018 | 353 778 | 5 545 | 2 626 | 250/261 | 160 |
| 2019 | 352 628 | 5 425 | 2 151 | 250/261 | 158 |

Un 21 h UTC fixe décale 170 ancres chaque année ; en 2019 il **perd aussi 13 ancres valides**. En 2018 le masque est identique, pas les instants. Ces deux années donnent 4 777 fenêtres H1 et 318 J+1 supplémentaires, mais pas des jeux de test indépendants du choix de période si on les mélange. Prochain comparatif pertinent : 2021 inchangé, 2020 seul vs 2018–20 et une durée appariée entre années. Figer les empreintes des sources et les frontières avant modèle. Aucun fit, prix ni accès à la réserve.
