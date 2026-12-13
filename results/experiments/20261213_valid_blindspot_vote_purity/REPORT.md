# VALID — Les désaccords isolés contiennent le plus de réparations, sans filtre fiable

Sur les **43 800 origines** de H1-763, 8 642 ont au moins un vote opposé à CUT. Les votes d’un seul lecteur contiennent **1 849 réparations possibles**, le plus grand bloc. Mais les suivre tous ajouterait 2 014 erreurs et ferait perdre **0,382 point** ; même un oracle limité à cette bande ne dépasserait pas **59,931 %**. La majorité stricte a peu de couverture et ne donne aucun gain robuste.

| Lecteurs opposés à CUT | Cas | Réparations / erreurs ajoutées | Pureté, pondérée par classe | Variations BA si toujours suivi |
|---|---:|---:|---:|---:|
| Un seul | 3 863 | 1 849 / 2 014 | 47,83 % | −0,382 pt |
| Deux ou trois | 3 144 | 1 508 / 1 636 | 47,98 % | −0,289 pt |
| Quatre ou cinq | 1 100 | 518 / 582 | 47,10 % | −0,146 pt |
| Six ou plus | 535 | 270 / 265 | 50,58 % | +0,014 pt |

Pour la majorité : IC95 % par mois **[−0,076 ; +0,108] point**. Pureté majoritaire de **52,47 %** sur 2017–18 contre **49,36 %** sur 2019–21. Avec un ou zéro critère supplémentaire, ne pas promouvoir un nombre de votes comme détecteur. Les votes isolés et à 2–3 couvrent ensemble un plafond oracle de **63,38 %**, mais le passage au réel exigerait un filtre causal qui conserve bien plus de réparations qu’il n’ajoute d’erreurs. 15 251 erreurs ne sont proposées par aucun lecteur.

Les dates de fermeture de cible ne servent qu'au regroupement par mois comme dans l'analyse historique ; les votes restent ceux du gel H1-763. Repère et oracle 65,178 % retrouvés, agrégats rejoués à l’identique, aucun nouvel ajustement et aucune réserve ouverte. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats détaillés](metrics.json).
