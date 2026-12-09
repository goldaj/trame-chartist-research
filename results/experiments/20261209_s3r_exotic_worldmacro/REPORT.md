# H1-916 · WORLDMACRO
Le token BTC/USD–ETH/BTC et deux blocs as-of, ou leur interaction. [Protocole avant test](PROTOCOL.md) · [Code](../../../research/token_grammar/worldmacro_h1_916.py) · [Agrégats](metrics.json).

Sur **6 164 heures communes** (avril–décembre 2021), exactitude équilibrée :
- CUT : **53,651 %** ; bloc deux marchés seul : **53,554 %**.
- M2 seule **53,879 %**, CPI seule **53,602 %**, âge/calendrier de publication seuls **53,554 %**.
- M2+CPI en additif **53,862 %** contre **53,781 %** pour les chiffres décalés d’une édition (horloges identiques) ; ajout des interactions **53,439 %**.

L’additif donne +0,212 point face à CUT (IC à 95 % par mois : −0,428 à +0,817). Le modèle avec interactions donne −0,211 point (−0,912 à +0,283). Le gain apparent de M2 seul contre les marchés sans macro ne tient pas face à CUT (−0,435 à +0,854), et la perte logarithmique de tous les candidats est supérieure à celle de CUT (0,99598 bit/heure). L’avantage propre aux nouveaux chiffres par rapport à l’édition précédente n’est pas établi. Aucun de ces essais ne change la référence complète de 55,714 %.

4 200 heures TRAIN, sept mois M2, huit éditions CPI et onze couples ; neuf mois M2, neuf éditions CPI et dix-sept couples sur MONITOR. Les 6 164 heures ne sont pas 6 164 annonces. Les sauts de couverture sont laissés en place, pas de réédition CPI prétendument connue d’avance et pas de duplication de janvier M2. La présence est calculée à t−3 h sur les éditions déjà admissibles selon les marges des audits. Le S&P 500 n’est pas testé faute de prix historique qualifié, et l’or n’est pas dans cette cohorte. La métrique concerne la direction BTC, pas la prévision du prochain token monde. Support déjà examiné, exploratoire ; réserve 2022–26 fermée. Extension de la grammaire WORLDSTATE existante, pas une nouvelle règle de découpage au registre.

Deux exécutions CPU, fichiers agrégés et prévisions privées identiques octet pour octet. Prévisions individuelles et données d’entrée non publiées.
