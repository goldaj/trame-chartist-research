# VALID · Quand une barrière de fraîcheur n’est qu’une horloge lente

[GRAM](../20261211_gram_async_world_refresh_barrier/REPORT.md). Pour deux sources et des observations instantanées sans révisions, la barrière équivaut exactement aux émissions de la source lente si **chaque intervalle (dernière émission lente, émission lente suivante] contient au moins une émission rapide**, y compris le début. Dans ce cas chaque émission lente est le premier instant auquel les deux voix ont avancé. Réciproquement, si une émission lente est une clôture conjointe, il fallait une arrivée de l'autre voix depuis la précédente clôture ; si toutes les clôtures sont les émissions lentes, cette condition est nécessaire.

Sur 16 384 calendriers synthétiques, deux implémentations concordent. 4 488 calendriers non vides vérifient la condition et donnent les mêmes coupes ; 128 autres n'ont aucune émission lente et conduisent à deux calendriers vides. Dans 11 768 cas, la coupe diffère. Exemple : deuxième voix en 5, première en 6 ; la barrière attend 6, pas 5.

Témoin obligatoire au rejeu : **cadence de la voix lente seule**, enrichie à information identique. Ce contrôle isole l'effet des coupes et empêche de créditer d'un nouveau vocabulaire les mêmes frontières. Pour que le stress test ne soit pas un alias systématique, la voix rapide doit représenter un événement rare ou irrégulier plutôt que toutes les bougies ; ne pas créer artificiellement une indisponibilité et la présenter comme une donnée historique.

[Code](../../../research/trame_parallel/valid_async_world_refresh_barrier.py) · [Métriques](metrics.json). Deux replays identiques et aucun fit marché.
