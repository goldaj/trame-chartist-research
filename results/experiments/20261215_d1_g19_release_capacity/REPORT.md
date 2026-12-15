# J+1 · Les dates G.19 ne concentrent pas davantage les erreurs de TWIN

Sur les **364 jours BTC de 2021**, TWIN fait **55,84 %**. Si un arbitre connaissait les réponses et ne corrigeait que les premiers jours après chaque publication de crédit, voici les plafonds. Le déplacement de tout le calendrier de sept jours permet de distinguer couverture et intérêt du jour d'annonce.

| Fenêtre après annonce | Origines | Plafond sur les vraies dates | Plafond si décalé de 7 jours |
|---|---:|---:|---:|
| 1 jour | 10 | 57,19 % | 56,64 % |
| 3 jours | 30 | 59,64 % | 59,70 % |
| 7 jours | 70 | 63,75 % | 64,11 % |

Le plafond à sept jours dépasse 60 % parce que 70 jours donnent davantage d'occasions ; le témoin en offre autant, avec un peu plus d'erreurs accessibles. Sur les vraies dates, il faudrait récupérer **52,6 % de cette masse d'erreurs sans en créer aucune**. On ne sait pas le faire et le test n'entraîne aucun modèle. Les dix publications ne sont pas 70 observations macro indépendantes.

En remplaçant le différentiel initial entre crédit renouvelable et non renouvelable par celui de la dernière révision du lot, on réétiquetterait **21 jours sur 70**. Ce contrefactuel ne sert qu'à détecter une fuite potentielle ; il n'entre dans aucune prévision. Première origine après chaque publication au minuit UTC suivant. Aucune réserve ni prix consulté. Rejeu `python check.py <métriques des dix millésimes G.19> <prédictions TWIN>`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).