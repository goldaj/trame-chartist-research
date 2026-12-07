# D1-301 ADSRANGE — 4 Kio lus sur une archive annoncée à 164 Mio

[Protocole](../../../research/s3r_d1/PROTOCOL_301_ADSRANGE.md) · [Code](../../../research/token_grammar/adsrange_d1.py) · [Mesures](metrics.json)

L'[archive officielle ADS](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/ads) renvoie HTTP **206** à la demande bornée. Les 4 096 octets commencent par une signature ZIP ; taille totale annoncée par Content-Range : **171 809 792 octets**, environ 164 Mio. Le téléchargement complet reste donc hors budget. Le préfixe n'a ni été décompressé ni sauvegardé.

Trois cas de test, verdict rejoué à l'identique sur la trace, un seul appel réseau. Prochain pas : vérifier la fin du ZIP dans une plage bornée et uniquement le répertoire si inclus dans cette plage. Ne pas présumer que les cellules sont accessibles par millésime : s'il n'y a pas de membre pré-2022 isolable, préférer une source plus fine. Aucun millésime qualifié, aucun BTC consulté, réserve fermée.
