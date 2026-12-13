# VALID — Une part du gain apparent survient lorsque le certificat vaut zéro

Sur les 1 826 jours du [pilote D1](../20261213_d1_hour_deletion_certificate/REPORT.md), la comparaison aux marges localise les bascules, sans réajuster :

| Certificat | Bascule à zéro / toutes | Contribution à zéro | Contribution des valeurs signées | Écart total aux marges |
|---|---:|---:|---:|---:|
| Pire heure | 57 / 142 (40,14 %) | +0,280 pt | −0,941 pt | −0,661 pt |
| Heure médiane de même sens | 8 / 85 (9,41 %) | +0,212 pt | −0,025 pt | +0,187 pt |

L'ajout de la colonne peut affecter les autres coefficients et l'intercept : zéro sur un cas n'implique pas que sa prévision est inchangée. À la médiane, l’amélioration nominale face aux marges provient entièrement des huit bascules sur les cas à zéro (6 corrections, 2 dégradations) et non des valeurs actives du certificat. Ne pas attribuer le gain à une direction résistante : là où la lettre est signée, l'écart groupé est légèrement négatif. Ce contrôle ne teste pas une porte qui n'interviendrait que sur ces huit jours.

[Protocole](PROTOCOL.md) · Code, garde UTC, référence TWIN identique et décomposition additive exacte par classe. Aucun nouveau candidat ajusté, aucune réserve.