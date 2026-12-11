# H1-1202 · Première inversion résiduelle en pile

Le premier préfixe dont la sortie de pile a exactement une inversion définit la frontière. Le contrôle VALID montre que cette règle est identique à la première réparation au second passage ; on ne les compte qu’une fois. On note la position et l’écart de classes de l’inversion.

- **55,713 % contre 55,714 % CUT** sur 43 800 origines, écart −0,001 point, IC mensuel 95 % [−0,101 ; +0,102]. Brier 0,245645 contre 0,245642 ; 23 326 clôtures et 327 décisions changées.
- Durée seule **55,713 %**, premier incident **55,649 %**, histogramme **55,720 %**, ordre inverse **55,658 %**, entraînement remontant à 2012 **55,384 %**. Le contrôle quatre classes et la fermeture restent causaux ; aucune amélioration prédictive démontrée.
- Les variantes `joint_long` et `sign_cut_long` sont un seul témoin. Aucun prix ni pronostic par cas publié.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/stack_residual_inversion_h1_1202.py) · [Mesures](metrics.json). Fixtures exhaustives et double rejeu CPU exact. Bitstamp pré-2022, réserve 2022–26 fermée.
