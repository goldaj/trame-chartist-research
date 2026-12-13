# Synthèse 1651–1800 — Où disparaît le gain, entre la courbe et la décision ?

**Périmètre.** 150 rapports lus intégralement, des [fiches 0123](0123.md) à [0137](0137.md), dans le snapshot `9a36794b858a3a8cb605e88c2f3aa98447f4b132`. Cette synthèse n’est ni une méta-analyse statistique ni un classement universel. Plusieurs rapports suivent les mêmes dates, les mêmes cibles ou les mêmes prédictions : on ne cumule donc ni leurs tailles ni leurs significativités. Aucun accès à la réserve 2022–26.

## 1. La pente bute entre « nouvel état » et « bonnes décisions nouvelles »

- [0125](0125.md) : MEDIANCOMMON attribue l’essentiel du changement de couverture à la cadence d’observation plutôt qu’aux nouvelles bougies. La minute ajoute des mesures, pas des labels indépendants.
- [0130](0130.md) : RECOVERABLEMIX assemble 45 champs récupérables, mais obtient 55,380 % contre CUT 55,714 %. Dédoubler 27 champs en 54 ne change rien. RELAYGATE ne franchit son seuil dans aucune case TRAIN : il ne teste pas un relais actif.
- [0133](0133.md) : TICRELEASE paraît fort sur 30 heures d’annonce (72,5 %), mais gagne seulement 0,011 point global ; ses deux corrections propres à la composition ne se répètent pas sur un second groupe disjoint.
- Contre-exemple utile : [0124](0124.md) LOOPTRANSFER a un **effet local apparié** (+0,098 point) face au même décodeur sans la zone orientée. Cette preuve locale existe ; elle ne permet pas de promouvoir le bras qui reste sous CUT sur toutes les origines. [0131](0131.md) STAGGERTRAIN bat aussi un témoin :00 à poids constant mais pas une seule phase variable par heure.

**Décision :** mesurer successivement disponibilité, fermeture, activation, changement de décision, réparations, torts et **réparations uniques** à classe donnée. Ne pas additionner des variantes dont les corrections se recouvrent. Avant d’ajuster un arbitre, calculer le plafond théorique du nouveau canal et son apport au menu existant. Ce plafond retire des pistes sans faire de la première classe connue une entrée du modèle.

## 2. Un bon décodeur se juge sur le bon contraste

- [0127](0127.md) ORDERCALPARTS attribue le meilleur Brier au niveau commun, alors que la forme centrée perd. [0128](0128.md) PRIORPARTITION et [0129](0129.md) RANKPARTITION montrent qu’aligner la prévalence de fond et classer les heures d’un même mois sont distincts.
- [0131](0131.md) SPARSECLAUSE : trois bonnes décisions nettes cachent +3,056 points de rappel hausse et −3,218 points sur l’autre classe. Les résultats récents de double ponctuation reproduisent ce risque sous une autre forme.
- [0136](0136.md) un réseau plus large et plus longtemps entraîné peut comprimer la correction au point de ne changer **aucune** décision. Il faut vérifier l’amplitude effective de la correction et pas seulement les paramètres du réseau.

**Prochain test discriminant :** à mêmes origines et modèle de base gelé, séparer le niveau de calibration du score (intercept/niveau), forme (contraste centré appris en TRAIN) et nouvel état (correction nulle quand il n’émet pas). Comparer au témoin à cadence/masque/amplitude égaux et publier le rappel des deux classes. Pour un routeur, surveiller à la fois un classement d’erreurs dans chaque bloc et l’amélioration finale de la BA avec repli.

## 3. Préserver la vraie nouveauté de source, de temps et de représentation

- [0134](0134.md) VENUECHANCE double presque l’accord vs même heure/date différente (53,05 vs 27,61 %), mais VENUEINVARIANT et VENUEGLYPH ne transforment pas l’accord en meilleure direction. Une autre place n’est pas automatiquement un autre signal.
- [0136](0136.md) factoriser le token monde réduit la rareté des tuples et remonte la couverture jusqu’à ≈100 %, sans battre le petit bloc BTC ; le sous-signal à rechercher est l’innovation hors histoire propre, pas le prochain token complet. WORLDBLOCK a le mérite d’utiliser une réception ZMQ historique, mais un compteur de rythme à ce seul nœud n’a pas aidé.
- [0132](0132.md) publication, confirmation et réception ne coïncident pas nécessairement. Une réanalyse, un identifiant inchangé ou un fichier étiqueté aujourd’hui ne prouve pas l’accès ancien. [0137](0137.md) montre aussi la redondance algébrique : la coupe disjointe est forcée pour les trous courts ; l’orientation opposée se reconstruit avec deux champs. Un témoin qui ne modifie rien n’est pas un vrai témoin.

**Priorité issue de ce lot.** Ne pas arrêter les grammaires originales, mais choisir d’abord un test où une nouvelle source *peut raisonnablement corriger d’autres cas*, puis prouver son heure de disponibilité et son indépendance effective du socle. À J+1, comparer un état macro de première édition au même état retardé et au calendrier sans contenu ; à H+1, qualifier les observations qui ne peuvent pas être reconstruites des mêmes bougies. Dans chaque cas, préspécifier un lot indépendant pour toute confirmation à 60 %. Les résultats de ce lot exploratoire ne justifient pas de changer CUT ou TWIN.
