# WORLD : désaccord ETH/BTC spot natif vs ratio croisé

| Année | Heures | Tolérance par signe | Oppositions strictes | Un seul signe neutre | Deux signes neutres |
|---|---:|---:|---:|---:|---:|
| 2020 | 8764 | 0 pb | 162 | 49 | 0 |
| 2020 | 8764 | 1 pb | 34 | 296 | 105 |
| 2020 | 8764 | 5 pb | 0 | 357 | 1090 |
| 2021 | 8743 | 0 pb | 102 | 15 | 0 |
| 2021 | 8743 | 1 pb | 14 | 169 | 88 |
| 2021 | 8743 | 5 pb | 0 | 197 | 780 |

Le résidu de variation est exactement la variation du résidu entre prix natif et prix synthétique aux deux extrémités (vérification numérique à 1e−9 pb). Médiane / p95 du résidu absolu : 1.22 / 4.83 pb en 2020, 1.02 / 3.76 pb en 2021. Une neutralité parallèle n'est pas une opposition ; une comparaison au tick exige aussi les horloges de marchés effectives. Les seuils de 1 et 5 pb sont des témoins, pas des coûts de transaction ni une estimation du spread. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
