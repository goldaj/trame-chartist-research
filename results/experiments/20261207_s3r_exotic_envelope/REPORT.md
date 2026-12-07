# H1-294 ENVELOPE : Les fourchettes haut–bas ne battent pas CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_294_ENVELOPE.md), gelé à `299ea0fcbc9be0007eb31e617a8c6a8c12dcdb5a`.

**55,653 % contre 55,714 % CUT**, 273 décisions changées. Sur 43 800 origines, le modèle à neuf champs est derrière les témoins corps seul (55,658 %) et parité (55,679 %). Différence appariée vs CUT [−0,127 ; +0,007] point (IC95 % par mois). Brier 0,245640 contre 0,245642 ; pas de gain directionnel attribué.

Bitstamp 2017–21 ; mêmes cibles, horloges et embargo que la référence. `python -m research.s3r_exotic.envelope_h1_294 --out exotic294` ; deux relectures CPU identiques, métriques et sorties privées. Fixtures de causalité, échelle et trou. Aucun vecteur individuel publié ni réserve ouverte. Résultat exploratoire, seuil non atteint.
