# J+1 : l’ordre des extrêmes bat sa permutation, pas TWIN

**52,284 %** de balanced accuracy pour l'ordre naturel, **50,629 %** pour la permutation (borne unilatérale appariée +0,156 pt), **52,890 %** pour le contrôle de contenu seul (borne −2,449 pts), **56,317 %** pour TWIN (borne −6,529 pts). 103 réparations et 115 dommages face à TWIN. Aucun transport. Le faible avantage contre un ordre détruit ne démontre ni un apport au contrôle de contenu, ni une amélioration directionnelle exploitable.

Les 2 187 chemins ternaires satisfont aux trois tests : préfixe, translation et renversement lorsque les extrêmes sont uniques. Les 1 818 cibles concordent exactement avec les clôtures Bitstamp (TRAIN 1 087, DEV historique 731). Réserve intacte. Deux exécutions CPU monothread byte-identiques : SHA-256 `c34122739dee421437e015283280e93c55801c996764a970ad19501f8a82533c`.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Chiffres](metrics.json)
