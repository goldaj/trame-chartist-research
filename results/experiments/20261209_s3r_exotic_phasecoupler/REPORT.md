# H1-780 · PHASECOUPLER

Projeter les corps et mèches dans des phases puis multiplier leurs sinus n'améliore pas les marges. Passer de 24 à 96 projections modifie **17 décisions** pour le produit impair. Le témoin sans couplage causal des banques (rotation des projections des mèches) en modifie quinze à budget 96. La grande majorité des 2 469 écarts par rapport à CUT sont aussi présents dans la simple correction par marges : seulement 19 décisions séparent celle-ci du candidat large.

| Décodeur | 24 projections | 96 projections |
|---|---:|---:|
| Produit impair | 55,600 % | 55,603 % |
| Produit pair | 55,598 % | 55,618 % |
| Somme des sinus | 55,595 % | 55,593 % |
| Produit sur banques déphasées | 55,607 % | 55,591 % |

Marges seules **55,609 %** ; CUT **55,714 %**. À 96, produit impair −0,112 point face à CUT (IC apparié mensuel 95 % [−0,302 ; +0,080]), 1 209 corrections et 1 260 dégradations, Brier 0,245581 contre 0,245642 CUT et 0,245580 pour les marges. Le budget 96 ne révèle pas de nouveau signal et ses projections ne doivent pas être interprétées comme 96 grammaires.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/phasecoupler_h1.py) · [Métriques et empreintes](metrics.json). 43 800 origines, 43 056 avec correction apprise. Deux relectures CPU identiques (2,40 et 2,18 s), fixtures d'inversion, préfixes et invariance au futur vérifiées. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.phasecoupler_h1 exotic780/a`, puis `b`. Prédictions unitaires privées, réserve fermée.
