# D1-774 · NESTEDDEBT

**Aucune fermeture candidate en 1 826 jours**, à la minute comme à cinq minutes. Le témoin à intervalles croisés n'émet pas non plus. Le résultat de direction est exactement celui de TWIN (54,521 %, zéro changement) : **ce n’est pas une estimation de la qualité prédictive du mécanisme**, la prévision n’a jamais été modifiée.

L’ordre strict impose que la voix d’activité reste exactement à zéro lorsqu'ouvre la voix prix. Si les deux émettent un vote non nul dans la première barre, leurs premiers épisodes commencent simultanément, ce qui exclut l’événement. C'est une contrainte du protocole, pas un indice de prévision. L’ordre inverse donne 714 fermetures (39,1 %) et 53,936 % pour TRAIN long, contre 54,521 % pour TWIN (81 décisions changées). Le témoin inverse à TRAIN court donne 54,546 % nominal, non concluant. Ne pas assouplir rétroactivement les égalités ; une nouvelle clause devrait définir l'ordre au premier **franchissement de seuil**, ou accepter la simultanéité explicitement, dans un autre protocole.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/nesteddebt_d1_774.py). Deux sorties identiques (agrégats et prédictions privées). La fixture positive fonctionne, mais le mécanisme primaire de fermeture ne s’est pas matérialisé sur le corpus. Pas d'ajout au registre des grammaires ayant émis. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/nesteddebt_d1_774.py local_nesteddebt
```
