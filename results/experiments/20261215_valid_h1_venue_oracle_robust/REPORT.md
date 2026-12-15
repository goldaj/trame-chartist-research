# VALID · Le plafond de CENSOR ne vient pas d'une ambiguïté de place

Sur les **17 466 mêmes heures**, Bitstamp BTC/USD et Binance BTC/USDT donnent des directions opposées 681 fois (3,90 %). Mais ces cas ne représentent que **4,40 %** de la masse d'erreurs CUT que le menu horaire pourrait corriger avec les réponses. Les 3 176 autres corrections Bitstamp accessibles (sur 3 322) ont le même signe sur les deux places.

| Sur le même dénominateur | Précision équilibrée |
|---|---:|
| CUT sur Bitstamp | 55,30 % |
| Oracle CENSOR sur Bitstamp | 74,32 % |
| Oracle Bitstamp autorisé à corriger seulement quand les deux cibles s'accordent | 73,48 % |
| CUT, objectif conjoint deux places | 55,25 % |
| Oracle avec une **seule** décision par heure pour les deux | 73,45 % |
| Moyenne des deux oracles qui peuvent décider séparément | 74,27 % |
| Vote des trois variantes, deux places, sans les réponses | 54,24 % |

Le plafond conjoint à une décision vaut 74,81 % pour 2020 et 72,12 % pour 2021. Une décision unique ne peut pas satisfaire deux signes opposés. L'optimisation en somme de poids par classe et place est exacte : 64 fixtures comparées à l'énumération exhaustive des sélections. Réserver l'oracle aux heures où les signes concordent ne filtre pas le score sur le marché : **CUT reste sur les autres heures**, qui sont toujours dans le dénominateur. Les signes futurs ne servent ici qu'au calcul du plafond. Un volume important de corrections accessibles reste donc à localiser à partir de véritables informations disponibles avant la prévision.

Comparaison d'une place **et** d'une devise différentes. Aucun changement de cible officielle, aucune réserve ni ordre. Rejeu `python check.py <archive historique> <CUT> <lecteur Bitstamp/Binance> <CENSOR>`. [Protocole](PROTOCOL.md) · [Résultats détaillés](metrics.json).