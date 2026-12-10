# GRAM · DIALECTE-TOLÉRANT

Sur 8 192 mots, les seuils locaux avec une marge de deux erreurs par rapport au seuil global et une par rapport aux votes majoritaires ferment **896** fois. Dans **848** de ces coupes ils restent imparfaits : ce n’est pas juste un seuil de plus sur le même séparateur exact. Sans le contrôle des votes majoritaires, 1 440 fenêtres ferment ; au moins 592 premières frontières changent. La fixture a deux erreurs locales contre quatre au seuil unique et trois avec les deux votes majoritaires. Aucun de ces scores synthétiques ne concerne le BTC futur.

Rejouer : `node research/trame_parallel/gram_dialect_tolerant.js`. Deux sorties identiques et vérification directe des seuils optimaux. Aucun prix ou fit.
