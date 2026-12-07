# H1-309 HOURMOSAIC : 64 cellules ne battent ni CUT ni leur permutation

[Protocole](../../../research/s3r_exotic/PROTOCOL_309_HOURMOSAIC.md), `5efdf2206e571e4902cdf5f5f3bb635e4f2a3f73` ; 32 retours passés, niveaux rapportés au range, cartes de 16 et 64 champs. 43 800 origines Bitstamp 2017–21 ; 43 056 avec calibrage éligible. Embargo 20 h.

Carte fine **55,639 %** (682 décisions changées), carte grossière **55,623 %**, carte fine avec parités **55,649 %** ; **CUT 55,714 %**. Différence fine – CUT −0,075 point, IC95 % apparié [−0,188 ; +0,034] ; fine – grossière +0,016 point, IC95 % [−0,048 ; +0,080]. Brier 0,245565 pour la fine, 0,245527 pour la grossière, 0,245642 pour CUT. Aucun gain directionnel attribué à la résolution de la carte.

`python -m research.s3r_exotic.hourmosaic_h1_309 --out exotic309` ; deux replays CPU identiques. Fixtures carte, range nul, échelle, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
