# Raffiner seulement si nécessaire : même token minute, bien moins d’agrégats lus
[Protocole](PROTOCOL.md) · [Code](gate.py) · [Agrégats](aggregate.json). Une hiérarchie **60 → 30 → 5 → 1 minute** n'ouvre les enfants que si le premier bloc qui franchit un seuil reste ambigu. L’ordre demeure inconnu si même une minute ne suffit pas. Toutes les heures sont closes.

| Corpus | Heures | Agrégats consultés par heure, cascade | Minutes par heure avec arrêt au premier passage | Heures nécessitant une lecture minute | Écarts token vs minute complète |
|---|---:|---:|---:|---:|---:|
| Binance BTC/USDT nov.–déc. 2019 | 1458 | 1,55 | 17,81 | 39 | 0 |
| Bitstamp BTC/USD 1er oct. 2018 | 24 | 1,58 | 28,63 | 0 | 0 |

Sur Binance, 39 heures auraient gardé un ordre inconnu en s'arrêtant à 5 minutes, contre 2 en descendant jusqu'à la minute. La cascade égale exactement la lecture minute et consulte **91,32 % d'agrégats de moins** que le parcours minute avec arrêt anticipé, avec au plus **8** agrégats par heure dans ce lot. Sur Bitstamp, l'unique journée permet seulement un test de code à même paire que la cible : la cascade ne descend pas au niveau minute et ne permet pas de généraliser la fréquence.

Ce sont des **lectures logiques** lorsque les intermédiaires sont déjà calculés. Le code de qualification regroupe d'abord les minutes locales ; les chiffres ne mesurent ni un temps ni des appels API économisés en production. La piste permet de définir un token adaptatif à sortie identique, pas de prétendre améliorer la prévision. Rejeu `python gate.py ARCHIVES_BINANCE ARCHIVES_BITSTAMP`, deux sorties identiques et six cas synthétiques. Réserve fermée.
