# D1-744 · BALLOTNEXT — prédire le prochain token, séparément de la direction BTC

La prochaine journée est classée en trois symboles : clause encore ouverte, fermée avant ou à la 12e heure, fermée après. Dans les 1 826 dates communes, ces classes représentent **73,44 %**, **12,92 %** et **13,64 %**. À l’origine de prévision, les entrées sont closes à t−2j ; seule la construction du label voit la journée cible. La direction du BTC n’est pas évaluée dans cet essai.

| TRAIN long, 1 432 jours | Perte du prochain symbole, bits/jour (plus bas = mieux) | Exactitude équilibrée |
|---|---:|---:|
| Fréquences de TRAIN | 1,1044 | 33,33 % |
| Fréquences selon le dernier symbole observé | 1,1055 | 33,33 % |
| Token de 5 champs | 1,1071 | 33,33 % |
| Token de 32 champs | 1,1113 | 33,33 % |

Tous les modèles longs choisissent la classe « ouvert » sur tous les jours : **73,44 % d’exactitude brute ne prédit pas les fermetures**. L’enrichissement accroît la perte de **0,0069 bit/jour** contre les simples fréquences (IC mensuel [+0,0018 ; +0,0119]) ; contre 5 champs, l’écart de +0,0042 bit reste incertain (IC [−0,0003 ; +0,0087]). TRAIN court (704 jours) ne renverse pas ce constat. Les champs permettent de reconstruire un vote passé, mais n’améliorent pas la prévision de l’état du prochain token sur ce test.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/ballotnext_d1_744.py), [agrégats et matrices de confusion](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/ballotnext_d1_744.py d1_744/a`. Pas d’ordre, réserve fermée, grammaire inchangée.
