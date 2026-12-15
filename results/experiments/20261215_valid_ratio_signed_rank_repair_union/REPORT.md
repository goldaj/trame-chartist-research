# BTC J+1 : le ratio ETH/BTC diversifie les corrections, sans battre les témoins

On compare des sorties réelles, gelées avant le rejeu, sur **549 jours exactement communs** (184 au S2 2020, 365 en 2021). L’oracle peut choisir une sortie différente chaque jour **en connaissant les réponses**. Il mesure seulement ce qui resterait possible si l’on apprenait à sélectionner les jours concernés.

| Menu cumulatif | Oracle S2 2020 | Oracle 2021 | Oracle 549 j | Corrections possibles en plus du menu de base |
|---|---:|---:|---:|---:|
| TWIN + rang signé à cinq symboles | 63,393 % | 62,531 % | 62,969 % | 0 |
| Même base + ratio ETH/BTC avec passage de relais | 77,877 % | 66,609 % | 70,586 % | 43 |
| Même base + ratio ETH/BTC avancé de 6 h | 76,786 % | 67,960 % | 70,986 % | 45 |
| Même base + témoin BTC/USD | 76,786 % | 68,548 % | **71,452 %** | **47** |
| Base + les trois extensions | 82,242 % | 73,188 % | 76,327 % | 74 |

Sur 2021, l’oracle du menu de base peut perdre neuf décisions correctes au plus avant de tomber sous 60 %. Avec l’ajout ETH/BTC, il peut en perdre **23 pour tout mélange de classes, au plus 24 si le mélange contient les erreurs les moins coûteuses**. Le témoin BTC/USD de taille égale offre plus de marge (30–31). L’extension naturelle reste complémentaire : **10 jours** sont réparables par elle mais pas par l’union base + témoins (5 par pli). Cela ne lui donne pas la priorité sur le témoin local : seule, elle est sous TWIN et la bonne orientation n'est pas identifiable à l'avance par ce test.

Épingles, cibles, horloges, références et agrégats reproduits ; pas de changement de seuil, pas de fit supplémentaire, ni score causal nouveau ni réserve 2022–26. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <signé/check.py> <signé/metrics.json> <ratio/check.py> <ratio/metrics.json>`.
