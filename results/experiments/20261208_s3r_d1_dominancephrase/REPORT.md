# D1-600 DOMINANCEPHRASE — les corps plus forts ferment les plus faibles

[Protocole](PROTOCOL.md) gelé avant lecture du BTC (836cd6ee80be23f4a21fe61cda46c03711bdd93c). Sur les 16 dernières H1 admissibles à l’origine moins 2 h, les coupures de ratio corps/mèche sont 0,15, 0,40 et 0,70 ; elles ne sont pas apprises. Chaque corps clôt les corps strictement plus faibles qui sont au sommet de la pile. L’égalité ne clôt rien. Les deux chaînes synthétiques `1 −2 3 3 0 −1` et `3 3 −2 1 0 −1` ont le même histogramme, mais produisent des signatures différentes. Les tests de prolongement laissent intacts les événements déjà clos ; le test de mutation ne touche pas les entrées passées. Le parseur est local à la fenêtre et n'est pas présenté comme un journal continu entre fenêtres.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| base | 54,521 % | 0,247736 | 0 / 0 |
| cross | 53,326 % | 0,247604 | 138 / 160 |
| fixed | 53,173 % | 0,247653 | 133 / 158 |
| margins | 53,554 % | 0,247625 | 137 / 155 |
| rotation | 53,385 % | 0,247648 | 140 / 160 |

1 826 jours alignés, 1 706 ajustables, repli sur TWIN sinon. La rotation et la remise à zéro fixe changent respectivement 1 711 et 1 780 signatures ; le modèle à pile change 64 et 49 décisions face à ces témoins. Malgré cette différence de structure, **aucun gain** : −1,195 point vs TWIN, IC 95 % apparié par mois [−2,771 ; +0,363] points ; la rotation du passé et les marges seules dépassent le candidat nominalement. Son Brier est plus bas d’environ 0,000132, différence descriptive sans preuve propre. Les trois contrôles partagent les mêmes marges et origines. [Métriques et empreintes](metrics.json).

Source Bitstamp BTC/USD H1 épinglée, ajustement Ridge résiduel existant, mois chronologiques, 20 jours d’embargo et 90 apprentissages minimum. Deux replays exacts (métriques et archives privées), 1,32 s total avec un thread BLAS. Commande depuis la racine :

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/dominancephrase_d1.py daily600/a
```

Pas de réserve 2022–26, pas de prix ou prédiction individuelle publiés, pas de conclusion de marché.
