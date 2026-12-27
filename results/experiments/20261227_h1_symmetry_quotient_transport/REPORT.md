# Quotient par symétrie H+1 — transport exploratoire

Protocole [préenregistré](PROTOCOL.md) au commit `c18fc8c8b4ce24e8f3dcfa29ea5779a291849cf4`. 8725 origines TRAIN 2018, 2858 TEST en deux segments de 1429 heures. Neuf ajustements, deux exécutions identiques octet pour octet, SHA-256 du résultat natif `c0fbb0b0f7683f2d576f97e3284868ffdfb57f48e3c4109219ddabf3ed52cc63`. Involutions, commutation, normalisation et équivariance contrôlées exhaustivement sur les deux alphabets de 256 mots. Cible exacte BTC/USD prochaine clôture, mêmes dates pour tous les bras, pas de réétiquetage. Les 35 clôtures fournissent les 34 rendements nécessaires, dont les 30 précédant la première des quatre lettres. Les deux classes sont équilibrées au moment de la décision, aucun ajustement sur TEST.

| Bras | BA % | NLL équilibrée | Δ vs LAST pp | Borne unilatérale 95 % | Réparations / dégradations |
|---|---:|---:|---:|---:|---:|
| LAST | 55,987 | 0.68598 | 0,000 | 0,000 | 0 / 0 |
| SIGN-FREE | 53,644 | 0.69863 | -2,343 | -3,636 | 302 / 372 |
| SIGN-FLIP | 53,391 | 0.69227 | -2,596 | -3,996 | 254 / 327 |
| SIGN-REVERSE | 53,552 | 0.69156 | -2,435 | -4,072 | 431 / 499 |
| SIGN-BOTH | 54,778 | 0.68851 | -1,209 | -2,970 | 420 / 451 |
| MAG-FREE | 53,408 | 0.70405 | -2,579 | -4,067 | 379 / 455 |
| MAG-FLIP | 54,297 | 0.69666 | -1,690 | -3,163 | 303 / 351 |
| MAG-REVERSE | 52,497 | 0.70007 | -3,490 | -5,027 | 408 / 510 |
| MAG-BOTH | 51,569 | 0.69613 | -4,418 | -6,309 | 422 / 546 |

SIGN-BOTH réduit la NLL de FREE et gagne descriptivement 1,134 points sur FREE, mais borne -0,708 et reste sous LAST. MAG-FLIP améliore descriptivement son FREE, sans borne positive. La symétrisation est donc une régularisation des mots rares, pas une information indépendante. Aucune variante ne bat LAST. Les 9 bras testent la contrainte déjà explorée à J+1, sans réajustement ni sélection de seuil. La comparaison CUT 55,308 % est seulement descriptive : vecteur exact absent, dates différentes. La réserve 2022–2026 reste fermée ; aucun 60 % confirmé.

[Code](runner.py) · [Métriques](METRICS.json). Rejouer avec Python/Numpy et les quatre répertoires d'archives Bitstamp épinglées ; licences originales et données tierces distinctes. Les résultats publiés sont des agrégats, pas les prix.
