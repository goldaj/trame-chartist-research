# H+1 — Le déphasage ETH/BTC ne bat pas le modèle BTC

| Direction équilibrée BTC | 2020, 8 760 h | 2021, 8 760 h |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Co-mouvement simultané seul | 56,163 % | 53,289 % |
| Ajout du lien retardé d’une heure | 55,912 % | 53,380 % |
| Témoin circulaire | 56,057 % | 52,956 % |

Le lien retardé n’améliore pas CUT et dégrade le Brier les deux années face à CUT, au co-mouvement seul et au témoin. Le témoin recode 4 331 et 4 366 heures ; tailles observées 32/32 puis 33/31, différences documentées. En 2021, le petit gain descriptif de direction face au co-mouvement (+0,092 point) ne se reproduit pas en 2020 et tombe sous le benchmark.

Disponibilité 8 629/8 659 heures. Pas d’historique ETH dans la fenêtre TRAIN antérieure de ce test, donc **aucun ajustement initial de ce correcteur multi-source**, repli CUT jusqu’à la première réponse disponible à l’origine et apprentissage glissant seulement ensuite. Ce n’est pas une comparaison entre deux modèles entraînés sur le même long historique ; les trois correcteurs utilisent toutefois exactement le même support et calendrier. Le ratio ETH/BTC inclut BTC par construction. Rejeu `PYTHONPATH=. python check.py parent.py loader.py`, parents H1 épinglés et manifest ETHPHASE vérifiés. Aucune réserve ni prix de cas.
