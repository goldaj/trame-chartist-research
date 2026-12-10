# VALID · Afficher 60 % n’est pas encore démontrer 60 %
Pour confirmer l’objectif, il faut que la borne inférieure unilatérale à 95 % atteigne 60 %, pas seulement le score affiché. Voici une mesure indicative de la marge au-dessus de 60 % requise selon la durée, en simulant la variabilité historique de CUT et TWIN. Les plages ci-dessous couvrent les trois longueurs de blocs (1, 3 et 6 mois), sans en sélectionner une.

| Durée du lot indépendant simulé | Score H+1 indicatif | Score J+1 indicatif |
|---:|---:|---:|
| 6 mois | 61,78–62,92 % | 65,65–66,39 % |
| 12 mois | 61,22–62,20 % | 63,70–64,17 % |
| 24 mois | 60,90–61,50 % | 62,53–62,95 % |
| 60 mois | 60,55–60,98 % | 61,51–61,85 % |

Ces chiffres n'impliquent pas qu'un candidat existe. Si la variabilité se transporte au nouveau lot, 12 mois demanderaient plutôt **61,86–63,33 % H+1** et **65,42–66,22 % J+1** de performance hypothétique pour avoir une chance de confirmation d'environ 80 % dans ce scénario. Leur intérêt est de planifier un lot d'avance et de ne pas réexaminer le résultat chaque mois. Limites : calibration sur cinq ans de deux références sous les 60 %, bascule de régime non modélisée, bootstrap circulaire et translation des erreurs non garantis pour un modèle nouveau. Le score de référence historique n'est pas réestimé et la réserve reste fermée. Il ne s'agit pas d'une recommandation de taille définitive ni d'un test confirmatoire.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_confirm_margin.py) · [Grille et empreintes](metrics.json). Deux exécutions identiques, sans réentraînement et sans fichier par cas publié. Reproduire en passant, dans cet ordre, les deux archives privées produites par H1-939 et D1-854, sur un fil CPU.
