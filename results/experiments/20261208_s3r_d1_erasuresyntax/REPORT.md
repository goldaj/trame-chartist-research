# D1-609 ERASURESYNTAX — fragilité d’un mot à une lettre manquante

[Protocole](PROTOCOL.md) gelé avant l'essai (a39c26c9c1ac970917ad3d1e8b5f2e4d50f8290b). Une phrase alterne les signes de corps, se ferme à la répétition ou au zéro, et garde le fragment final non clos. On note nombre, plus grande longueur connue, interaction du signe d’entrée avec la mèche d’entrée, et longueur ouverte. À l’origine seulement, tester chaque suppression de couple corps/mèche et quantifier les écarts absolus moyens et maximaux du vecteur intact. Le témoin efface la lettre sans raccorder ses voisines ; un autre ne supprime que la quatrième lettre depuis la fin. Il ne s’agit pas de réviser des timestamps réels ni de simuler la disparition d’une cotation à venir.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| base | 54,521 % | 0,247736 | 0 / 0 |
| cross | 53,546 % | 0,247913 | 76 / 93 |
| intact | 53,724 % | 0,247886 | 74 / 88 |
| margins | 53,597 % | 0,247772 | 71 / 87 |
| neutral | 53,622 % | 0,247897 | 74 / 90 |
| single | 53,554 % | 0,247898 | 76 / 93 |

**Pas de gain.** La suppression modifie la signature de 1 825 fenêtres sur 1 826 face à la neutralisation ; seules **sept décisions** divergent. Les champs de fragilité n’améliorent ni la forme intacte (53,724 %) ni TWIN (54,521 %) ; 53,546 % au total, écart −0,975 point vs TWIN, IC 95 % apparié par mois [−2,311 ; +0,252] points. La structure est sensible sans devenir plus prédictive. 1 706 jours ajustables, repli TWIN ailleurs.

Collision synthétique d’inventaire et mutation du futur hors fenêtre vérifiées. Même source Bitstamp BTC/USD H1, référence et code épinglés dans les [métriques](metrics.json), convention mensuelle 20 jours d’embargo et minimum 90 TRAIN, deux replays privés exacts en 2,22 s à un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/erasuresyntax_d1.py daily609/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
