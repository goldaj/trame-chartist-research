# VALID — Comment une mauvaise grammaire peut fabriquer un oracle à 100 %

Avant toute lecture des réponses, la tête qui apprend dans le contexte **à la réception** inverse exactement les **17 520 décisions horaires de CUT** (24 mois sur 24). Ajouter ces deux séries opposées offre toutes les réponses possibles à chaque heure. Un oracle sachant laquelle est juste arrive mécaniquement à 100 %, même si le second « expert » n’apporte aucune information indépendante.

| Cible | Oracle sans le mauvais témoin | Oracle si le témoin était admis par erreur |
|---|---:|---:|
| H+1 2020 | 61,03 % | 100,00 % |
| H+1 2021 | 62,98 % | 100,00 % |
| J+1 2020 | 88,87 % | 98,41 % |
| J+1 2021 | 88,11 % | 96,95 % |

Pour J+1, une règle « complément exact sur l’année » serait insuffisante : 248/366 puis 313/365 décisions divergent de TWIN, et **quatre mois** sont exactement inversés, deux par année. Le témoin est exclu des deux menus en raison de sa construction, quel que soit le score obtenu. Les plafonds du menu correct à gauche sont eux aussi rétrospectifs : ils ne démontrent pas qu’on sait choisir la bonne réponse avant le marché.

Garde à conserver : vérifier les égalités, compléments et constances de verdicts **sans étiquettes**, à la fois sur le lot et par mois ; préférer une revue relative au mécanisme à un seuil universel de 95 %. Plus de désaccords ne signifie pas une meilleure information. Rejeu un fil sous verrou VALID : `python check.py h1.py d1.py`, [parent H+1](../20261215_h1_prequential_margin_context_seal/check.py) et [parent J+1](../20261215_d1_prequential_margin_context_seal/check.py) épinglés. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
