# D1-550 AMPLITUDEMIX — séparer amplitude et direction sans changer l'objectif

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/amplitudemix_d1.py)

La médiane TRAIN fixe la frontière entre petites et grandes amplitudes du **lendemain**. Le modèle apprend deux corrections résiduelles distinctes dans TRAIN et les mélange à l'origine avec une **amplitude prédite**, pas réalisée. Une fixture change les vraies amplitudes et directions hors TRAIN sans modifier les sorties. Tous les jours admissibles restent dans le score principal. Le modèle auxiliaire ne franchit pas à lui seul un seuil directionnel : 50,930 % de précision équilibrée sur l'ampleur, contre 51,407 % avec les amplitudes seules et 50 % pour la constante ; son Brier ne bat pas la constante.

| Bras | Direction, précision équilibrée | Brier direction |
|---|---:|---:|
| Mélange pondéré par le modèle complet | 51,820 % | 0,250400 |
| Mélange, poids via amplitude seule | 52,006 % | 0,250337 |
| Mélange, poids constant TRAIN | 51,964 % | 0,250350 |
| Ridge global | 51,634 % | 0,250229 |
| TWIN | 54,521 % | 0,247736 |

Contre TWIN, −2,700 points, IC mensuel 95 % [−5,001 ; −0,349]. Le poids appris change seulement 22 décisions par rapport au poids constant ; il n'améliore pas le modèle. Deux replays exacts, réserve fermée.
