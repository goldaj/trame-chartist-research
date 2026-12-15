# H+1 — Le mot prix-volume change avec l’ordre sans mieux prévoir
Une pile annule seulement les lettres adjacentes opposées de même famille. Le premier résidu distingue l’ordre d’environ la moitié des fenêtres : **4 346 et 4 404 tokens** changent en inversant les heures. Il s’agit d’un changement de représentation, pas d’une amélioration du score.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Pile en ordre réel | 56,305 % | 53,787 % |
| Pile en ordre inversé | 56,528 % | 53,894 % |
| Contrôle sans ordre | 56,182 % | 53,727 % |

17 520 origines communes, fenêtre 30 j, même seuil natif. L’ordre réel perd contre CUT et l’inversion dans les deux lots ; son Brier n’est pas significativement meilleur dans les comparaisons par mois. Le gain contre le témoin sans ordre ne suffit donc pas à attribuer un signal au véritable ordre des données.

Empreintes et mutation de réponse future vérifiées ; le commutateur synthétique survit dans la pile mais pas après l’addition libre. Rejeu un fil sous verrou H1 : `PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
