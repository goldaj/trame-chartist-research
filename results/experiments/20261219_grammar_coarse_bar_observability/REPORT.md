# Première excursion : ce que conserve une bougie grossière
[Protocole](PROTOCOL.md) · `node gate.js` · deux exécutions identiques.
| Observation | Groupes distincts | Ambigus | Trajectoires identifiables |
|---|---:|---:|---:|
| OHLC et volume | 50 | 0 | 729/729 |
| Avec les trois premiers pas | 285 | 0 | 729/729 |

Le décodeur majoritaire théorique fait 729/729 dans les deux cas. C'est une propriété de cette fixture, pas un score marché. Si les deux seuils sont atteints, il faut au moins deux pas pour la première excursion et quatre pour la seconde : à six pas, on termine alors exactement au seuil atteint en dernier. Avec un seuil unique, le haut et le bas suffisent déjà. L'ajout d'un préfixe n'améliore donc rien dans cette fixture. Pour tester une perte d'information quand le temps permet un retour au centre, prolonger l'énumération dans un protocole distinct. Aucun score prédictif, aucune lecture de la réserve.
