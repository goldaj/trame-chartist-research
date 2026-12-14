# H+1 · Le centrage déplace les probabilités ouvertes, mais pas les décisions

Le [pilote tresse](../20261214_h1_reversal_braid_first_market/REPORT.md) est reproduit sur les **8 760 heures 2021**. Le centrage TRAIN modifie les probabilités CUT sur **3 920 heures à tresse ouverte (44,75 %)**, mais ne change **aucune** direction sur ces heures. Avec l'ancrage à zéro, les 3 920 probabilités ouvertes restent exactement celles de CUT.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT | 53,807 % | 0,24822047 | — |
| Tresse pondérée, centrée | 53,749 % | 0,24824110 | 16 / 21 |
| Tresse pondérée, ancrée à zéro | 53,749 % | 0,24824129 | 16 / 21 |
| Signe fermé, sans pondération de durée, ancré à zéro | 53,738 % | 0,24826606 | 45 / 51 |

Ici le mauvais score directionnel ne vient pas d'une modification des segments ouverts. Le signe simple double largement les changements mais ne choisit pas mieux les corrections. Pas de promotion. Un centrage ordinaire ferait néanmoins mentir une garantie « probabilité inchangée quand la règle ne s'applique pas ». Ce point mérite le même test à J+1 où l'écart exploratoire au repère était positif. Train sur 8 758 origines 2020, assertions de restauration du repère et trous contrôlés, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
