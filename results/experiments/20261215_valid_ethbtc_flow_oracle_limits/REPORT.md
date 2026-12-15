# VALID — Quel accès réel aux corrections apporte le flux ETH/BTC ?

Plafonds rétrospectifs : l’arbitre connaît déjà les réponses, et peut changer d’algorithme à chaque origine. Les références et les quatre bras causaux rejoués sont inchangés.

| Horizon et période | Référence | Avec le flux seul | Avec les témoins seuls | Avec toutes les branches |
|---|---:|---:|---:|---:|
| H+1, premier semestre | 52,64 % | 57,73 % | 60,17 % | 60,63 % |
| H+1, second semestre | 54,95 % | 58,89 % | 60,49 % | 61,30 % |
| J+1, premier semestre | 56,95 % | 59,18 % | 62,42 % | 63,53 % |
| J+1, second semestre | 54,48 % | 60,09 % | 60,90 % | 65,96 % |

**Le flux seul ne donne pas assez de corrections à H+1**, même si l’on sait lesquelles choisir : 221 et 174, face à une borne optimiste de 314 et 221 réparations nécessaires, sans nouveau dégât. À J+1, le deuxième lot franchit de justesse : il faudrait exploiter parfaitement les 10 corrections disponibles, toutes du côté non-haussier. Neuf de ces 10 ne figurent dans aucun bras témoin, mais la branche seule dégrade davantage de décisions qu’elle n’en répare, et il n’y a que 184 jours. C’est une poche à diagnostiquer, pas un routeur ni un progrès confirmé. Les bras témoins atteignent déjà 60 % **avec les réponses connues** sur les quatre lots ; le candidat ne débloque pas seul ce seuil.

Même dénominateur par horizon et semestre. Les comptages des décisions des parents sont vérifiés et leurs archives restent inchangées. Rejeu depuis les données qualifiées : `PYTHONPATH=. python check.py base.py ethphase_sources pilote_h1.py pilote_d1.py`, un fil sous verrou VALID ; les blobs des pilotes sont vérifiés avant chargement. Aucune réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
