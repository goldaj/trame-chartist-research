# D1-685 · INVENTORYRELEASE — le contraste de stocks ne bat pas TWIN

Premier test, un coefficient par bras, avec **six annonces pré-2017** à l'origine principale et **cinq au retard d'un jour**. Décodeurs et coupures figés avant les scores. Un mois particulier n'est pas un événement supplémentaire dans la base. Les deux contrôles de bord ont exclu une cible qui serait tombée exactement en janvier 2017 pour TRAIN retardé et une qui serait tombée exactement dans la réserve pour MONITOR retardé. Les dates principales sont inchangées.

| Exactitude équilibrée | Premier minuit, 57 cas | +1 jour, 56 autres cas |
|---|---:|---:|
| TWIN | 61,207 % | 45,769 % |
| Contraste auto−hors auto, amplitude | 59,421 % | 44,359 % |
| Signe du contraste | 54,002 % | 53,462 % |
| Croissance du détail total | 61,207 % | 42,436 % |
| Contraste d'édition précédente | 61,207 % | 49,359 % |

Candidat principal : **1 correction, 2 dégradations**, −1,786 point sur annonces (IC 95 % par trimestre **[−7,69 ; +4,57]**). BA globale **54,470 %** vs TWIN **54,521 %**, 1 826 jours avec repli. Le signe seul à +1 jour affiche +7,69 points sur 56 annonces, mais n'est pas le candidat principal et son IC **[−5,56 ; +23,36]** inclut zéro ; ses 18 changements n'en font pas un signal solide. Le Brier varie de 0,247876 à 0,247569 sur les annonces principales, sans effet directionnel établi.

Horodatage causal, correspondance des clôtures de TRAIN (6/6 puis 5/5 entre sources) vérifiée, paramètres privés scellés et deux réexécutions identiques octet pour octet. Corpus, protocole et garde chronologique épinglés dans les métriques. Aucune réserve ni ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.inventoryrelease_d1_685 daily685/a
python -m research.token_grammar.inventoryrelease_d1_685 daily685/b
cmp daily685/{a,b}/metrics.json
cmp daily685/{a,b}/private_predictions.npz
cmp daily685/{a,b}/selection.json
```
