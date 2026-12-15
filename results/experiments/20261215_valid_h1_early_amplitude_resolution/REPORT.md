# VALID H+1 — Le gain d’amplitude historique résiste à l’arrondi de l’entrée

Sur **17 544 heures 2015–16**, mêmes réponses, même prior et même modèle général. Seuls changent les prix déjà observés servant à coder le contexte passé, arrondis sur une grille logarithmique simulée.

| Entrée du contexte | Contextes modifiés | Score d’amplitude | Gain vs fréquence simple |
|---|---:|---:|---:|
| Originale | 0 | 0,16491 | 0,00938 |
| Maillage 1 pt de base | 201 (1,15 %) | 0,16495 | 0,00935 |
| Maillage 10 pts de base | 1 391 (7,93 %) | 0,16516 | 0,00914 |

Le score général reste à 0,17429. À 10 points de base, l'arrondi dégrade légèrement le modèle contextuel (0,00024 en valeur centrale), mais le gain face au modèle simple reste présent (IC [+0,00619 ; +0,01249]). Le maillage fin ne présente pas de différence établie face à l’original. Cela ne valide pas les pas de cotation réels de la place, les changements de version globaux ou le transfert inter-places. Contrôles de couverture exacte et de reproduction réussis ; aucun score de sens ni réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
