# D1-602 IDENTITYSTOP — revenir à l’identité pour fermer une phrase

[Protocole](PROTOCOL.md) gelé avant l'essai (f8a727482efe93632f9e44aa5a6bf384152312fc). Une H1 émet une opération atomique sur les quatre points d’un cycle : rotation à partir de la somme des signes du corps et des mèches, réflexion si la mèche nette est non nulle. L’opération composée revient ou non à l’identité ; dans le premier cas, après au moins deux heures, le fragment se ferme. C’est une règle de coupe, non un simple état final comme H1-142. Les informations d’âge et d’orientation du suffixe ouvert sont gardées. Les contrôles imposent des frontières de 4 H1 (dernier bloc toujours ouvert), rendent les opérations commutatives, ou tournent l’entrée passée de huit positions. Mêmes marges, source et seuil.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| base | 54,521 % | 0,247736 | 0 / 0 |
| commutative | 52,970 % | 0,248916 | 87 / 115 |
| cross | 53,766 % | 0,247934 | 158 / 172 |
| fixed | 52,758 % | 0,248165 | 141 / 172 |
| margins | 53,597 % | 0,247772 | 71 / 87 |
| rotation | 51,750 % | 0,248415 | 111 / 159 |

**Pas de gain établi.** 53,766 % contre 54,521 % TWIN (−0,754 point, IC 95 % apparié par mois [−2,767 ; +1,143] points). Le candidat bat nominalement le contrôle commutatif (+0,797 point) et la rotation (+2,017 points), mais les intervalles comprennent zéro et les marges seules sont proches. Le contrôle commutatif change 1 329 signatures et 296 décisions par rapport au candidat à partir des mêmes barres ; l’ordre agit, il ne prouve pas une capacité de prédiction additionnelle. 1 826 jours sur la cible commune, 1 706 ajustables, repli TWIN ailleurs.

Collision synthétique du même histogramme de couples, deux signatures. Prolongement sans changement des fermetures déjà émises dans un scan et mutation du futur hors fenêtre sans changement de tokens. Le scan local ne prétend pas constituer un journal entre deux fenêtres. Source Bitstamp H1 et référence épinglées dans [les métriques](metrics.json), Ridge résiduel mensuel, 20 jours d’embargo et 90 apprentissages minimum. Deux replays exacts (métriques et prédictions privées), 2,41 s total sur un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/identitystop_d1.py daily602/a
```

Aucun prix ou prévision individuelle publiée ; réserve 2022–26 intacte, aucun marché.
