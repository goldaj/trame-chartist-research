# D1-801 · NINTHHOLE

**La case absente forme un token observable, pas un gain de direction établi.** Dans la grille 3×3 des corps et mèches normalisés, le fragment se ferme après avoir visité huit cases, sur une revisite du symétrique de la case manquante. Combler cette case annule l’opportunité, et un trou central n’a pas de symétrique admissible.

| Variante | Jours d’émission | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| Symétrique M1 | 664 | pas de fit, 24 fermetures TRAIN | 53,936 % |
| Symétrique M5 | 67 | pas de fit (8) | pas de fit (11) |
| Revisite quelconque M1 | 1 487 | 51,912 % | 52,971 % |
| Première visite de la huitième case M1 | 1 572 | 52,098 % | 53,760 % |
| TWIN gelé | repli, 1 826 jours | 54,521 % | 54,521 % |

La règle M1 ferme 36,4 % des jours ; 43,8 min en moyenne chez les fermetures, contre 78,0 min en M5. Seul le M1 long franchit la borne TRAIN préspécifiée pour la règle symétrique (51 fermetures). Dix-neuf jours ferment aux deux résolutions : pas de score M1/M5 à support commun. Le candidat M1 long change 246 décisions et perd 0,584 point contre TWIN (IC 95 % par mois [−2,172 ; +1,128]), malgré un Brier légèrement meilleur (0,247509 vs 0,247736). Sur ses fermetures : 52,685 % contre 54,450 %. Les bras sans fit répliquent TWIN par construction et ne sont pas un score appris. Davantage d’historique a permis l’ajustement, pas une amélioration démontrée.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/ninthhole_d1_801.py) · [Métriques et empreintes](metrics.json). Fixtures de miroir, vrai comblement et suffixe ; deux répliques identiques à l’octet, prédictions individuelles privées. Réserve 2022–26 fermée. Depuis la racine avec le manifeste et les entrées épinglées :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/ninthhole_d1_801.py /tmp/trame-ninthhole
```
