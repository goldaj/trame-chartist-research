# Kraken Futures : catalogue indisponible, aucun relevé

[Protocole avant appels](PROTOCOL.md). La [documentation du collecteur](https://docs.tardis.dev/historical-data-details/cryptofacilities) montre PI_XBTUSD pour le canal carnet et des horodatages locaux. Cela ne confirme pas la disponibilité `quotes` pour le 1er juillet et le 1er octobre 2021. L’ouverture du catalogue officiel `https://api.tardis.dev/v1/exchanges/cryptofacilities` dans le moteur web n’a pas donné de contenu. Un appel cloud en lecture seule à la même adresse a expiré après 12 s sans en-tête : curl 28, HTTP 000 local, pas un refus serveur observé.

La condition d’entrée du protocole n’est pas remplie. Aucun ZIP de cotations demandé, aucune date ou série substituée, aucun calcul de spread, de prévision, ni accès à la réserve. Reprendre uniquement si un catalogue officiel vérifiable confirme le type et les dates bloqués ; ce constat ne démontre ni l'absence de données ni un problème du marché Kraken.
