# H1-500 FRONTIER500 — le meilleur écart récent est négligeable

Onze bras principaux préspécifiés de H1-481 à H1-498, couvrant plages, mèches, flux, mots et plusieurs places, s'alignent exactement sur les **43 800 origines de CUT**. Tous donnent des suites de décisions distinctes. Pas de nouveau modèle ni de changement de référence.

| Résultat local | Mesure |
|---|---:|
| Repère CUT | 55,7143 % |
| Meilleur point estimé : H1-493 TRANSPOSE | 55,7184 % |
| Écart du meilleur bras | +0,0041 point |
| Mois où ce bras contribue positivement à l'écart | 29 / 60 |
| Placébos dont le meilleur écart est au moins aussi grand | 9 294 / 9 999 |
| Quantile 95 % du meilleur écart placebo | +0,1724 point |

Les inversions partagent les mêmes signes de bloc entre modèles, ce qui conserve leur dépendance. Chaque contribution mensuelle est pondérée par les effectifs globaux par classe ; un mois « positif » désigne cette contribution, pas le score recalculé séparément sur ce mois. La simulation est un diagnostic d'ordre de grandeur sous hypothèse d'échangeabilité des signes mensuels, pas un test de validation indépendante ni une borne sur les grammaires futures. Elle ne permet pas de promouvoir le meilleur point estimé. **60 % non atteints** ; 500 cycles H+1 ne veulent pas dire 500 grammaires uniques.

[Protocole](PROTOCOL.md), [statistiques par bras et empreintes](metrics.json), [code](../../../research/token_grammar/frontier500_h1.py). Fixtures d'égalité, de modèle parfait face à une règle constante et de signes de blocs partagés ; deux agrégats identiques à l'octet. Vecteurs privés, réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/frontier500_h1.py exotic500/a
```
