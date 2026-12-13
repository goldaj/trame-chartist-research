# J+1 · À durée comparable, le battement ne bat pas le témoin d’amplitude

Sur **365 dates de 2021**, TWIN fait **55,698 %**. Le correcteur durée + classe rythmique donne **55,725 %** (+0,027 point), avec **11 corrections et 11 dégradations**. Son IC mensuel est de **−2,239 à +2,140 points**. Le témoin durée seule ne change aucune direction ; durée + amplitude de la dernière demi-bougie dominante fait **56,273 %** (+0,575 point ; 3 corrections, 1 dégradation). Son IC inclut zéro, de **−0,011 à +1,421 point**. On ne promeut aucun bras.

La grammaire rythmique change plus de décisions que le témoin d'amplitude (22 contre 4), pas avec une meilleure précision. Tous les bras ont les **53 mêmes fenêtres d'entraînement** et les **60 mêmes jours activables**. En excluant les retours à deux pas, on évite d'apprendre simplement que tous les mots courts sont identité, mais les durées 4/6/8 et leurs contenus peuvent encore être liés. Sous cette taille d'échantillon, ne pas retoucher les seuils à partir de 2021.

Les 308 fermetures, les 46 cycles, la correspondance exacte avec le battement pair/impair et les trois fixtures UTC ont été vérifiés. Aucun accès à la réserve ni résultat par cas. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
