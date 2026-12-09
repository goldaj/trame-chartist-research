# D1-758 · SYNCREPRISE

**Répéter le mouvement en déplaçant l’accent de volume ne gagne pas sur TWIN.** Deux motifs de quatre heures ont les mêmes signes, mais l’heure la plus concentrée en volume dans ses quinze dernières minutes n’occupe pas la même place. Le mot ferme au premier constat, sans réécriture après un nouveau mouvement. Une fixture fait passer l’accent de la première à la troisième heure, et montre qu’un accent inchangé ne ferme pas la variante stricte.

Sur **1 826 jours**, 2017–21 : **712 jours fermés (38,99 %)**, après 15,28 h en moyenne. Répéter uniquement les signes clôt plus souvent (865 jours). TRAIN : 705 jours courts en 2015–16, 1 433 longs en 2013–16 avant embargo.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Accent sur le dernier quart d’heure | 712 | 53,665 % | 53,318 % |
| Accent sur le premier quart d’heure | 715 | 54,275 % | 54,250 % |
| Accent par volume horaire total | 724 | 53,071 % | 53,970 % |
| Motif répété sans exigence d’accent déplacé | 865 | 52,648 % | 53,546 % |

Le principal change **125 décisions** et cède **1,203 point** (IC mensuel apparié [−2,495 ; +0,067]). Le contrôle par volume des quinze premières minutes fait nominalement mieux avec une couverture de fermeture proche, mais l’écart entre les deux reste incertain. Les fragments ouverts conservent TWIN. Aucun prix ou résultat individuel publié, aucun ordre, réserve 2022–26 fermée ; or non testé.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/syncreprise_d1_758.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/syncreprise_d1_758.py <sortie>`.
