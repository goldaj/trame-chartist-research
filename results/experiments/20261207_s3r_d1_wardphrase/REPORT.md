# D1-356 · WARDPHRASE : nouvelle frontière, nouveau recul en direction

La phrase est construite après la fermeture d’une fenêtre de 16 heures, sans publier un découpage anticipé. La fusion des blocs les plus semblables place la frontière ailleurs qu’à mi-fenêtre dans 1 556 des 1 706 jours ajustés (91,2 %). Elle n’améliore pas la prévision J+1.

| Bras | Direction équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Fusion adjacente | 52,436 % | 0,247656 |
| Frontière fixe au milieu | 52,978 % | 0,247870 |
| Même frontière, retours permutés | 52,918 % | 0,247868 |
| Marges seules | 53,190 % | 0,247824 |

Sur 1 826 décisions, −2,085 points à TWIN (IC descriptif apparié par mois [−3,581 ; −0,534]), −0,542 point à la coupe fixe (IC [−1,758 ; +0,695]). Le Brier est nominalement meilleur que TWIN, mais pour l’objectif de direction cette amélioration ne suffit pas. Le mécanisme ne doit pas être optimisé de nouveau sur les mêmes plis.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/wardphrase_d1.py), [agrégats](metrics.json). Deux répliques identiques octet pour octet ; changement de régime synthétique, invariance d’échelle et causalité de la source testés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/wardphrase_d1.py daily356/a`. Entrées épinglées ; aucune sortie individuelle publiée, réserve fermée.
