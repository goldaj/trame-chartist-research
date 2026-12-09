# D1-785 · WITNESSDECODER

À grammaire minute, origines et cible inchangées, permettre des effets non linéaires améliore légèrement le score du décodeur de PREFIXWITNESS en TRAIN long, mais aucun bras ne bat **TWIN 54,521 %**. Les interactions de signe font moins bien que la version additive sur les deux TRAIN. Le linéaire reproduit exactement les agrégats de D1-784.

| Tête | Dimensions (constante comprise si présente) | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| Linéaire | 5 | 53,775 % | 53,842 % |
| Additive par morceaux | 11 | 53,047 % | 54,139 % |
| Interactions avec signe courant | 21 | 52,691 % | 53,902 % |
| Interactions avec signe précédent | 21 | 53,970 % | 53,190 % |

Sur les 1 826 jours, les interactions synchrones modifient **139 décisions** face à TWIN avec TRAIN long ; leur écart contre le linéaire est **+0,059 point** (IC 95 % blocs mois [−1,016 ; +1,097]) et contre TWIN **−0,619 point** (IC [−2,123 ; +0,839]). Brier 0,247598 contre 0,247736 pour TWIN, sans en déduire une amélioration de direction. Les 1 781 dates avec token et les 45 laissées à TWIN sont communes à toutes les têtes. Aucun ajout au registre des grammaires.

[Protocole](PROTOCOL.md) prépublié (`f699e5ef0462f8cac355f570e225098e974db33e`), [code et fixtures](../../../research/token_grammar/witnessdecoder_d1_785.py), [agrégats, charnières et empreintes](metrics.json). Deux répliques identiques des agrégats (`ed6ef2574d77626dad0d7cafb8c75010cbeba89c8ff0cea9b8a3a22df4bb2228`) et des prédictions privées (`ecbc45262888db9b18a70ac7c28608bb0887ebcf6348d27d0e2e88d1986edf66`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.witnessdecoder_d1_785 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
