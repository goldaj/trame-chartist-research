# GRAM · Deux règles, chacune réclame l’autre

Au départ du segment, ouvrir deux lectures en parallèle : première répétition ou première opposition entre signes consécutifs, en exigeant que la seconde lettre du couple soit forte. Le signe du cumul à leur propre fermeture confirme « répétition » s’il va dans le sens de départ, sinon il confirme « opposition » ; à zéro, la lecture est indéterminée. Chaque lecture se fige dès sa propre clôture. Quand les deux sont résolues, fermer le token externe si **aucune des deux lectures ne confirme sa propre règle**. Ce n’est ni le choix du modèle qui prévoit le mieux, ni un choix rétroactif entre les fermetures : les deux frontières internes sont conservées.

Sur 65 536 mots synthétiques, 3 490 clôtures en contradiction croisée, et 2 918 mots avec deux hypothèses auto-cohérentes, à réserver comme contrôle négatif. `32000000` coupe au quatrième pas et `23000000`, de même histogramme, ne coupe pas. L’ordre inverse modifie 6 796 frontières. Garder les deux délais, l’ordre des clôtures, et le rapport des marges cumulées ; les deux signes des confirmations sont déterminés par le masque et donc redondants. Comparer à « deux lectures résolues » sans contrainte, aux deux lectures auto-cohérentes, à la durée, à l’histogramme et à l’inversion.

Aucune donnée de marché ; rejeu `node research/trame_parallel/gram_route_self_consistency.js`.
