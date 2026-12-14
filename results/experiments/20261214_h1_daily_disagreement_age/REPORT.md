# À H+1, la durée de désaccord avec TWIN change peu de verdicts et ne bat pas CUT

Sur **8 759 origines horaires 2021**, 8 737 couvertes par les deux verdicts journaliers utilisés ; TRAIN : 8 759 heures 2020. Les désaccords ouvrent des mots réinitialisés à chaque accord ou changement du journalier. Les branches gardent CUT exactement quand leur lettre ne s’active pas.

| Bras | Heures d’activation | Précision équilibrée | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT | — | 53,813 % | — |
| Durée du désaccord | 4 488 | 53,756 % | 6 / 11 |
| Lettre sans mémoire | 4 488 | 53,734 % | 6 / 13 |
| Âge calendaire seul au désaccord | 4 488 | 53,813 % | 0 / 0 |
| Phase de désaccord avec TWIN de la veille | 4 380 | 53,813 % | 0 / 0 |

La mémoire de frontière améliore le témoin sans mémoire d’environ 0,022 point, mais son delta vs CUT est −0,057 point (borne basse à 95 % **−0,126**). Activation fréquente ne veut pas dire décision changée. La branche calendaire et le retard changent les probabilités sans franchir le seuil. Cela ne contredit pas un autre usage multi-horizon ; la [cascade inverse vers J+1](../20261214_valid_d1_hourly_vote_cascade/REPORT.md), par exemple, porte sur un autre protocole. Aucun gain confirmé.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py CUT_NPZ TWIN_NPZ`. Inputs vérifiés ; aucune valeur de cible quotidienne lue ni réserve ouverte.