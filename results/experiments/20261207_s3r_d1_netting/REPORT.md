# D1-203 — NETTING : les flux opposés neutralisent presque le décodeur

Dans la journée déjà connue, deux blocs de même pression nette peuvent contenir des volumes initiateurs très différents. NETTING pondère la pression par la part des mouvements de flux qui s'annulent, par blocs de six heures. Entrées Binance spot BTC/USDT finissant au plus tard une heure avant l'origine ; aucune conversion de prix, cible Bitstamp BTC/USD.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| NETTING | 54,4697 % | 0,247734 | 1 |
| Pression seule | 54,6814 % | 0,247651 | 22 |
| Dissipation seule | 53,8512 % | 0,247802 | 105 |

1 826 clôtures 2017–21 ; 1 562 admissibles, 1 430 ajustées et 48 mois utilisables. La seule décision changée par le candidat est perdante ; écart −0,051 point, IC95 % apparié [−0,156 ; 0] point. Le témoin minimal a un écart brut +0,161 point : **non confirmé**, observé comme contrôle, pas comme nouveau modèle. Il reste sur le même lot historique. Le résultat ne mesure pas les quantités affichées dans le carnet.

Fixtures mêmes nets et dissipation différente, échelle, dernière heure exclue, trou, labels ; deux reproductions identiques, archives XV02 vérifiées. Protocole `c43673074d7beba49c2a455331bd93b4061032d1`. Code `research/s3r_d1/netting_d1_203.py` ; `python -m research.s3r_d1.netting_d1_203 --out daily203`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
