# VALID · Écart cardinal et croisements minimaux

Contrôle indépendant de [GRAM](../20261211_gram_laminar_pairing_gap/REPORT.md) en énumérant les ensembles possibles d'arêtes à extrémités distinctes. Maximum total et maximum sans croisement concordent sur 65 536 mots. Deux replays identiques.

- La première perte est toujours **une paire** (5 952/5 952). En ajoutant une lettre, chacun des deux maxima peut seulement rester fixe ou augmenter de 1 : supprimer l'arête du nouveau sommet suffit pour retrouver un appariement admissible à l'étape précédente. Avant la première perte ils coïncident. Aucun intérêt à stocker les deux comptes plutôt qu'un seul sur le masque.
- **La quantité minimale de croisements** entre toutes les solutions de taille maximale est différente : un croisement pour 5 752 fermetures, deux pour 198, trois pour 2. Pour 00223110 à n=8, maximum 3 paires, 2 sans croisement et **deux** croisements nécessaires pour conserver les trois. Le champ enrichi n'est actif au-delà du cas minimal que dans 3,36 % des fermetures synthétiques ; exiger support TRAIN suffisant pour comparer ce résidu, sinon seulement publier la couverture.

Témoins au même masque : durée, nombre de paires, dernière lettre. [Code](../../../research/trame_parallel/valid_laminar_pairing_gap.py) · [Métriques](metrics.json). Aucun fit BTC.
