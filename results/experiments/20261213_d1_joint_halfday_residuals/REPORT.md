# J+1 — le couplage des résidus change huit décisions, sans gain

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Origine de l’hypothèse](../20261213_gram_halfday_coupling_identifiability/REPORT.md)

**1 826 jours**, mêmes origines et cible BTC que TWIN. Deux régressions prédisent les demi-rendements à partir de la seule information passée. Leur moyenne totale est identique à celle d'une régression du total (erreur max 1,82×10⁻¹⁵). La question est donc ce que change la distribution conjointe des résidus, pas la somme des moyennes.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Deux marges résiduelles indépendantes | 49,012 % | 0,312484 | 616 / 713 |
| Appariement des résidus du même jour | 48,868 % | 0,315192 | 617 / 716 |
| Ajout à TWIN du seul effet du couplage | 53,944 % | 0,247727 | 14 / 24 |

L'appariement change **8 décisions** par rapport aux mêmes marges indépendantes ; différence **−0,144 point**, IC95 % par mois **[−0,372 ; +0,070]**. L'ajout à TWIN cède **−0,576 point**, IC **[−1,308 ; +0,135]**. Le gain de Brier de cet ajout est minime, sans amélioration directionnelle.

La dépendance synthétique existe en théorie, mais exploiter la distribution empirique moyenne des résidus ne distingue pas les bons cas ici. Les résidus sont ceux de TRAIN après ajustement ; ce test ne réfute pas un couplage conditionnel appris autrement. Pas de nouveau poids sur ces dates. Correction de la valeur attendue de la fixture indépendante (1/4, pas 1/2), sans changement de la règle ; mutation future, TWIN et replays exacts. Réserve fermée.