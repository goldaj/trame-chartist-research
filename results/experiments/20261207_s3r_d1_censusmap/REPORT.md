# D1-186 CENSUSMAP — combien d'idées ont réellement été essayées ?

[Protocole](../../../research/s3r_d1/PROTOCOL_186_CENSUSMAP.md) · [Compteur et fixture](../../../research/s3r_d1/censusmap_d1_186.cjs) · [Métriques](metrics.json) · [Index figé](https://github.com/goldaj/trame-chartist-research/blob/9a6316855ed332c3edcf4afec1c2d91d8e046d95/results/README.md)

Sur cet instantané, **445 cycles documentés : 260 H1 et 185 D1**, numéros continus et chemins distincts dans chaque série. Sont compris des pilotes, témoins, audits et qualifications de données qui ne sont pas autant de nouvelles grammaires ; ce nombre ne prétend pas compter tous les essais individuels.

Exemple : les cycles H1-97 et H1-209 portent tous deux le nom HARMONIC et ne décrivent pas la même transformation. Le premier compare des courbures correspondantes, le second le temps entre des accents de prix. Les collisions de titres sont consignées dans le JSON, mais un nom différent ne prouve pas davantage une famille distincte. Un rapport peut documenter plusieurs grammaires ou plusieurs réglages du même encodeur.

Une autre mesure, sur des sous-ensembles comparables : [CIRCUIT horaire](../20261207_s3r_exotic_circuit/REPORT.md) a compté **617 séquences de décisions distinctes** parmi 1 131 vecteurs et 163 archives ; [CENTURY quotidien](../20261206_s3r_d1_century/REPORT.md) a compté **293 profils distincts** parmi 582 vecteurs et 78 archives compatibles plus référence. Ces nombres incluent les témoins ; ils ne sont ni additionnables aux cycles ni des comptes de grammaires.

Pour un recensement strict, attribuer un identifiant à la description canonique : données autorisées au temps t, transformation, fenêtres, quantification, composition du token. Enregistrer rôle principal ou témoin séparément ; versionner l'apprentissage, les paramètres, les seuils et le lot en clés distinctes. Un replay n'ajoute pas une entrée ; un modèle différent réutilisant exactement le même token compte comme une autre évaluation. N'affirmer une identité sémantique qu'après examen de la représentation et de ses invariants, pas d'après le nom ou le score.

Fixture : liens groupés, numéro non rembourré et trou, collision, séparation d'horizon et exclusion XV. Double exécution identique sur le contenu figé. Rejouer `node research/s3r_d1/censusmap_d1_186.cjs results/README.md` depuis l'instantané indiqué. Aucun score prédictif ni accès aux réserves.
