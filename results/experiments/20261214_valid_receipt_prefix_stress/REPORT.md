# VALID — trois frontières artificiellement disponibles sous horloge marché

Stress **simulé** de réception sur les bougies Bitstamp 2021, 8 759 heures. À la minute 55, l'horloge de marché seule donne **162** fermetures ; le préfixe complet effectivement reçu dans la simulation en laisse **159**. Utiliser seulement la réception du dernier symbole donne aussi 159 au cutoff choisi : aucune fausse attribution supplémentaire observée à cette marge. Mais sur l'ensemble des événements, **20** préfixes ne sont reçus complètement qu'après le dernier symbole. Ce sont deux questions distinctes.

Un cutoff fixé à la minute 53 protège contre le délai artificiel maximal de deux minutes et ne laisse que **158** événements (un disponible sacrifié). Le replay à la minute 55 confirme exactement l'horloge calculée. Ne pas en déduire qu'un embargo de deux minutes suffirait sur Bitstamp ou Kraken : le délai est injecté, pas mesuré. Ce test n'apporte aucune précision prédictive et n'est pas un ajustement de seuil d'information.

Reproduction : `python valid_receipt_prefix_stress.py` depuis la racine du CSV 2021, empreinte vérifiée, helpers joints. Aucune valeur par ligne ni réserve ouverte.
