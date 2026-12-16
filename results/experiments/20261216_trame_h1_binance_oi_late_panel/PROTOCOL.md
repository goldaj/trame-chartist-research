# BTC H+1 : intérêt ouvert sur un panel tardif

Protocole prospectif avant lecture des valeurs ou des labels. Le [premier panel](../20261216_trame_h1_binance_oi_quantity/REPORT.md) a échoué à l’étape de couverture avant calcul. Celui-ci est une nouvelle expérience, pas un remplacement silencieux. Les seules vérifications antérieures du support nouveau ont porté sur la disponibilité des fichiers de contrôle, pas leur contenu.

On conserve intégralement [la procédure et les règles de qualification](../20261216_trame_h1_binance_oi_quantity/PROTOCOL.md), y compris le seuil minimal de 4 jours par groupe, les bras 60/90 minutes, témoins prix/volume et permuté, plafonnement de ±0,20 logit et la réserve fermée. Seule la grille temporelle change :
 
- TRAIN : 8, 15 et 22 octobre et novembre 2020.
- MONITOR : 5, 8, 11, 15, 19 et 22 décembre 2020 ; mêmes jours de mai 2021.
- Maximum 36 archives ZIP plus fichiers de contrôle. Tirage du témoin au sein de chacun des trois groupes TRAIN, décembre et mai, par permutation de journées complètes à heure UTC identique, graine 1216. Pas d’imputation de journées en cas d’absence, pas d’autre changement du modèle ou des critères.

Il s’agit toujours d’une simulation de délai documentaire, non d’une heure effective de réception. Aucun examen de 2022–2026. Si un groupe est sous le seuil de couverture, publier seulement le diagnostic de couverture.