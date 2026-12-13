# VALID · Les quorums multi-échelles peuvent rester un seul seuil brut

Pour une largeur entière w, écris l’étendue Δ = qw + s avec 0 ≤ s < w. Parmi toutes les phases, **s** voient q+1 cases d'écart et w−s en voient q. Un quorum de **r** phases au seuil de **k** cases équivaut donc à **Δ ≥ (k−1)w+r**. Une conjonction de plusieurs quorums équivaut au maximum des seuils bruts, une disjonction au minimum. La première date est la même tant que le même maximum et minimum causaux alimentent toutes les grilles ; ce n’est plus l’argument si les grilles observent des fenêtres, sources ou délais différents.

Contrôle direct : **175 175** configurations d’étendue, **1 226 225** seuils et **104 976** comparaisons de coupes sur trajectoires ternaires, aucune différence. Si les phases ne sont pas complètes, le témoin change : largeur 4, seuil 2 cases, phases {0,2}, les intervalles [0,5] et [1,6] ont tous deux une étendue 5 mais ne qualifient respectivement aucune puis une phase. Cette différence est sensible à la translation du niveau, pas une preuve d’une information multi-échelle.

Éviter une campagne de seuils entre grilles redondantes. Pour tester une fusion qui ajoute vraiment de l'information, changer une horloge ou une source et garder les témoins bruts correspondants. Aucun score, fit ni réserve. [Protocole](PROTOCOL.md) · [Code](fixture.cjs) · [Mesures](metrics.json).
