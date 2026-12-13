# VALID · RANKTEAR × PERSPECTRUM-GUARD : désaccord diversifié, réserve de corrections insuffisante

Sur les **43 800 heures appariées**, RANKTEAR répare 115 erreurs de CUT et en ajoute 109 ; PERSPECTRUM-GUARD en répare 325 et en ajoute 319. Il y a **53 réparations et 46 dommages communs**. Leurs 387 réparations uniques augmentent le potentiel, mais le chevauchement n’est pas le principal plafond.

| Règle figée | Précision équilibrée | Réparations / dommages |
|---|---:|---:|
| CUT | 55,714 % | — |
| RANKTEAR | 55,728 % | 115 / 109 |
| PERSPECTRUM-GUARD | 55,723 % | 325 / 319 |
| OR (un seul désaccord suffit) | 55,721 % | 387 / 382 |
| AND (les deux doivent contredire CUT) | 55,730 % | 53 / 46 |
| Sélecteur rétrospectif parfait | **56,596 %** | 387 / 0 |

Écarts OR +0,007 point [−0,098 ; +0,115], AND +0,015 point [−0,025 ; +0,059] (bootstrap apparié mensuel). Le dernier chiffre est un **plafond**, pas un score : même en connaissant à l’avance lequel des deux a raison sur chaque heure, ce choix reste 3,404 points sous 60 %. Ne pas ajuster de sélecteur entre ces deux sorties sur ce lot. Ce test ne borne pas un modèle qui ingérerait leurs représentations et produirait de nouvelles décisions.

[Protocole](PROTOCOL.md) · [Code](analyze.py) · [Agrégats](metrics.json). Aucun fit ni réserve lue. Le précontrôle initial de contiguïté s’arrêtait sur un trou historique commun de 24 heures ; il a été remplacé par l’exigence prévue d’égalité exacte des estampilles UTC, dans leur ordre strict, sans interpolation ni exclusion additionnelle. Exécution CPU simple, dépendance NumPy, commande : `python analyze.py <sortie-H1-950> <sortie-H1-948>`.
