# GRAM — Un alphabet plus grossier fait monter l’exact sans mieux prévoir
Sur **16 384 suites synthétiques** indépendantes de sept mouvements, les quatre méthodes émettent la même prévision (signe et amplitude précédents). Seule la règle qui décide si elle publie un token détaillé ou seulement le signe change.

| Alphabet | Part des tokens fusionnés | Exact dans l’alphabet émis | Exact sur quatre mots communs | Direction |
|---|---:|---:|---:|---:|
| Fixe, quatre mots | 0 % | 25 % | 25 % | 50 % |
| Adaptatif causal après deux signes égaux | 50 % | **37,5 %** | 25 % | 50 % |
| Horloge à 50 % | 50 % | **37,5 %** | 25 % | 50 % |
| Témoin non causal qui consulte la réponse | 50 % | 50 % | 25 % | 50 % |

Aucune des **245 760** altérations testées sur la suite ne change l’alphabet choisi avant la réponse par les méthodes causales. Le +12,5 points sur le token vient uniquement de la suppression d'information ; à taux de fusion égal, voir la réponse ajoute artificiellement 12,5 points de plus. **Une grammaire dynamique reste pertinente à tester**, mais comparer sur une cible commune, publier la couverture du vocabulaire et figer l’alphabet de notation avant chaque réponse. Aucun score de marché.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Résultats](results.json).
