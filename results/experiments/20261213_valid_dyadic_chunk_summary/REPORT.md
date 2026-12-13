# VALID · Découper le calcul est exact si les blocs échangent leur état

Les tables par état d’entrée restituent exactement la lecture séquentielle sur **435 456 couples coupure × état initial** (20 736 mots, trois coupures, sept états), et tous les **4 788** regroupements à trois blocs testés. Le bloc vide est une identité. Au contraire, remettre l’état à zéro à la coupure arbitraire altère **15 792 des 62 208** coupures depuis zéro (**25,39 %**) : **2 610** changent le nombre d’émissions, **2 748** l’orientation ou l’instant de la dernière, **14 796** l’état final ; les catégories se recoupent.

**Contre-exemple.** Quatre impulsions −2 consécutives émettent aux temps 2 et 4. Couper après la première et redémarrer à zéro décale l’émission au temps 3 et supprime la seconde. Amplitudes, ordre et durées sont identiques : l’écart vient de la remise à zéro artificielle, pas de la grammaire.

Chaque bloc garde sa durée et, pour les sept états d'entrée, l'état de sortie, le nombre d'émissions et la dernière émission si elle existe. Pour enchaîner A et B, on choisit la ligne de B d'après la sortie de A, on additionne les nombres, et on décale l'horodatage de la dernière émission de B de la durée de A si elle existe ; sinon on conserve celle de A. Ce calcul associe exactement les blocs et conserve une durée physique, pas seulement la classe d'écart de l'automate. Il ne restitue pas l'historique complet des émissions et ne qualifie pas de nouveaux tokens.

Rejeu : `python replay.py TABLE b3c279d359a1fd94c5488aa9b9ebfa55e7e5ae9d7034a341ef51e81a5a67eed0` avec la [table GRAM](../20261213_gram_dyadic_reset_quotient/metrics.json). Aucun marché, fit ni réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
