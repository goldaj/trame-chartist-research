# Le calendrier seul ferme 692 tokens avant réception

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Sur **1 225 scénarios synthétiques**, les deux découpages émettent une seule frontière de même type. Pourtant la règle « date d’effet » ferme trop tôt dans **692 cas (56,49 %)** : décalage d’un pas 408 fois, de deux 208 fois, de trois 67 fois, de quatre neuf fois. Cet écart vient du délai de réception simulé, pas d’une fréquence historique.

La règle à quatre états sépare 2 450 cas « aucune notice » de 2 450 cas « calendrier écoulé, résultat pas encore reçu ». Une seule case « pas de valeur » les rendrait indiscernables. Les **2 901 réutilisations de préfixes visibles identiques** produisent toutes les mêmes états et frontières, même avec des réceptions futures différentes.

Application à tester ensuite lorsque l’heure de réception est attestée : attendre deux éléments de même date de marché, par exemple deux règlements de contrats, sans fabriquer une paire à la simple heure d’effet. Si une notice est modifiée, sa nouvelle version doit devenir visible seulement à sa réception ; les révisions d’horaires ne sont pas couvertes par ce test. Aucun marché, ajustement ou résultat BTC. Rejeu : `python check.py`.
