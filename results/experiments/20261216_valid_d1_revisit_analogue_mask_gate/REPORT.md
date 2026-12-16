# VALID — À J+1, le motif de désaccord seul ne suffit pas pour viser 60 %

Chaque expert peut conserver ou contredire TWIN. Il y a sept motifs de désaccord non vide pour trois experts. On mesure deux plafonds : un arbitre libre avec les réponses de chaque jour, et un arbitre fixé par motif après avoir vu toutes les réponses du lot. Ce deuxième plafond ne borne que les règles fixes qui ne connaissent **que** les trois votes, sans autre contexte.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Vote majoritaire | 58,567 % | 53,477 % |
| Mémoire en ligne des 15 réponses du même motif | 58,094 % | 52,086 % |
| Oracle par motif fixe | 62,544 % | **56,246 %** |
| Oracle libre par jour | 77,118 % | 71,263 % |

La mémoire commence vide en janvier 2020 et se poursuit sans interruption en 2021. Elle change de décision n’importe quel jour si au moins sept précédents identiques sont clos et que leurs réparations dominent. En 2021, chaque motif actif a déjà les sept réponses minimales, mais la règle fait **16 réparations et 29 dégâts**. Il ne suffit donc pas d’attendre plus de réponses pour les mêmes votes. À cette résolution, même choisir rétrospectivement les bons motifs annuels ne permet pas de viser 60 % en 2021. Le prochain essai devrait ajouter une information causale qui différencie des jours au vote identique, plutôt qu’augmenter seulement la mémoire de vote.

[Protocole](PROTOCOL.md) · [Calcul](check.py) · [Agrégats](metrics.json). `python check.py oracle.py returns.py analog.py parent.py base.py`. Mutation des réponses vérifiée ; aucun score confirmatoire, réserve fermée.
