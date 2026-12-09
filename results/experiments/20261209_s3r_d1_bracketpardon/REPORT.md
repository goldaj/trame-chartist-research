# D1-750 · BRACKETPARDON

**La réparation de l’intersection fait mieux que la contradiction seule, mais reste sous TWIN.** Trois heures closes ou plus se contredisent, et retirer une seule heure peut rétablir leur intersection. La règle attend une heure supplémentaire qui raccorde le cœur des autres heures à la queue de l’heure écartée. La fixture montre qu’une heure peut rejoindre les autres sans toucher cette queue. La fermeture est irréversible même si les nouvelles heures la contredisent.

Support commun : **1 826 jours** 2017–21 ; TRAIN court **705 jours** (2015–16), long **1 433 jours** (2013–16). Le raccord strict ferme sur **158 jours (8,65 %)** au bout de 4,41 h en moyenne, contre 340 jours si on n’exige pas la queue et 1 316 si on ferme dès le constat de contradiction unique.

| Lecture | Jours fermés | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Raccord minute | 158 | 54,190 % | 54,309 % |
| Raccord 5 minutes | 119 | 53,826 % | 53,707 % |
| Sans preuve par la queue | 340 | 54,021 % | 53,546 % |
| Contradiction unique immédiate | 1316 | 52,046 % | 51,461 % |

M1 long change **8 décisions** et cède **0,212 point** à TWIN (IC apparié par mois 95 % [−0,477 ; +0,044]). Il fait +2,847 points par rapport à la contradiction immédiate (borne appariée corrigée +0,889), mais les couvertures de fermeture diffèrent beaucoup : les jours non fermés conservent TWIN. Le gain minute sur 5 min est de +0,602 point, dont la borne corrigée reste légèrement négative. Cette étude ne permet pas de conclure à un effet propre de l’attente contre un changement de fréquence des corrections. Or non testé ici. Réserve 2022–26 fermée ; aucun ordre.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/bracketpardon_d1_750.py), [Brier et agrégat](metrics.json). Deux répliques identiques à l’octet, pour l’agrégat comme l’archive privée des prédictions. Commande depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/bracketpardon_d1_750.py <sortie>`.
