# Protocole · transfert H+1 de l'horloge de retraits contigus

Avant calcul, 28 décembre 2026. Vérifier si la frontière BOTH J+1 (sans gain) conserve une différence exploitable à l'heure, sans modifier la règle pour améliorer ses résultats.

- Bitstamp BTC/USD H1 2018 TRAIN, août/septembre 2019 et novembre/décembre 2019 DEV, 16 SHA déjà qualifiés. Variations de clôture dans l'unité entière native 10⁻⁸ USD, sans arrondi en cents. Réinitialiser le parseur à toute rupture de continuité, même support pour tous bras, t cible suivante. Chauffe 19 variations passées + t+1, plats classe 0. Pas de nouvelle archive ni réserve.
- Reprendre exactement ONE, ADJ, BOTH, ANY2, transition fragile→robuste de même signe à n≥4, cap8 ; pour n<3 faux. Contenu sign(net), sign(médiane), sign(aire centrée), durée, dernier signe. FIX4, CLOCK-LAG (horloge BOTH décalée exactement, contenu recalculé), TOKEN-LAG, AGE, LAST. 9 bras ×2 fenêtres=18 ajustements. Masse pseudo 4 par classe, seuil .5, aucune abstention. Contrôles LAST, ONE, ADJ, FIX4, CLOCK-LAG.
- 5^6 mots synthétiques, formulations extrema/retrait explicite, préfixes, inversion, contre-exemples d'incomparabilité, parité avec le JS J+1 sur les fixtures ; deux sorties identiques. Un thread CPU ≤60 s par calcul, blocs 24 h, 1000, graines 20261228+indice fenêtre. Comparaison locale appariée, pas de CUT par origine ; DEV exploratoire. Aucun 60 % confirmé, aucune promotion, aucun ajustement après test.

**Précision avant lecture des données et des scores** : le lecteur H1 déjà qualifié conserve huit décimales ; le calcul d'extrema est invariant à un facteur d'échelle positif. Préserver la précision native, ne pas introduire d'arrondi.
