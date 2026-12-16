# GRAM — Une révision et un chiffre neuf peuvent raconter des choses opposées

Dans 729 triplets synthétiques de niveaux ancien/révisé/nouveau, on compare le changement net depuis l’édition précédente et la variation économique calculée entre les deux périodes telles que connues dans la nouvelle édition.

- Le signe net contredit la variation sur nouvelle base dans **168 cas (23,05 %)** ; dans **72** autres, il est nul et masque une variation.
- Dans **72** cas, seul l’ancien niveau est corrigé : la nouvelle période n’ajoute aucune variation sur la base de cette édition.
- Lire les lignes dans un ordre ou l’autre ne change jamais le jeton typé ; émettre séparément la correction chaque fois qu’elle existe ajouterait **648 observations artificielles** au banc.

Exemple : ancien 0, ancien corrigé 2, nouveau 1. Le mouvement depuis la dernière publication est positif mais la variation entre périodes au sein de la nouvelle édition est négative. Les deux sont des informations valides après la publication, pas deux instants de marché. Représenter l’événement avec deux champs (révision et changement) conservés sous un même identifiant de source, sans créer un exemple de réponse entre les deux. N’émettre atomiquement que si la provenance indique un lot réellement indivisible. Aucune conclusion de prédiction : grille uniforme de test.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json).
