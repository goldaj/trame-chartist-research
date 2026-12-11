# Tranches Bitcoin déployées : contrôle du token monde

Le [script chargé par le producteur](https://jochen-hoenicke.de/queue/mempool.js?v=2.0.23) décrit **58 tranches** pour `/queue/2/`, contre 49 pour la source distincte dite par défaut. Il interprète les trois tableaux comme nombre, taille (convertie en millions de vbytes), frais (satoshis convertis en BTC). Les courbes empilent des tranches distinctes : sommer la taille à partir de l’indice 28 ou 33 reconstitue la part affichée à 40 ou 100 sat/vB, avec cette interface.

| Fenêtre | Part taille ≥40 | Part taille ≥100 |
|---|---:|---:|
| 2017 | 23,9165 % à 24,2102 % | 10,4612 % à 10,8071 % |
| 2021 | 0,0050 % à 0,0266 % | 0,0019 % à 0,0135 % |

Cette mesure est celle de **l’interface actuelle sur deux réponses historiques**, pas une preuve que les règles du nœud ou du calcul par groupe de transactions n’ont jamais changé. Un seuil fixe peut presque s’éteindre selon le régime : conserver taille totale, âge, disponibilité, et comparer une définition adaptée à la distribution de TRAIN à côté de la tranche fixe. Ne pas fusionner le nœud par défaut. Deux analyses identiques ; aucun score BTC.
