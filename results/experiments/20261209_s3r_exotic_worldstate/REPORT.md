# H1-904 · WORLDSTATE

Premier token monde à deux puis trois blocs : BTC/USD Bitstamp, ETH/BTC Binance, PAXG/USDT Binance. Chaque marché ferme son propre fragment au premier retournement strict de signe. Le token commun garde ces fragments, les directions et les âges, puis cinq relations par paire : signes alignés ou opposés, cofermeture, ordre et écart d’âge, produit des efficacités. On sait relire les blocs sans les relations. Les bougies non disponibles ne sont jamais remplies. Quatre heures PAXG de volume nul et cinq lignes invalides sont exclues par le chargeur épinglé du projet.

### Direction du BTC à H+1

Scores sur les **8 642 mêmes heures de 2021**. Le modèle sans or peut apprendre sur 8 578 heures de 2020, contre 2 770 pour les modèles sur support avec or. Les comparaisons d’ajout de l’or doivent rester dans la colonne de droite, à taille d’entraînement identique.

| Bras | TRAIN BTC–ETH/BTC | TRAIN sur support PAXG |
|---|---:|---:|
| CUT gelé, ces mêmes heures | 53,666 % | 53,666 % |
| Bloc BTC seul | 53,561 % | 53,441 % |
| BTC + ETH/BTC, sans relations | 53,469 % | 53,473 % |
| BTC + ETH/BTC avec relations | 53,491 % | 53,310 % |
| BTC + ETH/BTC avec relations retardées | 53,424 % | 53,105 % |
| Trois actifs sans relations | — | 53,510 % |
| Trois actifs avec relations simultanées | — | 53,239 % |
| Trois actifs avec relations retardées | — | 53,325 % |
| Horloge et masques seuls | 53,305 % | 53,224 % |

Deux actifs avec relations vs CUT : **−0,175 point**, IC95 % par mois **[−0,428 ; +0,078]**. Trois actifs avec relations vs trois sans : **−0,271 point [−0,813 ; +0,361]**. Pas de gain établi. Les 55,714 % CUT sur la cohorte historique 2017–21 ne sont pas directement comparables aux 53,666 % de CUT sur les mêmes heures de 2021. Garder ETH/BTC (dénominateur commun) et PAXG/USDT (proxy) séparés d’actifs indépendants.

### Peut-on mieux prévoir le token suivant ?

Ici seul le **prochain signe de chaque bloc** est évalué, pas l'intégralité du token. Sur 8 627 transitions de 2021, les deux derniers signes donnent **1,005 bit** pour le BTC contre **1,003** avec son signe seul (moins est mieux) ; ETH/BTC : **1,025** contre **1,024**. Le tuple à trois blocs réduit marginalement la perte PAXG (**1,289** contre **1,291** avec sa propre histoire), sans effet positif pour BTC. Aucune conclusion de transfert hors de ce petit panel.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/worldstate_h1_904.py) · [Métriques et empreintes](metrics.json). Deux répliques concordantes. Pas de macro, actions, on-chain ou or spot dans ce pilote ; poursuivre ces branches avec leurs horloges vérifiées. Cibles de réserve 2022–26 fermées. Rejouer depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/worldstate_h1_904.py /tmp/trame-worldstate
```
