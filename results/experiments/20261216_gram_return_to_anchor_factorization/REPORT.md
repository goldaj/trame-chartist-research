# GRAM — Les retours à l’ancre conservent de l’ordre, pas le chemin complet

Sur les **924** chemins équilibrés à douze pas, le parseur ferme à chaque retour du cumul à zéro. **840** émettent déjà un fragment avant le dernier pas. La lecture en ligne rend le même journal sur chacun des **12 012** préfixes ; rien n’est émis pour un futur retour non encore observé.

| Résumé | États distincts |
|---|---:|
| Nombre de hausses et de baisses | 1 |
| Quatre bilans de trois pas, coupes fixes | 44 |
| Durées des retours seules, en ordre | 32 |
| Triplets (durée, sens initial, amplitude maximale), sans ordre | 128 |
| Les mêmes triplets, en ordre d’arrivée | 706 |

Avec exactement les mêmes triplets, mémoriser leur ordre distingue 706 états au lieu de 128. Cela ne signifie ni 706 grammaires ni amélioration du marché. Le contrôle fixe n’est pas à capacité égale. Les durées seules discriminent d’ailleurs moins que les bilans fixes. Exemple de collision : `+++++-+-----` et `+++++--+----` commencent par une hausse, touchent cinq unités et reviennent pour la première fois au douzième pas. Le triplet et les quatre bilans fixes ne les séparent pas.

**Décision :** comparer au marché, si nécessaire, séquence et multiensemble des mêmes symboles à budget de modèle fixé, puis un témoin fixe à vocabulaire effectif comparable. Compter aussi ce que l’ancre laisse ouvert : les 84 mots qui ne reviennent qu’à la fin n’ont émis aucun fragment auparavant. Pas de modèle ni de score marché dans cet essai. [Protocole](PROTOCOL.md) · [Code](check.mjs) (`node check.mjs`) · [Agrégats](metrics.json).
