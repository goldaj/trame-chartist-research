# GRAM — La phase du regroupement peut retarder un certificat

La première clôture robuste à une phase inconnue est la plus tardive des clôtures certaines de toutes les phases admissibles, et n’existe pas à l’horizon si une phase n’a pas émis. C’est une règle causale : chaque phase est monotone dans les groupes déjà fermés. Une phase choisie après coup ne remplace pas ce certificat.

**Test négatif à ne pas surinterpréter :** parmi 4 000 flux clairsemés et regroupement par cinq, aucun ne franchit le seuil prédéfini de dix alternances certaines, même avec la phase fixe. On ne peut donc pas mesurer le coût de la phase inconnue sous cette distribution. L’absence de cas n’est ni une mesure d’égalité des phases ni un motif pour abaisser le seuil a posteriori.

**Vérifications.** À horizon commun, fusionner des groupes alignés élargit l’intervalle d’alternances obtenu, puisqu’on abandonne des contraintes d’ordre. Ce test passe sur les 4 000 flux. L’altération des signes strictement futurs ne change aucun certificat à t=24. Un contrôle positif déterministe ajouté pour vérifier le mécanisme (hors échantillon aléatoire) donne clôtures [54, 55, 56, 52, 53] ; la phase fixe 0 émet à 54 et le certificat commun à 56. Ce n'est pas une latence de marché.

Gel `b460cbc869bb66b0537733a43525c943d3865726`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py` (NumPy). Aucune cible BTC.
