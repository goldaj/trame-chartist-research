# D1-532 REPRISE — le rythme du retour au niveau précédent

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/reprise_d1.py)

La lettre représente deux corps opposés dont le second est assez ample pour annuler le premier. C'est un retour **dans la somme des corps**, pas la preuve que le cours a retouché exactement son prix d'ouverture. La syntaxe regroupe les retours adjacents, leur étendue et leurs orientations vis-à-vis de la paire suivante. Les fixtures d'égale densité et de mêmes signes nets séparent regroupement et dispersion ; la modification des données après la borne n'a aucun effet.

Sur 1 826 jours BTC/USD Bitstamp, avec le même repli TWIN, **52,402 %** pour l'ordre causal réel, **52,944 %** pour le témoin circulaire, **51,961 %** pour les seules marges et **54,521 %** pour TWIN. Différence d'ordre −0,542 point, IC mensuel 95 % [−1,509 ; +0,468] ; différence avec les seules marges +0,441 point [−0,508 ; +1,352]. Brier 0,248742 contre 0,247736 TWIN (plus bas est meilleur). Sur 1 706 jours effectivement ajustés, 1 465 signatures diffèrent du témoin mais seulement 114 décisions changent. Rien ne valide la syntaxe des reprises.

Deux replays CPU octet-identiques pour les agrégats et l'archive privée, aucun accès réserve 2022–26.
