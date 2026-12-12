# H+1 : amincir le témoin rapproche sa cadence, sans l’apparier assez

[Protocole](PROTOCOL.md) · [Code](check.py) · [Analyseur parent](../20261212_h1_peak_pair_order/check.py). **43 824 heures Bitstamp** 2017–21 ; taux appris avant 2017, sel gelé. Un événement permuté est gardé suivant son côté, son quart du jour et un hachage du timestamp. Aucun total imposé sur MONITOR.

| Critère | Permuté brut | Permuté aminci | Limite |
|---|---:|---:|---:|
| Nombre vs 5 858 fermetures | +43,91 % | −4,10 % | ±10 % |
| Part côté supérieur | +0,819 pt | +0,332 pt | ±3 pt |
| Variation totale des espacements | 0,2288 | **0,1052** | ≤0,1000 |
| Jaccard des frontières | 20,89 % | 16,93 % | <40 % |

Le nombre et les côtés passent, **les espacements échouent** : les intervalles jusqu’à 3 h font encore 26,49 % chez le témoin contre 19,53 % chez le candidat. Ne pas arrondir le critère à 0,10 ni choisir un autre sel après lecture. La conclusion est de ne pas lancer ce fit sous ce protocole. Une horloge à aléa conditionné par l’âge ou un témoin qui conserve les longueurs et retire seulement la lettre seront des tests différents, à enregistrer séparément.

Contrôles préfixe et sous-ensemble réussis. Rejeu : copier l’analyseur parent près du script comme `parent.py`, lancer depuis la racine du cache avec `PYTHONPATH=. python chemin/check.py`. Aucun prix ou cas publié, aucune cible lue pour l’analyse et aucune réserve ouverte.
