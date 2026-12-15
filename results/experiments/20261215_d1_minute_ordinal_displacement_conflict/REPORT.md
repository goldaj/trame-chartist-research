# J+1 — Le vote des minutes ne bat pas le même vote horaire
Le vote ordinal compte les clôtures montantes et descendantes, puis se compare au signe du déplacement de la journée. L’agrégation horaire utilise exactement les mêmes minutes et les mêmes jours ; répéter artificiellement un vote horaire 60 fois ne change pas son signe. L’archive épinglée donne 708 dates initiales d’apprentissage et tous les jours des deux lots.

| Précision directionnelle équilibrée | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Déplacement seul | 57,765 % | 51,751 % |
| Conflit vote M1 / déplacement | 56,817 % | 51,417 % |
| Conflit vote H1 / déplacement | **58,647 %** | 51,738 % |

Le changement de résolution produit **163 puis 174 tokens distincts du témoin** sur les mêmes jours (44,5 % puis 47,7 % des cas), sans améliorer ce modèle. Le Brier M1 est moins bon que celui du témoin horaire les deux années ; en 2021 il se dégrade par rapport à TWIN avec un intervalle par mois excluant zéro. Le gain exploratoire H1 de 2020 s’inverse en 2021, donc il ne confirme ni changement de résolution, ni gain de direction reproductible.

Empreintes M1 2018–21 dans le code, journées UTC complètes sans interpolation, mutation de réponse future vérifiée, une seule estimation après chaque réponse admissible. Rejeu un fil sous verrou D1 : `PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
