# D1-620 FROZENCAPTION — un dictionnaire partagé sur l'historique

**Le code partagé est meilleur pour reconstruire les corps, pas pour prévoir J+1.** Sur 6 824 symboles du suffixe déjà clos, donner la mèche au décodeur en utilisant une table issue exclusivement du passé économise **0,0185 bit par corps** contre table sans mèche (~1,32 %), et fait passer la reconstruction MAP de **46,63 % à 50,44 %**. Par rapport à la table locale conditionnelle, l'économie est de 0,228 bit. Ce ne sont pas des taux de prévision du prochain token futur.

| Variante | Bits par corps | Reconstruction MAP | Direction BTC J+1 équilibrée |
|---|---:|---:|---:|
| TWIN | — | — | 54,521 % |
| Table partagée sans mèche | 1,403263 | 46,63 % | 53,055 % |
| Table partagée à mèches permutées | 1,406043 | 46,63 % | 52,962 % |
| Table conditionnelle locale | 1,613170 | 42,48 % | 53,775 % |
| Table conditionnelle partagée | 1,384766 | 50,44 % | 53,691 % |

1 826 origines communes, dont 1 706 ajustées. Sur la direction : delta vs TWIN −0,830 point, IC mensuel 95 % [−2,312 ; +0,724] ; vs table locale −0,084 [−1,701 ; +1,453]. Les probabilités de reconstruction ne sont pas celles de la direction. Le coût en bits est descriptif et conditionne sur une mèche observée, sans facturer son acquisition. Le Brier de direction vaut 0,247542 (TWIN 0,247736, table locale 0,247254). Le score de direction local de D1-619 est exactement reproduit en agrégat.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/frozencaption_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.frozencaption_d1 sortie`. Vérifié : probabilités normalisées, mutation d'un suffixe ou du MONITOR sans effet sur la table, labels du MONITOR sans effet sur l'ajustement à entrées inchangées. Deux replays exacts (0,71 et 0,77 s). Pas de réserve 2022–26, ordres ni rentabilité.