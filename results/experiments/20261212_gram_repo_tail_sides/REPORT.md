# Asymétrie des distributions repo : un motif ancien qui disparaît en 2021

[Protocole](PROTOCOL.md) · [Code](check.py). `python check.py <cache de l'audit VALID>`. Les trois SHA sont vérifiés. La fixture montre que `+-0` et `-+0` peuvent partager la même médiane, la même largeur par marché et le même histogramme des signes : l'ordre des périmètres porte donc autre chose que ces métriques.

| Période | Séances | Triplet avec des côtés opposés | Bascule directe entre deux triplets divergents | Dont invisibles au témoin à histogramme |
|---|---:|---:|---:|---:|
| 2018 partielle | 188 | 123 | 46 | 2 |
| 2019 | 250 | 158 | 41 | 0 |
| 2020 | 251 | 48 | 17 | 0 |
| 2021 jusqu'au 30 décembre | 249 | 0 | 0 | 0 |

Deux séances sans quantiles interrompent le fragment. Bilan : 329 séances divergentes, mais seulement deux bascules que le sac de signes ne distingue pas, puis aucune divergence en 2021. La plupart des différences de séquence sont donc captées par un témoin plus simple. Ces résultats ne prouvent pas la cause du changement de régime ni l'absence de dispersion de taux ; ils invalident la couverture de ce découpage en transfert. Ne pas assouplir la règle après lecture du lot et appeler cela une réplication. Aucun score BTC, aucune lecture de réserve.
