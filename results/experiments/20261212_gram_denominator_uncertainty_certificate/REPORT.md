# Un dénominateur mal défini peut inverser la lettre

[Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](METRICS.json). Avec n connu, d>0 et une masse optionnelle entre 0 et u, les fractions admissibles s’étendent de n/(d+u) à n/d. Au moment où arrivent deux observations, le signe est déterminé si les deux comparaisons extrêmes donnent le même signe ; sinon la lettre est « indéterminée ». Les extrêmes sont effectivement atteignables avec le modèle d’incertitudes indépendantes.

Sur **11 664 paires synthétiques**, le contrôle exhaustif trouve **8 933 signes certains** et **2 731 indéterminés**. Dans **1 304 cas**, omettre la masse donne un signe qui peut strictement s’inverser. Exemple : 1/2 au premier instant, puis 2/2 hors masse optionnelle. Si trois unités entrent au dénominateur du second, il vaut 2/5 : la hausse apparente devient une baisse.

Ce n’est ni une estimation de la masse absente ni une raison de filtrer les origines après coup. Une application réelle doit prouver la définition, les bornes, la disponibilité et, le cas échéant, la dépendance temporelle des termes. La [sonde d’adjudications](../20261212_world_treasury_auction_reopening/REPORT.md) illustre deux définitions légitimes mais différentes ; elle ne valide pas cette grammaire sur marché. Rejeu `node check.mjs`, aucun cours, ajustement ou réserve.
