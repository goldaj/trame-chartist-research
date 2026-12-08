# D1-605 GAPQUOTATION — motifs de trois heures, contigus ou espacés

[Protocole](PROTOCOL.md) gelé avant l'essai (b5feeed3128e0d4eba6ab9f8b110a0c154448bb0). Une citation est le retour du signe initial après un signe opposé, aux espacements 1, 2 ou 4 heures. La mèche de l'heure centrale peut annoter ce motif, mais le motif n'est compté qu'à la clôture de la dernière lettre. Dans les 16 H1 avant la garde de 2 h, au moins une citation pour chaque espacement apparaît respectivement dans **1 649, 1 547 et 1 325** fenêtres. Les témoins suppriment les espacements non contigus, retardent la mèche d'une heure ou n'utilisent que les marges. La variante non linéaire ajoute 64 projections cosinus aléatoires (graine 20261208), mêmes 14 champs initiaux et standardisation TRAIN seule.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| adjacent | 53,911 % | 0,247796 | 73 / 83 |
| base | 54,521 % | 0,247736 | 0 / 0 |
| cross | 54,114 % | 0,247862 | 78 / 85 |
| lag | 53,995 % | 0,247889 | 78 / 87 |
| margins | 53,597 % | 0,247772 | 71 / 87 |
| nonlinear | 53,267 % | 0,248010 | 111 / 132 |

**Pas de gain.** 54,114 % avec les citations espacées contre 53,911 % adjacent et 54,521 % TWIN. Écart vs TWIN −0,407 point, IC 95 % apparié par mois [−1,667 ; +0,888] points. La non-linéarité tombe à 53,267 % et change 98 décisions face au candidat linéaire ; elle ne permet pas de promouvoir ces tokens. Le décalage modifie les champs dans 1 732 fenêtres mais seulement 26 décisions face au candidat. Fenêtres communes : 1 826, dont 1 706 ajustables, repli TWIN ailleurs.

Deux suites synthétiques de même histogramme donnent des citations différentes ; extensions après fermeture, mutation future hors fenêtre et piège de standardisation vérifiés. Ridge résiduel mensuel sur historiques antérieurs avec embargo de 20 jours, minimum 90 TRAIN, [empreintes et métriques](metrics.json), deux replays privés exacts en 1,57 s total à un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/gapquotation_d1.py daily605/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
