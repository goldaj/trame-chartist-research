# GRAM — Changer la clôture évaluée après coup peut faire passer le hasard au-dessus de 60 %
On énumère 6 561 parcours futurs synthétiques et une prévision indépendante de la trajectoire, choisie à pile ou face. Trois durées sont possibles : 2, 4 et 8 pas. Le choix causal utilise une lettre du passé indépendante ; le faux oracle laisse la prévision inchangée mais choisit la clôture **après** avoir vu les trois réponses.

| Cible | Durée fixée avant de voir la suite | Clôture choisie après coup |
|---|---:|---:|
| Direction du déplacement cumulé | 50,00 % | **69,28 %** |
| Direction du seul dernier pas | 50,00 % | **83,33 %** |

Exemple : les quatre premiers pas +1, 0, −1, −1 mènent à une hausse après deux pas et une baisse après quatre. Il suffit de déplacer la date évaluée pour déclarer juste l’une ou l’autre prévision, sans mieux prédire. Sur les déplacements cumulés, 2 530 parcours changent ainsi de label selon la clôture. Le calcul du faux oracle est exactement 50 % plus la moitié de cette fraction.

**Règle pour TRAME** : une grammaire a le droit de changer ses frontières, et le sélecteur d’algorithme a le droit de changer toutes les heures ou tous les jours. En revanche, la comparaison CUT/TWIN doit conserver la même cible H+1/J+1. Une vraie prévision à horizon variable peut se mesurer séparément si l’horizon admissible est fixé sans information future. Ce banc ne mesure aucune performance de marché. [Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](metrics.json).
