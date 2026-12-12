# Une révision ne doit ni effacer une ancienne frontière ni recycler son paquet

[Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](METRICS.json). Sur **99 scénarios synthétiques**, une reconstruction qui ne garde que la dernière édition effacerait **15 fermetures** réellement visibles à leur époque. Une règle qui oublie l’édition du paquet prendrait dans **39 cas** un ancien résultat pour le nouveau et fermerait trop tôt. Ces deux pièges sont distincts : l’un modifie le passé, l’autre impute un état absent aujourd’hui.

Dans **21** scénarios, ancien paquet et révision arrivent au même pas. La convention de fixture rend la révision première ; un flux réel sans ordre certifiable doit conserver l’état inconnu, pas deviner. Les **239 préfixes visibles répétés** gardent états et sorties identiques. La grammaire conserve les anciens événements et émet un marqueur séparé quand une édition est supplantée. Aucune valeur future ne sert à réécrire l’état passé.

Applicable à une notice et à son résultat versionné si identité et réception sont prouvées. Le comptage ne mesure ni fréquences de marché ni prévisibilité. `node check.mjs`, aucun cours, ajustement ou réserve.
