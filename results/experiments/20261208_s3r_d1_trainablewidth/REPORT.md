# D1-593 TRAINABLEWIDTH : plus d'itérations ne donne pas une meilleure direction

Cette fois la petite couche tanh s'ajuste elle aussi, contrairement aux projections gelées de [H1-678](../20261208_s3r_exotic_randomwidth/REPORT.md). Les bras partagent les mêmes huit ratios, deux graines déterminées à l'avance, le même entraîneur plein lot et le même seuil. Les scores du tableau moyennent les probabilités des deux graines avant le seuil.

| Largeur | 8 pas : direction / Brier | 64 pas : direction / Brier |
|---|---:|---:|
| 16 entraînables | 55,064 % / 0,247841 | 53,633 % / 0,248168 |
| 64 entraînables | 54,742 % / 0,247821 | 53,828 % / 0,248126 |
| 64 gelés | — | 53,828 % / 0,248126 |
| Ridge | 53,478 % / 0,247948 | — |
| TWIN | 54,521 % / 0,247736 | — |

Le 16 × 8 est à +0,543 point brut de TWIN, mais n'est pas une confirmation et son Brier est moins bon. Les deux graines seules donnent 54,869 % et 54,826 % dans cette case. À 64 × 64, **aucune décision** ne change face au même réseau gelé, malgré le déplacement moyen des poids internes (0,000274 en norme de Frobenius). Le pas plus long est à −0,914 point de 64 × 8, IC 95 % [−2,052 ; +0,227], et −0,693 point de TWIN [−1,989 ; +0,777]. Ce test ne tranche pas pour une couche qui apprendrait davantage, d'autres régularisations ou beaucoup plus de données. Le budget des deux replays est 7,93 et 9,28 secondes CPU, sous le plafond de 60 s chacun.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/trainablewidth_d1.py). Rejeu : `python research/token_grammar/trainablewidth_d1.py daily593/a` avec dépendances projet et BLAS mono-thread. Fixture du gradient par différences finies, emboîtement, futur modifié et deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués, TWIN comparable. Aucun accès aux réserves ni marchés.
