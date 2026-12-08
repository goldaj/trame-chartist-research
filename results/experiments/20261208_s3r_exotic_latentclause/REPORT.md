# H1-541 LATENTCLAUSE

Deux sorties distinctes. Sur 43 056 fenêtres ajustées, prédire le **type** de la prochaine bougie (amplitude et asymétrie) donne 29,02 % d'exactitude brute, contre 27,15 % avec fréquences TRAIN. La perte logarithmique passe de 1,38218 à 1,38098 nats. Le décodeur directionnel reçoit uniquement cette distribution estimée et jamais le type observé à l'instant cible.

| Bras sur la direction | Précision équilibrée | Brier |
|---|---:|---:|
| Probabilités des quatre types | 55,657 % | 0,245625 |
| Fréquences de types TRAIN | 55,678 % | 0,245605 |
| Type le plus probable | 55,094 % | 0,247083 |
| Association type→résidu permutée | 55,502 % | 0,245690 |
| Ridge direct | 55,634 % | 0,245502 |
| CUT | 55,714 % | 0,245642 |

Écart vs CUT −0,057 point, IC95 apparié par mois [−0,199 ; +0,082] ; contre fréquences −0,021 [−0,078 ; +0,036]. Même si le symbole est ponctuellement mieux anticipé et que pondérer les types bat le choix d'un seul, l'information sur sa probabilité ne bat pas le témoin de fréquences sur la direction. Le type et la direction ne partagent pas nécessairement le même signal.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/latentclause_h1.py). Plis mensuels, seuil et repli CUT conservés. Deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/latentclause_h1.py exotic541/a` ; répéter avec `exotic541/b`.
