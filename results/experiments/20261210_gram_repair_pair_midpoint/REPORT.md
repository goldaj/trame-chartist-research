# GRAM — la distance d’une paire n’identifie pas où elle se trouve

`−0+−+−+` et `−+−+−0+` ont mêmes extrémités, comptes et fermeture unique au pas 7. Le moment et la distance ordonnée de correction valent **4** dans les deux mots ; mais la paire est centrée au pas **3** dans le premier et **5** dans le second. Le milieu est donc récupérable et non redondant par rapport aux champs déjà testés. Ce n'est pas encore un signal.

Deux replays sur **88 533** mots, 8 974 fermetures uniques, signe opposé conservant le milieu. [Protocole avant test](https://github.com/goldaj/trame-chartist-research/commit/df1a15fefe15552be01f7b2f70ea16f26dfd4a58). Pour un futur essai, ablation au même masque et à même frontière plutôt que modifier à nouveau la durée.
