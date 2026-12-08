# D1-417 NECKLACE — 36 formes en assimilant les rotations

Sur huit lettres de deux heures, conserver la plus petite rotation regroupe les 256 mots binaires théoriques en **36 formes**, ou **30** si l'on assimile aussi la lecture inverse. Les 36 et 30 classes sont observées, contre 254 mots bruts sur 1 826 jours. Sur les 1 706 jours ajustables, la représentation tournée rencontre **11 formes inédites dans TRAIN**, contre **176** pour les mots bruts. La phase séparée permet de reconstruire exactement le mot sur fixture ; le modèle n'apprend pas une interaction phase × forme.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Collier (rotations assimilées) | 53,021 % | 0,247957 | 286 |
| Collier et phase séparée | 52,724 % | 0,247918 | 377 |
| Bracelet (rotation et inversion) | 52,547 % | 0,247897 | 300 |
| Mot brut | 52,325 % | 0,247912 | 220 |
| Marges seules | 52,707 % | 0,247774 | 188 |

Le regroupement réduit les cas sans exemple antérieur, mais son écart de +0,696 point face aux mots bruts reste incertain, IC par mois à 95 % [−0,655 ; +1,987], et il ne bat pas TWIN. La couverture du vocabulaire et la prévision du signe sont des mesures distinctes ; le prochain symbole n'est pas évalué.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/necklace_d1.py). Reconstruction des 256 mots, invariance à la rotation, distinction de certaines inversions et test causal de la fenêtre. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/necklace_d1.py daily417/a
```
