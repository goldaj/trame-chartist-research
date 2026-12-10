# WORLD · Déduire l’âge grossier du compte au quart d’heure

Sur les **7 639** heures de GAPALIAS, le dernier quart non vide donne exactement la classe de l’âge final (moins de 15 minutes, entre 15 et 30, ou 30 ou plus). Les bornes sont fermées à droite pour les comptages : un bloc à t−15 min n’est pas dans le dernier quart. L’âge grossier n’ajoute donc **aucune information** si les quatre comptes sont déjà présents. Le garder séparément fausserait le crédit donné à la reconstruction de champs distincts.

Même l’âge exact ne détermine pas le plus long silence : les deux fixtures donnent un mot de silence différent avec comptes et dernier instant identiques. Dans la bande, ajouter l’âge exact monte à 7 488 clés pour 7 639 heures : malgré cette fragmentation, 25 classes restent irréconciliables. Ce faible nombre ne justifie pas une estimation hors corpus. Garder le silence maximal comme champ distinct, sans réécrire les anciens tokens.

Rejouer : `PYTHONPATH=. python research/trame_parallel/world_chain_derived_age.py`. Deux sorties identiques. Aucun fit ni résultat de direction.
