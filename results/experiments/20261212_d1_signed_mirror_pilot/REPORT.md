# J+1 — Le retour miroir couvre les jours, mais reste sous TWIN

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). 1 826 clôtures cibles BTC/USD Bitstamp 2017–21. TWIN et seuil reconstruits, mêmes cinq plis annuels. Sur 1 826 jours, **54** restent sans segment miroir fermé, contre 22 pour le retour sans symétrie. Toutes ces dates sont incluses et les segments ouverts sont encodés, sans connaître leur durée future.

| Ajout à TWIN | BA | Δ BA vs TWIN (IC95 % par mois) | Brier | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| Aucun | 54,521 % | — | 0,247736 | — |
| Retour miroir | 53,682 % | −0,839 [−1,573 ; −0,098] | 0,247731 | 27 / 42 |
| Retour simple | 53,563 % | −0,958 [−1,672 ; −0,271] | 0,247683 | 15 / 33 |
| Fenêtres fixes de quatre heures | 53,283 % | −1,237 [−2,660 ; +0,062] | 0,247624 | 74 / 96 |
| Miroir tourné de six heures | 53,241 % | −1,280 [−2,388 ; −0,125] | 0,247652 | 61 / 83 |

Le miroir ne bat pas le retour simple, le découpage fixe ou le miroir tourné de manière établie (IC appariés recouvrant zéro). Le taux sans fermeture **2,96 %** est bien moindre ici que dans la [fixture de huit signes](../20261212_gram_signed_mirror_stop/REPORT.md), ce qui n'est pas une réplication (mots de vingt-quatre signes et autre distribution). Couverture élevée ne se traduit pas en gain ; on ne retient pas le candidat ni n'optimise le seuil sur le même lot.

Rejouer en enregistrant le [module TWIN](https://github.com/goldaj/trame-chartist-research/blob/main/results/experiments/20261212_valid_twin_reference_replay/check.py) en `twin_input.py`, commande `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py` depuis la racine des entrées gelées. Empreinte de la série, dates UTC, référence, état ouvert et exemple miroir contrôlés. Aucun prix, cas individuel ni accès à la réserve.