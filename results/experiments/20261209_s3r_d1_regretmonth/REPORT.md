# D1-653 · REGRETMONTH — repondérer les mois en fonction du tort ajouté

Ne pas confondre un mois où TWIN souffre avec un mois où la grammaire l'aggrave. Sur les mêmes 1 826 jours, les champs sont identiques entre décodeurs. Les poids sont ajustés avant chaque mois évalué.

| Pondération | Précision équilibrée J+1 | Brier |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Excès d'erreur sur TWIN | 53,783 % | 0,247745 |
| Origines égales | 53,538 % | 0,248103 |
| Mois égaux | 53,275 % | 0,248119 |
| Erreur brute par mois | 52,936 % | 0,248486 |

La pondération par excès d'erreur bat nominalement celle par erreur brute de +0,847 point, mais l'intervalle apparié [−0,388 ; +2,062] ne l'établit pas. Face à TWIN : −0,737 point [−2,186 ; +0,752], 86 corrections et 99 dégradations. Le plus gros poids mensuel médian par pli vaut 4,67 % (8,07 % avec l'erreur brute) ; le maximum atteint 42,18 % dans un pli, rappel que le plafond agit sur les logarithmes avant normalisation et ne borne pas directement la part d'un mois.

1706 jours ajustables, 120 en repli TWIN. Aucun poids ajusté sur le mois en cours d'évaluation. [Protocole](PROTOCOL.md), [agrégats et empreintes](metrics.json), [outil](../../../research/token_grammar/regretmonth_d1_653.py). Deux replays exacts ; aucune réserve ouverte. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/regretmonth_d1_653.py daily653/a`.
