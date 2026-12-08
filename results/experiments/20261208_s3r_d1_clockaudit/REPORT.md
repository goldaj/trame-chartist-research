# D1-381 · CLOCKAUDIT : les meilleurs créneaux se retrouvent parfois, mais la pondération change peu

L’audit reproduit exactement les bornes des poids [D1-380](../20261208_s3r_d1_hourskill/REPORT.md). Le créneau le mieux classé sur le passé arrive premier le mois suivant dans 21 mois sur 56 (37,5 %), contre 13 (23,2 %) pour les poids tournés. L’ordre concorde dans 184 comparaisons de créneaux sur 336 (54,8 %), contre 162 (48,2 %) après rotation. Ce sont des comptes descriptifs, pas des observations toutes indépendantes.

La différence de justesse H+1 entre la moyenne pondérée et la moyenne uniforme des quatre scores observés est de +0,0007 point sur les mois, contre −0,0128 pour la rotation. Côté J+1, les poids ne changent que trois décisions par rapport au vote uniforme : une correction et deux erreurs supplémentaires. La meilleure identification de certains créneaux ne se traduit donc pas en gain établi avec la règle testée.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/clockaudit_d1.py), [agrégats](metrics.json). Deux répliques identiques ; `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/clockaudit_d1.py` nécessite les archives D1-380 et les repères inchangés. Aucun modèle réajusté ni sortie individuelle publiée ; réserve fermée.
