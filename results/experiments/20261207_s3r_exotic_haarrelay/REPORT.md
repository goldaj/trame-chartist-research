# H1-303 HAARRELAY : le petit avantage D1 ne se transfère pas

[Protocole](../../../research/s3r_exotic/PROTOCOL_303_HAARRELAY.md) gelé à `5c90a3514e78750dc90075d1aa642f054afef16f` ; 12 champs du bras amplitude D1-229, appliqués aux 24 dernières heures, sans labels ou scores D1. 43 800 origines Bitstamp 2017–21 ; 43 056 avec calibrage éligible. Versions et cohortes épinglées.

Amplitude ordonnée **55,643 %** contre **55,714 % CUT**, **55,543 %** pour les retours signés et **55,775 %** pour l’amplitude réordonnée par parité. 989 décisions changées pour l’amplitude ordonnée et IC95 % apparié vs CUT [−0,209 ; +0,064] point. Brier 0,245609 vs 0,245642 ; pas de gain directionnel attribué au mécanisme. Le témoin réordonné vaut descriptivement +0,060 point vs CUT, mais ni ce contraste ni la recherche de cette variante n’étaient le test principal. Aucune promotion ni validation indépendante.

`python -m research.s3r_exotic.haarrelay_h1_303 --out exotic303` ; deux replays CPU identiques. Fixtures d’échelle, témoins, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
