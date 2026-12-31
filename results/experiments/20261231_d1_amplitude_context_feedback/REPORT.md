# J+1 · Transfert du feedback d'amplitude à état égal

[Protocole](PROTOCOL.md) fixé à `601772e3a850fa8e13c2d43a0c67ca80acc6049c`; [code](check.js), [agrégats](metrics.json). 48 politiques notées,116 préfixes; 48 troncatures de prédiction et perturbations du premier label,24 égalités initiales. Deux exécutions 1,724/1,734s identiques FNV `93b1c42ea4b008bf`. Direction fixe LAST, BA par période exactement parent à 1e-12.

| Période | Brier FREQ gel | FREQ online | CTX gel | CTX online | FREQ rolling30 | CTX rolling30 |
|---|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 0.191707 | 0.190976 | 0.193076 | 0.191919 | 0.186075 | 0.193051 |
| 2016–2016 | 0.201425 | 0.195229 | 0.175381 | 0.171039 | 0.168622 | 0.170676 |
| 2017–2017 | 0.221627 | 0.217764 | 0.210953 | 0.209245 | 0.201918 | 0.202670 |
| 2018–2018 | 0.205520 | 0.204979 | 0.193442 | 0.193233 | 0.183245 | 0.186247 |
| 2019–2019 | 0.197022 | 0.197028 | 0.194032 | 0.193729 | 0.190849 | 0.198628 |
| 2020–2021 | 0.192249 | 0.191600 | 0.194504 | 0.193604 | 0.188406 | 0.195071 |

Sur 2020–21, fréquence roulante30 .206600 gel→.188406, baisse8,81%, borne gain .009532, token conjoint11,081→14,364%, meilleur qu'au gel long12,859. CTX roulant30 .223166→.195071 (−12,59%, borne .018112), mais sous fréquence roulante .188406 (borne −.009567) ; exactitude conjointe9,439→12,859%. CTX expanding .194504→.193604 (borne .000618) et taux conjoint11,765% égal. Sur 2018, contexte long .193442→.193233, token conjoint20,548% inchangé, mais borne feedback négative ; fréquence roulante Brier .183245 et conjoint19,178%. **18/24** gains Brier appariés par même état initial ont borne positive, **0/6** contextes roulants battent fréquence roulante en borne. Le contexte court a seulement30 observations et 4 cellules ; distinguer la mise à jour et l'effet de capacité. Le transfert H+1 n'établit pas le contexte court à J+1, la fréquence seule est meilleure sur cette grille. Aucun gain directionnel ; réserve fermée.
