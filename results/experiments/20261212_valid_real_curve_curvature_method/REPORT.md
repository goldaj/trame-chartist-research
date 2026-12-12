# VALID — Le signe de courbure réelle apporte peu, sa taille dépend de la méthode

251 séances communes du fichier de comparaison [Trésor américain](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed), exercice 2021, méthodes HS et MC. Statistiques sur les résidus bruts en points de base, avant la division par la pente positive 5→30.

| Maturité intermédiaire | Changements de signe, méthode à méthode | Oppositions strictes qui survivent à ±0,5 pb par taux | Résidu : écart absolu des méthodes (médiane / P90 / max) |
|---|---:|---:|---:|
| 7 ans | 6/251 (4 oppositions, 2 zéros) | **0** | **2,2 / 6,2 / 11,8 pb** |
| 20 ans | 0/251 | 0 | **1,0 / 3,0 / 7,0 pb** |

Le signe de 20 ans est positif partout pour les deux méthodes, et celui de 7 ans partout dans la méthode MC. Les signes grossiers 5→10 et 10→30 concordent partout. Ne pas prendre la concordance du signe comme preuve que les amplitudes sont interchangeables. Si on teste une amplitude autour du 10 ans, conserver un modèle par méthode ou une marge contre les écarts observés, avec même horloge; ne pas enrichir en forçant des rares changements de signe quasi nuls. Le scénario d’arrondi ±0,5 pb ne représente pas une erreur garantie du marché.

[Protocole](PROTOCOL.md), `OPENBLAS_NUM_THREADS=1 python check.py`, empreinte du CSV vérifiée. Aucune lecture des prévisions, aucun score ou réserve.
