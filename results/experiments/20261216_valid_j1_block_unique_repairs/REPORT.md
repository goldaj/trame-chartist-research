# VALID · Les blocs contigus n’ajoutent pas de nouvelles corrections de façon reproductible

| Au-delà de TWIN + mode conditionnel | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| Plafond du menu avant ajout, réponses connues | 67,80 % | 65,11 % |
| Déséquilibre simple : nouvelles corrections possibles | 7 | 0 |
| Blocs contigus figés : nouvelles corrections possibles | 9 | 2 |
| Blocs contigus réappris : nouvelles corrections possibles | 7 | 0 |
| Groupes intercalés, témoin réappris : nouvelles corrections possibles | 7 | 0 |

En 2021, le témoin intercalé corrige trois erreurs de TWIN, mais le mode connaît déjà les trois. Le bras contigu réappris ne corrige aucune erreur et en ajoute six s’il remplace directement TWIN. Le bras figé propose deux corrections distinctes, soit **+0,53 point de plafond rétrospectif**, mais crée dix torts lorsqu’il est pris seul. **96,75 %** des témoins appariés font au moins aussi bien que ces deux corrections, à nombre d’activations constant ; en 2020 ils sont **30,83 %** à égaler ou dépasser le gain du même bras. Rien ne distingue solidement ce mécanisme d’un témoin de même taille.

Le menu de départ est **TWIN + mode uniquement**, pas le menu plus large avec vote majoritaire et pics. Ce n’est ni un nouvel arbitre ni un score de prévision. Signaux reconstruits à empreintes et seuils identiques, précontrôle UTC réussi, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json). Entrées dans l’ordre : [blocs](../20261216_d1_block_jackknife_imbalance/check.py), [mode](../20261216_valid_j1_modal_context_router/check.py), [chargeur](../20261216_d1_token_cross_scale/frozen_loader.py). Depuis la racine des données qualifiées : `PYTHONPATH=. python check.py blocs.py mode.py frozen_loader.py`.
