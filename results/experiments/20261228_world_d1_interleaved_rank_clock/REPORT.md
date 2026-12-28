# Enchevêtrement des horloges de rang multi-actifs J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/71af8fbfa2490d0c449e291991c8ee58da8ac3ab/results/experiments/20261228_world_d1_interleaved_rank_clock/PROTOCOL.md). 64 évaluations, 10 657 fixtures/231 192 tests de préfixes (même parseur que H1). 16 archives natives BTC/ETH/XRP/LTC, 346/711 TRAIN et365/731 DEV. Chaque pair émet indépendamment, le token monde combine le dernier mot disponible et l'âge du fragment ouvert. Aucun flush rétroactif. Fraîcheur signifie âge≤1, pas latence de réception. Invariance à l'ordre de combinaison des pairs vérifiée.

| Actif | DEV | LAST | COUNT | DYN20 | DYN10 | FIX8 | AGE | FRESH | LAG-FRESH |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 49,992 | 48,165 | 52,236 | 51,555 | 51,122 | 51,255 |
| ETH | 2019 | 56,510 | 53,396 | 49,378 | 49,369 | 49,124 | 54,228 | 53,786 | 54,049 |
| XRP | 2019 | 58,100 | 56,689 | 55,724 | 52,813 | 57,971 | 56,041 | 56,357 | 52,760 |
| LTC | 2019 | 53,709 | 53,724 | 53,694 | 53,754 | 53,784 | 52,050 | 54,257 | 51,824 |
| BTC | 2020–21 | 57,362 | 59,011 | 50,244 | 53,109 | 51,062 | 54,672 | 53,090 | 56,225 |
| ETH | 2020–21 | 55,271 | 55,506 | 52,784 | 54,042 | 55,340 | 52,011 | 53,268 | 49,317 |
| XRP | 2020–21 | 56,684 | 57,029 | 54,774 | 56,170 | 55,028 | 54,186 | 56,280 | 53,995 |
| LTC | 2020–21 | 53,245 | 51,533 | 49,209 | 51,019 | 53,320 | 47,992 | 50,995 | 51,944 |

BA en %. Pour BTC récent, les trois pairs émettent 292/278/273 mots sous DYN20/DYN10/FIX8, dont65/23/0 fermetures par seuil. Comptes de cofermetures DYN20 : 498 jours sans fermeture,175 une,57 deux,1 trois. Nombre de pairs frais sur chaque jour : 299 sans pair frais,292 un,128 deux,12 trois. FRESH diffère du vote complet sur589/731 jours, du retard336/731 ; DYN20 diffère de FIX8 sur418/731. Les horloges sont donc réellement asynchrones. 

FRESH BTC53,090 % contre COUNT59,011, 83R/119H, −36 nettes, borne−9,378 pp ; DYN20 50,244 %, AGE54,672, LAG-FRESH56,225. Le contrôle retardé est meilleur que la fraîcheur supposée, sans gain contre COUNT. Aucun des 8 couples actif/fenêtre n'établit une avance de l'horloge dynamique ; cas LTC FIX8 récent53,320 proche LAST53,245 et borne négative vsCOUNT. L'assemblage de plusieurs grammaires produit de nouveaux tokens de contexte mais ne présente pas de gain directionnel. 

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. 16 SHA, Python/NumPy un thread CPU. Pas de nouvelles données, ni prix/poids par cas publiés, recherche non commerciale. Première réception réseau pas attestée, clôtures UTC conventionnelles. TWIN gelé non apparié, réserve fermée, aucune promotion.
