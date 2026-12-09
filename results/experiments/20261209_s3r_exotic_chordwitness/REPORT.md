# H1-832 · CHORDWITNESS — la coupe stricte est impossible par construction

La règle cherchait à fermer quand la clôture intérieure la plus éloignée d’une corde change de côté, tout en restant la plus éloignée. **Cela ne peut pas arriver sur deux préfixes adjacents.** Si la pente change de δ, un ancien point à l’indice i qui change de côté finit à moins de i|δ| de la nouvelle corde. L’ancienne dernière clôture, désormais point intérieur à l’indice j>i, se retrouve à j|δ|. Elle est donc plus éloignée que l’ancien témoin. [Lemme enregistré avant lecture des cours](LEMMA.md).

| Même MONITOR, 43 800 origines | Heures avec coupe | Direction H+1 équilibrée, TRAIN long |
|---|---:|---:|
| CUT | — | 55,714 % |
| Même témoin strict, 1 min ou 5 min | 0 | 55,714 %, par repli exact |
| Témoin voisin (moins d’un pas ou un pas) | 17 357 | 55,694 % |
| Changement de côté sans identité imposée | 39 676 | 55,688 % |

Le test synthétique de 4 096 trajectoires et les données de TRAIN/MONITOR n’ont trouvé aucune coupe stricte. L’égalité avec CUT n’est donc pas une performance de la grammaire. Les témoins valides n’améliorent pas nominalement CUT. Une future variante pourrait comparer deux cordes dont l’ancienne extrémité n’est pas admise comme témoin, mais ce serait une règle différente. L’audit n’ajoute pas le bras strict au registre des grammaires testées.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/chordwitness_h1_832.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/chordwitness_h1_832.py exotic832/a`. Pas d'ordre, réserve fermée.
