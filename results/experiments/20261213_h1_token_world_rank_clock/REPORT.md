# H+1 · Vieillir une seule source change le classement sur 347 heures

Sur **8 685 origines 2021 communes**, classer les rendements de 24 h de BTC/USDT, ETH/USDT et PAXG/USDT à t−1h. Retarder toutes les sources d’une heure change **1 986 classements (22,87 %)**. Retarder seulement PAXG change **347 classements (4,00 %)**, dont **171** resteraient identiques en décalant les trois ensemble. L'effet « or plus ancien » n’est donc pas un simple décalage d'horloge commun. Les 221 inversions BTC–PAXG et 139 ETH–PAXG ne sont pas 360 heures indépendantes ; certains classements changent deux liens.

Après coup, l'écart de rendement de PAXG entre les deux heures donne une borne : **16 618 des 17 370** comparaisons PAXG–autre sont certaines malgré cet écart ; aucune ne s'inverse dans cette sous-cohorte. Les **360** inversions se trouvent toutes parmi les **752** liens non certifiés. Comme le calcul de cette borne utilise la valeur plus récente, elle sert à **expliquer** les inversions et n’est pas un filtre en temps réel à la date ancienne.

ZIP et CHECKSUM contrôlés, quatre bougies par série rejetées pour horloge irrégulière, aucun trou reconstitué. PAXG/USDT n'est pas assimilé à l'or spot, et l'observation ne qualifie ni le délai de réception ni le risque de l’USDT. Aucune cible BTC, fit ou prédiction testée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
