# Budget exact : événements directionnellement exclusifs et objectif 60 %

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/0451dd5f05558dba08cbdab9daac8d32ed180c02/research/glass_ceiling/20261228_exclusive_event_repair_budget/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).

Inputs : [H1](https://github.com/goldaj/trame-chartist-research/blob/ae0a65602626cc8dc74e3b8459095910ea448924/results/experiments/20261228_h1_next_emission_exclusive_decoder/metrics.json), [J1](https://github.com/goldaj/trame-chartist-research/blob/aeed0db3aee3eb66330e8f6a96ddb51c2fad84c6/results/experiments/20261228_d1_next_emission_exclusive_decoder/metrics.json), [classes J1](https://github.com/goldaj/trame-chartist-research/blob/163fda287c4ef698dc45c4033278083d18bcf8a6/results/experiments/20261228_d1_median_chord_conditional_switch/metrics.json). Aucun retour de prix ni calcul de prévision.

Pour N0,N1, chaque correction d'une erreur de classe0 vaut 1/(2N0) en BA, et classe1 1/(2N1). Au dénominateur commun 2N0N1, l'objectif 60 % correspond à ceil(3D/5). Nous énumérons toutes les paires de nombres de réparations jusqu'aux erreurs oracle-exclusives classées dans les résultats précédents. La dernière colonne suppose que toutes les erreurs LAST au sein des sélections causales sont corrigées, et même toutes au poids le plus élevé : borne généreuse, non score réalisé.

| Fenêtre | LAST BA % | Oracle exclusif BA % | Erreurs éligibles | Minimum réparations parfaites | Borne optimiste sélection actuelle % |
|---|---:|---:|---:|---:|---:|
| H1-2019AugSep | 55,058 | 59,399 | 63 | impossible | 56,710 |
| H1-2019NovDec | 56,932 | 60,952 | 58 | 45 | 59,033 |
| D1-2015 | 44,059 | 47,083 | 11 | impossible | 45,189 |
| D1-2016 | 53,068 | 57,692 | 17 | impossible | 56,273 |
| D1-2017 | 46,597 | 51,742 | 20 | impossible | 49,975 |
| D1-2018 | 44,368 | 48,785 | 16 | impossible | 45,765 |
| D1-2019 | 51,005 | 55,642 | 17 | impossible | 53,830 |
| D1-2020 | 57,362 | 61,250 | 29 | 20 | 58,863 |

**Conclusion concrète :**
- À H+1 novembre–décembre 2019, il faudrait récupérer au moins **45 des 58** erreurs exclusives (77,59 %) avec zéro dégradation et choix favorable par classe. Si toutes 58 étaient réparées, au plus 13 dégradations au poids le plus faible pourraient être acceptées. Or la sélection actuelle ne rencontre que 30 erreurs LAST : même un décodeur parfait sur ce même masque serait au plus à 59,033 %.
- À J+1 2020–21, il faudrait au moins **20 des 29** erreurs exclusives (68,97 %) sans dégradation. Avec les 29 réparations, au maximum 9 dégradations au poids faible ; la sélection actuelle n'en rencontre que 10, donc borne 58,863 % même si toutes étaient corrigées au poids maximal.
- Dans les six autres fenêtres, même connaître tous les E vrais exclusifs ne suffit pas à atteindre 60 %. Le mécanisme ne peut donc pas servir seul à l'objectif général, et il faut élargir la couverture des erreurs réellement détectables plutôt que seulement optimiser le décodeur sur le masque actuel.

Les deux cibles demandent une nouvelle source d'information ou un meilleur routeur causal, pas une multiplication de codes synonymes. Ce sont des budgets sur les dates exploratoires connues et sur LAST, non des résultats de marché, ni des garanties de généralisation ou de borne 95 %. En particulier aucune conclusion de correction relative à COUNT, CUT ou TWIN sans leurs vecteurs appariés. Réserve fermée, aucun nouveau backtest.
