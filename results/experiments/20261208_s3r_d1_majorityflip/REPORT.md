# D1-559 MAJORITYFLIP — une seule heure explique presque toute l’opposition

Sur les 6 824 groupes de quatre heures des jours ajustables, **418 (6,1 %)** présentent une opposition entre le vote des corps fins et le signe du corps agrégé. Retirer le plus gros corps, tout en conservant les gaps, redonne le signe du vote dans **409/418 cas (97,8 %)**. Le signe avec/sans gaps diffère dans 255 groupes, dont 58 groupes opposés : ce n’est pas le même mécanisme. Ce retrait est un diagnostic contrefactuel sur le passé, il ne change pas la cible.

Sur 1 826 jours, **53,783 %** contre **53,165 %** vote décalé, **54,055 %** retrait de la première heure, **53,453 %** marges seules et **54,521 %** TWIN. La différence face au retrait fixe n’affecte que sept décisions, et face aux marges 18. IC95 mensuel vs TWIN [−2,818 ; +1,388] points ; Brier également moins bon que TWIN. Détecter pourquoi le vote fin contredit la bougie agrégée ne donne pas une meilleure prévision.

[Protocole préalable](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/majorityflip_d1.py). Deux replays exacts (métriques et prédictions privées) par `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.majorityflip_d1 daily559/a`. Fixture de baisse dominante, permutation et test futur. Réserve fermée.
