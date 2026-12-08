# H1-672 SUCCESSORQUOTIENT : compresser 81 mots en neuf types n'améliore pas CUT

Deux mots différents deviennent équivalents quand ils annoncent des signes similaires pour les quatre corps suivants. La partition est apprise sur successeurs mûrs, gelée par pli, puis comparée à une rotation des réponses TRAIN et à un suffixe à neuf types. Le prochain symbole n'est jamais un champ de prévision.

| Bras | Direction BTC H+1 équilibrée | Brier | Signe du prochain bloc (bits, plus bas = mieux) |
|---|---:|---:|---:|
| Neuf types par successeur réel passé | 55,679 % | 0,245564 | 0,995707 |
| Neuf types, successeurs désynchronisés | 55,588 % | 0,245649 | 0,999234 |
| Suffixe fixe, neuf types | 55,629 % | 0,245624 | 0,995093 |
| 81 mots exacts | 55,674 % | 0,245596 | 0,997186 |
| Dernier signe seul | 55,693 % | 0,245600 | — |
| CUT intact | 55,714 % | 0,245642 | — |

Le témoin suffixe fait légèrement mieux sur la log-loss du prochain bloc. Le dictionnaire appris fait 23 019/43 054 symboles justes, soit 53,47 %, contre 53,73 % pour le suffixe et 53,93 % pour les mots exacts. Deux cas auxiliaires sont exclus faute de maturité avant 2022. Sur 43 800 origines de direction, le dictionnaire appris change 1 013 décisions face à CUT ; l'écart de direction vaut −0,036 point, IC 95 % [−0,175 ; +0,111]. Face au témoin désynchronisé l'écart de +0,091 point inclut zéro [−0,058 ; +0,241]. La compression n'apporte donc pas de gain directionnel établi.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/successorquotient_h1.py). Rejeu : `python research/token_grammar/successorquotient_h1.py exotic672/a` avec dépendances projet et BLAS mono-thread. Fixtures et deux replays exacts. Bootstrap apparié mensuel 2 000 tirages, hachages dans les métriques. G1/G2/CX96 non rejoués dans ce test mécaniste. Rien après 2021 utilisé, aucun marché.
