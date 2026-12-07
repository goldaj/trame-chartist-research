# H1-389 HEIGHTBOUND — comptes de blocs cohérents avec deux ancres, sans hauteur exacte

[Protocole](../../../research/s3r_exotic/PROTOCOL_389_HEIGHTBOUND.md) · [Code](../../../research/token_grammar/heightbound_h1.py) · [Mesures](metrics.json)

1 267 jours UTC consécutifs du cache [Coin Metrics Network Data](https://docs.coinmetrics.io/getting-started). Le différentiel indépendant entre hauteurs 440 000 et 630 000, **190 000 blocs**, est compris entre le cumul des jours internes **189 739** et le cumul avec jours frontières **190 030**. Il n'y a pas de contradiction à ce niveau de résolution.

La contribution initiale est indéterminée sur **134 blocs** (0,064 % du cycle). Si on réconcilie rétrospectivement avec 2020, l'intervalle de contribution devient 104–134, mais **cet intervalle resserré ne peut pas servir au calcul passé**. Le contrôle ne fixe ni la convention exacte des timestamps, ni le début de journée en hauteur ni la disponibilité historique du compte. Pas de passage de la frontière au modèle sans une borne indépendante et une règle as-of. Pas de prix ni de fit, zéro appel, trois fixtures et deux relectures identiques.
