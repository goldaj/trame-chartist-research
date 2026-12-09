# D1-742 · DIALECTCARRY — le jour précédent choisit le type de frontière

Avant d’ouvrir la fenêtre, le désaccord ou l’accord entre le bilan net de la veille et sa majorité de signes détermine si l’on cherchera un accord ou un désaccord aujourd’hui. Dans le préfixe courant, on compare un vote égal par heure à un vote pondéré par le trajet minute. Il faut deux constats consécutifs de la relation choisie. Le routeur sélectionne le mode « accord » dans **34,94 %** des jours. Il diffère du routeur basé sur J−7 dans **43,98 %** des dates. Le candidat ferme dans **754 jours sur 1 826 (41,29 %)**, après 8,16 h en moyenne.

| Même MONITOR, TRAIN long | Direction J+1 équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Choix par la veille, résolution minute | 54,351 % |
| Toujours demander un accord | 53,241 % |
| Toujours demander un désaccord | 54,512 % |
| Choix fondé sur J−7 | 53,469 % |
| Choix par la veille, amplitude H1 native | 53,902 % |

Le contraste principal temporel, veille contre J−7, vaut **+0,882 point** (IC mensuel [−0,316 ; +2,118]) et TWIN reste **+0,170 point** au-dessus du bras principal. Un peu plus de données ne change pas la conclusion : 54,351 % en TRAIN long contre 54,241 % en court (IC de l’écart [−0,744 ; +1,051]). Il s’agit d’un changement réel de frontière dicté par le passé, mais pas d’une amélioration établie sur les modes fixes ou TWIN. Aucun ajustement quand la clause reste ouverte.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/dialectcarry_d1_742.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/dialectcarry_d1_742.py d1_742/a`. Or prévu sur support apparié, réserve fermée, aucun ordre.
