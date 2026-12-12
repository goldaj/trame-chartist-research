# WORLD · Le ratio NVDA/SPY n’est pas encore admis

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). La requête Yahoo Finance limitée à 2017–21 pour NVDA renvoie **1 259 séances** conformes au schéma et à l’ouverture New York. Mais l'empreinte de réponse n’est pas celle épinglée. Une différence d’octets ne prouve pas une révision des clôtures : les métadonnées et la sérialisation peuvent aussi différer ; sans original, on ne sait pas les départager. Le contrôle a refusé la nouvelle réponse au lieu de changer silencieusement le gel.

La requête SPY bornée sur la même période n’a pas abouti (`URLError`). [Le fournisseur du fonds](https://www.ssga.com/us/en/individual/etfs/state-street-spdr-sp-500-etf-trust-spy) confirme l’identité de l’ETF coté, pas l’existence de l’archive locale ni sa fraîcheur. **Aucun ratio mesuré, aucun score.** Pour rouvrir cette piste : obtenir les deux fichiers vérifiés et conserver deux empreintes (enveloppe brute et série historique canonique, paramètres documentés). Un nouveau gel ne doit pas être présenté comme la copie de l’ancien.

Rejeu sur fichiers autorisés et bornés : `python check.py NVDA.json SPY.json`. Aucun prix publié ni période réservée ouverte.
