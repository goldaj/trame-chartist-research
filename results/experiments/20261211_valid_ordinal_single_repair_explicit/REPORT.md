# Le minimum passe exactement de un à deux effacements

Retirer explicitement chaque lettre confirme l’intersection des occurrences sur **393 216 préfixes**. On retrouve **4 586 fermetures**, dont 220 sans deux occurrences disjointes. Sans le garde-fou « aucun motif adjacent », 13 203 mots auraient fermé.

**Deux effacements suffisent à la première perte de réparation.** La dernière lettre est dans toute nouvelle occurrence. La supprimer puis supprimer l’ancienne lettre réparatrice élimine donc tous les motifs. Le minimum est au moins deux par définition et exactement deux par cette construction ; les 4 586 fermetures le confirment. Inutile de donner au modèle un champ « nombre minimal d’effacements » s’il est constant à la fermeture. Pas de score BTC.