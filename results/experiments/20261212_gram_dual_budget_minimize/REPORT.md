# Grammaire à deux budgets : la mémoire nécessaire dépend de ce qu’émet le token

[Protocole avant analyse](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Agrégats](metrics.json). 34 états explicites accessibles. Partition stable vérifiée sur l’automate entier ; traces vérifiées aussi sur les **6 561 mots de longueur 8** et tous leurs préfixes.

| Sortie à préserver | États minimaux | Réduction vs états explicites |
|---|---:|---:|
| Fermeture seule | 20 | 41,2 % |
| Fermeture et cause | 27 | 20,6 % |
| Fermeture, cause et âge visible | 27 | 20,6 % |

**Exemple.** À l’âge cinq, (2 X, 1 Y) et (0 X, 0 Y) appellent tous deux une fermeture au prochain pas. Si le symbole suivant est Y, l’un ferme par accord, l’autre par expiration ; le quotient timing seul peut les fusionner, celui avec cause ne le peut pas. L’âge après pas ne sépare aucune classe de plus dans ce montage. Cette dernière constatation dépend de ce qu’est l’âge (temps depuis réinitialisation) et du cap fixe, et ne vaut pas pour des fenêtres à durée ou seuils dynamiques.

La minimisation préserve exactement **la sortie demandée**, pas toutes les trajectoires ou tout signal de marché. Avant d’ajouter des compteurs à des grammaires semblables, vérifier quelles distinctions peuvent encore changer un token futur et lesquelles ne font qu’augmenter le vocabulaire. Si la cause reste publiée, ne pas recycler le quotient 20 états. Aucun score BTC ni réserve ouverte.
