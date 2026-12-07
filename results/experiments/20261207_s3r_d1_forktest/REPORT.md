# D1-132 FORKTEST : prix des fausses corrections sur le chemin des 70 %

Sur 1 826 clôtures cibles 2017–21, les challengers gelés d'[UNION](../20261207_s3r_d1_union/REPORT.md) sont en désaccord avec TWIN sur 866 jours : **413 erreurs de TWIN** potentiellement corrigeables, contre **453 bonnes réponses** que l'arbitre pourrait rendre fausses. La masse équilibrée est respectivement 22,48 % et 24,87 %. Hors désaccord, TWIN est conservé.

| Erreurs repérées | Bonnes réponses préservées | BA attendue | Simulations ≥70 % |
|---:|---:|---:|---:|
| 70 % | 70 % | 62,79 % | 0 % |
| 80 % | 80 % | 67,53 % | 0 % |
| 85 % | 85 % | 69,89 % | 43,65 % |
| 90 % | 90 % | 72,26 % | 100 % |

Pour viser 70 % **en moyenne sur cette cohorte**, il faudrait par exemple repérer 79,93 % des erreurs dans les désaccords tout en conservant 90 % des bonnes réponses. À 80 % de bonnes réponses préservées, il faudrait repérer 91,00 % des erreurs ; à 70 %, même identifier toutes les erreurs ne suffit pas. Le cas parfait reproduit le plafond de 77,00 % d'UNION. La formule part de TWIN (54,52 %) et ajoute les erreurs corrigées, puis soustrait les bonnes réponses dégradées, chaque cas pondéré pour équilibrer hausse et baisse.

**Ces chiffres ne sont pas des prévisions.** Le diagnostic connaît les bonnes réponses pour fabriquer le capteur et n'en a testé aucun de réel. Les 2 000 simulations varient seulement le capteur artificiel, pas le marché, et 100 % sur cette simulation ne garantit pas de résultat futur. Leur intérêt est de poser un critère de sélection plus exigeant qu'un simple accord ou vote.

[Protocole avant score](../../../research/s3r_d1/PROTOCOL_132_FORKTEST.md) · [Code](../../../research/s3r_d1/forktest_d1_132.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, réserves 2022–26 intactes. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.forktest_d1_132 --out daily132`.