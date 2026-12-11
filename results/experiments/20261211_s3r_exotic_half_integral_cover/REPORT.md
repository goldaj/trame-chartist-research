# H1-1201 · Écart de couverture à demi-poids

Chaque lettre du mot déplace une marche de cinq phases et ajoute une arête. La première couverture à demi-poids moins chère que toute couverture binaire clôt le token. Le test GRAM a montré que la règle n’est pas assimilable à « premier cycle impair ».

- **55,690 %** contre **55,714 % CUT** sur 43 800 origines. Écart −0,024 point, IC mensuel 95 % [−0,115 ; +0,068]. Brier 0,245643 contre 0,245642 ; 321 décisions changées.
- 21 392 clôtures ; à frontières identiques la durée seule donne **55,692 %**, sans écart le bras conserve les mêmes décisions à l'échelle de la métrique agrégée. Le témoin premier cycle impair donne 55,742 %, valeur descriptive, pas un gain vérifié.
- Conclusion : vraie frontière de découpage, mais aucune valeur prédictive démontrée. Pas d’ouverture de la période réservée.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/half_integral_cover_h1_1201.py) · [Mesures](metrics.json). Fixtures 65 536 mots et deux relectures CPU monofil exactes. Empreintes du code, des bougies Bitstamp et de CUT dans les mesures ; aucun prix ni pronostic individuel publié.
