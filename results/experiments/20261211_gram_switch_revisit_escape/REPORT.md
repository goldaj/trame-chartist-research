# GRAM · Les deux derniers tokens choisissent entre deux règles de nature différente

La marche suit les lettres signées −2, −1, +1, +2. Règle **échappée** : franchissement d'un seuil de déplacement net ±3. Règle **revisite** : retour à une hauteur quelconque déjà traversée dans le token courant, y compris le départ. Deux lettres au moins, six au plus. À l'ouverture d'un token, choisir revisite si l'efficacité |déplacement net|/variation totale a augmenté entre les deux derniers tokens clos ; sinon échappée. Le choix reste fixe jusqu'à fermeture. Les comparaisons d'efficacité sont exactes par produits croisés. Aucun retour sur les coupes précédentes.

## Contrôle synthétique

65 536 suites de huit lettres : toutes les frontières sont stables sur leurs préfixes. 3 880 scènes diffèrent de l'échappée fixe à froid ; la revisite fixe produit toujours une autre suite de frontières à cette longueur. À chaud (40 000 lettres IID, graine 5159, retrait des 128 premiers tokens) : 5 684 échappées et 5 071 revisites, soit 47,15 % de revisites. Même dernier ratio 1/2, mais ratio antérieur 0 ou 1 : sur +1,−1,+1,+1,+1, première coupe à deux ou à cinq lettres respectivement.

## Préparation du rejeu

Même grille, masque commun après échauffement, réinitialisation aux trous, t−3 h ou t−2 jours selon horizon. Contrôles : chaque règle fixe, choix par dernier ratio seulement, alternance fixe, tirage indépendant à la proportion TRAIN. En ablation : durée et âge seuls ; témoins d'échelles inchangées. Ce choix porte sur **la condition** de fermeture et non sur les paramètres d'une seule règle. Aucun signal directionnel revendiqué. Deux replays identiques.

[Code](../../../research/trame_parallel/gram_switch_revisit_escape.py) · [Métriques](metrics.json).
