# Analogues J+1 : la ressemblance locale ne se transporte pas
[Protocole gelé](PROTOCOL.md), [code](run.py), [agrégats et hashes d'entrée](metrics.json). 720 TRAIN, 731 exploratoires, étiquettes Bitstamp BTC/USD exactes ; calendrier apparié au test arbre (ETH/XRP fixent uniquement l'éligibilité, pas les entrées). Aucun accès 2022–26.

| Modèle | Exactitude équilibrée | Réparées / dégradées vs TWIN |
|---|---:|---:|
| TWIN | 56,32 % | — |
| Logistique | 54,65 % | 91 / 107 |
| 41 analogues | 47,47 % | 165 / 227 |
| Analogues, champs retardés de sept jours | 53,59 % | 158 / 177 |

Écart analogues/TWIN −8,84 points, borne inférieure appariée −12,79 points. Témoin retardé meilleur de 6,11 points que les champs frais. Ce test n'apporte pas de soutien à la règle de voisinage retenue ; il ne teste pas toutes les distances ou tous les choix de voisinage. NO-GO, sans retoucher k sur ce lot.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2017_19 TWIN.npz BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21`. Les dossiers contiennent les JSON Bitstamp annuels natifs (millésimes dans [les métriques](metrics.json)); TWIN est le checkpoint gelé privé. Deux sorties identiques (SHA-256 : `4ade5383a2fc245a9d4333d1de16bb4c6faf1600e6b3bfc3367d6108ba17e631`).