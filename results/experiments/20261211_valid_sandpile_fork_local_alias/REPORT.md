# La fourche d’avalanche est un état local d’occupation

Égalité sur les 64 transitions stables et les 65536 mots. Une fourche se produit exactement si le dépôt tombe sur une case pleine dont les **deux voisins** sont pleins (4 transitions). La vague unique correspond à une case pleine dont les voisins existants sont vides (12 transitions). La stabilisation en série reproduit exactement l’occupation finale, l’effort total et les flux de bords.

Conséquence : la frontière se calcule sans simuler les vagues, par table de transition à 16 états. Retirer la garde d’une vague unique modifie 19392 frontières, donc cette histoire n’est pas constante. Le nombre de vagues peut être conservé comme champ, mais la fourche et le motif local ne sont pas deux grammaires. [SANDPILE historique](../20261206_s3r_d1_sandpile/REPORT.md) est la même famille de dynamique, avec d’autres champs et un agrégat quotidien. Aucun score BTC.
