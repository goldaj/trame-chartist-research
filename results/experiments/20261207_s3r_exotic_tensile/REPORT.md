# H1-302 TENSILE : la fragilité de la forme ne bat pas CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_302_TENSILE.md) gelé à `169ff4d834b66969d86cba59e42b600fceb346d4` ; effets des huit suppressions de quatre retours sur maximum, minimum et clôture relative. Témoins intercalés et amplitudes seules. 43 800 origines Bitstamp 2017–21 ; 43 056 avec calibrage éligible.

TENSILE **55,693 %** contre **55,714 % CUT** et amplitudes seules avec le même score (quatre décisions différentes), **55,689 %** avec suppressions intercalées. 35 décisions changées pour TENSILE ; IC95 % apparié vs CUT [−0,046 ; +0,004] point. Brier 0,2456404 vs 0,2456420, pas de gain directionnel. La masse de désaccords ne dépasse pas 0,080 point : faible capacité de correction dans ce test.

`python -m research.s3r_exotic.tensile_h1_302 --out exotic302` ; deux replays CPU identiques. Fixtures d’échelle, témoins, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
