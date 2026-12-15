# GRAM : deux bits préservent mieux l’occupation de la forme que l’ordre des extrema

Énumération exhaustive de 6 561 mots synthétiques de huit pas, avec la somme finale identique comme champ commun. La corde relie le départ à l’arrivée du bloc. Un chemin est compté comme exactement reconstruit pour une interrogation seulement si tous les chemins donnant le même token répondent pareil.

| Champ ajouté (2 bits maximum) | Deux côtés visités | Premier côté | Plus grande excursion | Signe de l’aire |
|---|---:|---:|---:|---:|
| Signe de l’aire | 166 | 42 | 167 | 6 561 |
| Présence par côté | 6 561 | 2 107 | 2 095 | 2 095 |
| Présence aux instants pairs | 2 568 | 92 | 1 098 | 670 |
| Ordre des extrema | 6 561 | 55 | 3 | 3 |

Le masque complet et l’ordre indiquent directement si les deux côtés sont visités ; leur comparaison utile porte sur les trois autres questions. Le masque complet en résout davantage dans ce dispositif. L’ordre fusionne tous les cas à une seule excursion en un code, ce qui explique sa perte du côté même si l’axe opposé n’est jamais touché. Le masque échantillonné diffère du masque complet pour 1 934 mots (29,48 %), car une excursion peut tenir entre deux lectures ; ce chiffre est une propriété des fixtures, pas une fréquence de marché. Un masque d’occupation ne peut pas remplacer les extrema pour une tâche qui demande leur ordre. Le signe de l’aire reste exact seulement lorsqu’il est enregistré comme tel. Chaque compteur mesure une propriété du mot clos, jamais une prédiction.

[Protocole](PROTOCOL.md), [fixtures et code](check.js) (`node check.js`), [métriques et contre-exemples](metrics.json). Réflexion et renversement des pas testés exhaustivement ; aucune donnée de marché ni réserve ouverte. Pour un futur essai causal, libérer ce token seulement à la clôture du bloc et comparer à prix, durée et budget égaux.
