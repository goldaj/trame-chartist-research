# H1-293 SPIDERSILK : Le graphe de récurrences ne bat pas CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_293_SPIDERSILK.md), gelé à `8a8f144791719ccba8108b1346aff915f204883a`.

**55,671 % contre CUT 55,714 %**, 87 décisions changées. 8 champs de rangs moyens : cinq densités d’arêtes et trois taux de triangles. Témoins : rang absolu 55,711 %, permutation pair/impair 55,708 %. IC95 % apparié vs CUT [−0,089 ; +0,002] point. 43 800 origines, dont 43 056 avec calibrage éligible. Le rang absolu calibre descriptivement mieux (Brier 0,245631 contre 0,245641 pour le graphe), sans amélioration directionnelle. Aucun gain qualifié.

Cohorte historique Bitstamp 2017–21 ; ajustement exclusivement sur le passé et embargo du protocole. Commande CPU : `python -m research.s3r_exotic.spidersilk_h1_293 --out exotic293`. Fixtures et deux relectures identiques, métriques et sorties privées. Aucune sortie individuelle publiée ni réserve ouverte. Résultat exploratoire, pas de test indépendant.
