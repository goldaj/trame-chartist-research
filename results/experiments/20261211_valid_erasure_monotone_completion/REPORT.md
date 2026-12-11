# VALID · Émettre le sens certain sans inventer sa date de premier passage

La même lacune qui empêche de dater exactement une première rupture peut laisser **un sens certain**. Sur **15 309** cas (une ou deux absences), **738** donnent un sens confirmé, dont **198 après le trou**, avec une date de premier passage incertaine. Pour ces 198, écrire l’heure de confirmation à la borne récente, et conserver séparément l’intervalle des dates possibles.

Les deux complétions extrêmes reproduisent l’énumération dans **15 309/15 309** cas : tous les soldes intermédiaires sont encadrés par elles. Si les extrêmes franchissent d’abord la même borne, un chemin intermédiaire ne peut frapper la borne opposée en premier et son premier passage est contenu entre leurs dates. Un manque de données reste une incertitude, pas un zéro. Pas de score de marché ; cette représentation ne doit être essayée que là où des lacunes réelles et fréquentes la justifient.

Deux lectures via le même JavaScript ; `node research/trame_parallel/valid_erasure_monotone_completion.js`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).