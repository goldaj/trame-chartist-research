# GRAM — Un token de repli aide après une rupture, pas dans tous les cas

Fixture synthétique. Le modèle produit **un seul** symbole et garde soit la famille, soit une information plus fine, soit une moyenne pondérée des deux distributions. Moyennes du Brier en ligne sur trois graines :

| Cas | Famille seule | Sous-type seul | Seuil à 24 | Poids progressif |
|---|---:|---:|---:|---:|
| Effet du sous-type stable | 0,21303 | **0,19037** | 0,19822 | 0,19497 |
| Aucun effet du sous-type | **0,22884** | 0,23242 | 0,23070 | 0,22996 |
| Effet inversé au début du test | 0,22236 | 0,22202 | 0,22046 | **0,21919** |

Au début du test inversé (128 premiers pas), la famille seule reste la plus prudente (**0,26710** contre 0,29048 pour le poids progressif et 0,31733 pour le sous-type seul). Le seuil dur active le sous-type sur 87,35 % des cas du test ; le poids progressif lui donne une contribution non nulle sur 99,90 % des cas, mais un poids moyen de 74,19 %. Nombre de consultations, activations et poids effectifs ne sont donc pas la même mesure.

La taille de l'échantillon seule ne sait pas annoncer que l'effet vient de s'inverser. Si la méthode passe au marché, comparer à un témoin qui désactive le niveau fin lorsqu'il dégrade le Brier récent (informations réellement arrivées), et à un témoin de même cardinalité. Ce test n'établit ni gain de direction ni prédictibilité BTC.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Résultats complets](results.json).
