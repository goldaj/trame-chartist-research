# WORLD · Tokyo USD/JPY : l’heure du repère change la cible, pas la conclusion

L'[API Banque du Japon](https://www.stat-search.boj.or.jp/info/api_manual_en.pdf) livre **2 937 séances appariées** de 2010 à 2021 (1 446 lignes calendaires nulles par série, sans les remplacer). Les [points milieux indicatifs](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/index.htm) FXERD01 et FXERD04 mesurent USD/JPY à 09:00 et 17:00 JST, soit 00:00 et 08:00 UTC. On n'assimile pas ces heures de cotation à l'heure historique de réception de l'archive.

| Cible (674 séances test 2019–21) | Retours simples | Boucle stricte | Dernière séance 09→17 connue | Même contexte plus ancien |
|---|---:|---:|---:|---:|
| Clôture de mesure 09→09 | 52,131 % | 52,281 % | 52,306 % | 50,829 % |
| Clôture de mesure 17→17 | 48,570 % | 49,720 % | 48,561 % | 49,922 % |

Le train contient 2 109 cas. Sur 2021 seul (233 cas), la boucle stricte du soir fait 53,100 % contre 52,363 %, IC95 mensuel [−1,830 ; +3,200] : aucune amélioration confirmée. Au matin le test ne consulte jamais le repère du soir du même jour ; le code vérifie cette antériorité. Le matériau peut servir à une comparaison régionale si l'on qualifie sa disponibilité historique avant un raccord BTC par heure. Ici, on prévoit uniquement la prochaine mesure du même taux indicatif : pas de score de marché exécutable, pas de réserve ni de cours redistribué.
