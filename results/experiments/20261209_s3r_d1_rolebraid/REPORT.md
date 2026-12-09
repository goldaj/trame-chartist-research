# D1-759 · ROLEBRAID

**Les mots échangent leurs rôles sans gain établi.** Dans chaque heure, un terminal note l’ordre des extrema de clôtures et l'autre la demi-heure de plus grand trajet. Le mot ferme lorsque les deux signatures des heures qui suivent correspondent exactement aux deux précédentes, chacune dans le rôle de l’autre. La fixture montre un échange mutuel à quatre heures, et un échange partiel qui ne suffit pas. Une heure nouvelle ne redéfinit pas les tokens fermés.

Sur **1 826 jours** 2017–21 : **1 058 fermetures à la minute (57,94 %)** à 11,96 h de moyenne, contre **1 047** à cinq minutes. Dire « fois où une moitié du croisement existe » ferme sur beaucoup plus de jours. TRAIN court **705 jours**, long **1 433 jours**, avant embargo et sans changement d'origine de prévision.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Échange réciproque minute | 1058 | 52,920 % | 53,843 % |
| Échange réciproque 5 minutes | 1047 | 54,546 % | 54,732 % |
| Échange dans un seul sens | 1776 | 53,166 % | 53,055 % |
| Répétition sans échange | 1036 | 51,623 % | 53,343 % |

Le modèle principal change **123 décisions** et cède **0,678 point** à TWIN (IC apparié mensuel [−1,872 ; +0,462]). Le contrôle 5 minutes change **50 décisions** et affiche un gain brut de **+0,212 point** vs TWIN, mais l’IC descriptif [−0,563 ; +0,898] traverse zéro ; ce n’est pas une percée. Contraste secondaire refait sur la même archive privée avec `wickchoir.summary(t,y,prior,{"cross":coarse_long,"base":base})`. Les jours ouverts conservent TWIN et le témoin 5 minutes ne change pas la cible. Aucun ordre, aucun prix ou résultat individuel publié, réserve 2022–26 fermée.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/rolebraid_d1_759.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/rolebraid_d1_759.py <sortie>`.
