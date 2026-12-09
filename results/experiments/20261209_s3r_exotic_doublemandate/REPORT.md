# H1-857 · DOUBLEMANDATE

Dès que les deux majorités prix/participation sont mathématiquement irrévocables et de signes opposés, le token ferme. Cela arrive dans **19 110 fenêtres minute sur 43 800 (43,6 %)**, exactement celles où les deux majorités diffèrent à la dernière minute. La preuve tient à la borne d'un vote par barre restante. Le token ferme à **28 min** en médiane, plutôt que 30.

| Même MONITOR | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| M1, désaccord irrévocable | 19 110 | **55,639 %** |
| M1, attendre la fin avec les deux mêmes votes | 19 110 | 55,628 % |
| M1, premier désaccord provisoire | 40 276 | 55,622 % |
| M5, désaccord irrévocable | 12 814 | 55,705 % |
| CUT | — | 55,714 % |

Anticiper l’émission gagne **+0,011 point** face à la fin de fenêtre à couverture exactement identique (IC 95 % mois [−0,009 ; +0,032]), mais le candidat ne bat pas CUT (−0,075 point, IC [−0,173 ; +0,025], 420 choix changés). Ne pas confondre preuve du prochain symbole sur les votes restants et preuve de prévision du prix. Calibration 2013–16 : 14 094 fermetures TRAIN contre 7 156 en 2015–16 (55,611 % nominal pour ce dernier).

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/doublemandate_h1_857.py). Fixtures : toutes paires de mots à quatre votes pour les fermetures finales et exemples de suffixes modifiés. Deux relectures identiques des métriques et sorties privées. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/doublemandate_h1_857.py local_doublemandate
```
