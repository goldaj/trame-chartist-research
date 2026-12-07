# D1-124 RESTNOTE : la reprise après un silence n'aide pas la direction

**53,91 %** de BA pour la reprise après la mesure la plus calme, contre **54,52 %** pour TWIN (−0,61 point ; intervalle apparié [−1,76 ; +0,40] point). Après la mesure la plus agitée, le témoin donne 54,12 % ; à heure fixe il donne 53,55 %. Brier du candidat 0,247994 contre 0,247736 pour TWIN. Aucun avantage établi.

Sur 1 826 clôtures cibles 2017–21, 1 706 sont ajustables. 149 décisions changent, au plus 8,20 points de différence pondérée si l'on garde exactement ce mécanisme d'activation. Le candidat ne bat TWIN que 20 des 56 mois ajustables. Cette mesure du « silence » est propre aux prix et à la définition de six heures ; elle ne teste pas les pauses de volume ni le rythme irrégulier entre événements.

[Protocole avant score](../../../research/s3r_d1/PROTOCOL_124_RESTNOTE.md) · [Code](../../../research/s3r_d1/restnote.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, fixtures causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.restnote --out daily124`. Réserves 2022–26 intactes.