# GRAM · La durée latente aide quand les régimes ont une durée prévisible, pas sinon

| Générateur fictif | Exactitude : bascule constante → durée latente | Brier : bascule constante → durée latente |
|---|---:|---:|
| Durées fixes de 16 | 67,42 % → **71,94 %** | 0,21563 → **0,19532** |
| Durées uniformes de 8 à 24 | 67,28 % → **70,48 %** | 0,21595 → **0,20197** |
| Durées géométriques de moyenne 16 | **69,21 %** → 61,72 % | **0,20884** → 0,24041 |
| Bruit sans régime | 49,98 % → 49,66 % | **0,27915** → 0,28602 |

Le filtre estime l’âge des deux grammaires à partir des réponses déjà closes. Il ne voit ni la durée réelle, ni l’âge du marché, ni la prochaine réponse. Dans les trois premières émissions d’une nouvelle phase, il réduit le retard de détection : de **37,77 % à 48,05 %** en durée fixe, et de **38,47 % à 50,68 %** en durée uniforme. Mais il « attend » des changements qui ne viennent pas lorsque les durées sont géométriques : sur les autres émissions de ce générateur, l’exactitude y passe de 75,05 % à 64,40 %. Sur le bruit, le repère à 0,5 reste meilleur en Brier (0,25).

Le témoin à 48 états mais risque constant reproduit la probabilité du filtre à deux états à moins de 9 × 10⁻¹⁶ près ; ce n’est donc pas le nombre d’états seul qui améliore les deux premiers scénarios. Les 384 mutations du futur respectent les prévisions antérieures et à la coupure. Le prochain test utile est de chercher une durée prévisible sur données nouvelles, avant d’imposer cette mécanique à une courbe réelle. Aucun résultat de marché.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Chiffres](results.json).
