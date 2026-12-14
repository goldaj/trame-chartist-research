# GRAM · Les bornes d’âge se propagent sans énumérer les permutations

Sur **5 184 préfixes** de **1 296 suites**, les deux profils calculés par groupes sont toujours réalisables et encadrent tous les profils énumérés, rang par rang. Au quatrième groupe, **688** suites conservent une ambiguïté. La somme présente un trou dans 156 préfixes : avec trois achats aux dates 1, 2 et 3 puis un paquet de 1 achat/2 ventes à la date 4, la somme des deux dates survivantes vaut **3 ou 5, jamais 4**.

Pourquoi ces bornes restent exactes : le solde de chaque groupe ne dépend pas de son ordre. À signe inchangé, conserver le plus d’anciennes unités revient à en retirer le moins en commençant par les unités compatibles. Le plus jeune profil conserve le plus petit préfixe, complété à la date actuelle. La projection sur un préfixe commun puis le remplissage sont monotones rang par rang ; on peut donc propager conjointement les deux extrêmes atteignables. Un changement de signe réinitialise tous les âges antérieurs. Cette preuve ne suppose ni que les valeurs intérieures sont réalisables, ni un ordre entre dates de réception différent de celui fixé ici. Aucun score de marché.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
