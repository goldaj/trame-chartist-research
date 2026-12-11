# H1-1206 · Regret du routage à deux curseurs

La règle ferme au premier coût glouton supérieur au minimum du préfixe, après une première solution gloutonne optimale de coût positif. L’optimum ne lit que les lettres déjà reçues ; il n’injecte aucune décision future.

- **55,650 % contre 55,714 % CUT** sur 43 800 origines, écart −0,064 point, IC mensuel 95 % [−0,156 ; +0,035]. Brier 0,245647 contre 0,245642 ; 14 029 clôtures et 364 décisions modifiées.
- Durée seule **55,657 %**, premier regret sans garde **55,705 %**, alternance **55,702 %**, ordre inverse **55,726 %**. Exclure les fermetures précédées d’une égalité donne **55,738 %** brut, variante exploratoire non confirmée. Départage opposé **55,685 %**.
- Aucune valeur prédictive démontrée. Bitstamp pré-2022, réserve fermée, fixtures exhaustives et double rejeu CPU exact. Aucun prix ou pronostic individuel publié.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/two_cursor_regret_h1_1206.py) · [Mesures](metrics.json).
