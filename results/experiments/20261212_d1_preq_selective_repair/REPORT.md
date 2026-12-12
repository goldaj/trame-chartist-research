# D1 · Le sélecteur causal n’identifie aucune correction assez probable

Sur **1 826 jours**, 394 désaccords prix/taux avec TWIN, dont 311 où le sélecteur disposait d’assez d’exemples résolus (43 ajustements mensuels). Résultats exploratoires, même cible BTC/USD Bitstamp, seuil et jours que la référence.

| Bras | Précision équilibrée | Brier | Corrections / erreurs ajoutées | Plus forte probabilité de réparation |
|---|---:|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 / 0 | — |
| Vote de trois sur cinq | 54,461 % | 0,247745 | 6 / 7 | — |
| Sélecteur marge et signe | 54,521 % | 0,247736 | 0 / 0 | 57,69 % |
| Sélecteur avec provenance et nombre de désaccords | 54,521 % | 0,247736 | 0 / 0 | 64,89 % |

Le seuil **75 %** a été fixé [avant le fit](PROTOCOL.md) ; aucun bras ne le franchit. Les tirages placebo appariés répliquent mécaniquement le repère avec zéro décision changée ; ils ne renseignent pas sur le classement. Les deux coupures du futur (1 000 et 1 700 origines) reproduisent les sorties de l’arbitre ; précontrôle UTC réussi. Ces contrôles s’ajoutent aux contrôles de provenance des bras sources ; ils ne démontrent ni calibration ni reproductibilité indépendante.

**Décision :** ne pas dégrader le seuil pour obtenir des bascules sur cet historique déjà inspecté. Un test suivant distinct pourra comparer le **classement** des corrections au sein des seuls désaccords (courbe précision-couverture gelée ou quotas fixés uniquement sur le passé), avec un témoin identique sans provenance. Le plafond rétrospectif de 63,48 % donne de la place, pas un score atteignable par cet arbitre. Rejeu un fil depuis la racine des caches identifiés dans [le code](check.py) ; réserve fermée, aucun prix ou cas publié.
