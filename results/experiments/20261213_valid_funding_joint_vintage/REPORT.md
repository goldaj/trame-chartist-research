# VALID · BTC et ETH USD-M : mêmes horloges de calcul sur 2020–21

**2 193/2 193** créneaux de funding Binance BTCUSDT et ETHUSDT ont exactement le même `calc_time` à la milliseconde. Avec une heure pleine de garde, la politique « dernier taux de chaque actif » et le « dernier couple du même créneau disponible » donnent **zéro mélange de millésimes** sur **17 543 origines**. Aucun écart ni signe ne change entre ces deux politiques sur ce lot.

En revanche, arrondir les heures de calcul au créneau avant la garde sélectionne une paire trop tôt **1 091 fois** et change la différence BTC–ETH à **814 origines**, soit **4,64 %** du lot. Ce n'est pas le mélange des actifs qui crée le défaut : l’arrondi déplace les deux taux ensemble. On n’établit ni réception simultanée, ni horloge commune pour deux plateformes, ni gain de prédiction. Ne pas dupliquer ces deux publications en deux événements indépendants pour calculer des intervalles.

Deux replays identiques et 48 archives SHA vérifiées. Taux comparés à la précision native 10⁻⁸ ; aucune donnée par origine, aucun prix, label ou fit. Réserve 2022–26 fermée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). `OPENBLAS_NUM_THREADS=1 python <chemin-vers-replay.py>` depuis le checkout des entrées.
