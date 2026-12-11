# GRAM · Le premier passage exact ne résiste pas à une lacune

Sur **15 309** cas synthétiques de sept pas avec une donnée absente, 1 608 fermetures sont certaines, **toutes avant** le trou. Remplacer le trou par zéro affiche **4 452** fermetures, dont **2 844** dont la date et le signe ne sont pas prouvables. Exemple : suivi de six baisses, le premier point manquant peut faire fermer à la troisième, quatrième ou cinquième date.

Raison : à pas de taille au plus 1 et avec seuil entier, deux complétions extrêmes conservent après le trou des soldes séparés de deux unités. Pour franchir la même borne pour la première fois au même pas, elles devraient toutes deux tomber exactement sur la borne, ce qui est impossible. Il ne faut donc pas fitter cette variante de « date certaine ». Une prochaine règle pourrait annoncer **un délai borné de confirmation** et séparer certitude sur le sens et certitude sur l’instant, sans redater le token.

L’algorithme d’états égale l’énumération des complétions. Deux lectures via le même JavaScript ; `node research/trame_parallel/gram_erasure_safe_boundary.js`. Aucun ajustement ni score. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).