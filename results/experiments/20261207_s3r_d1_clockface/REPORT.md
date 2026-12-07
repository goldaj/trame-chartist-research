# D1-220 CLOCKFACE : Le tempo circulaire ne bat pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_220_CLOCKFACE.md), gelé à `07e0937ce4c1e3cc44df1f844b142c25bf547c7b`.

**54,377 % contre 54,521 % TWIN**, 22 décisions changées. Sur 1 826 jours, jour courant seul 53,572 %. Différence vs TWIN [−0,639 ; +0,356] point, deux années sur cinq. Le témoin à +5 h ne casse pas le mécanisme : c'est une rotation orthogonale fixe de chacun des trois couples, invariante sous la ridge isotrope. Zéro décision différente du bras principal et écart maximum de probabilité 2,90×10⁻¹³ (arrondi numérique), vérifiés dans la sortie privée. Ne pas compter ce témoin comme expérience indépendante ; un déphasage variable préfixé par jour serait un vrai témoin dans un autre protocole.

Bitstamp 2017–21 ; mêmes cibles, horloges et embargo que la référence. `python -m research.s3r_d1.clockface_d1_220 --out daily220` ; deux relectures CPU identiques, métriques et sorties privées. Fixtures de causalité, échelle et trou. Aucun vecteur individuel publié ni réserve ouverte. Résultat exploratoire, seuil non atteint.
