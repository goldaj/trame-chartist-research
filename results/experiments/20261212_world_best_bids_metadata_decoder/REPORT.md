# WORLD — Bitstamp confirmé dans la colonne des places

Vérification SHA-256 des **sept plages locales jointives (234 881 024 octets)**. Parcours des **14 008 241 objets texte** du premier champ terminé, aucun NA. Longueurs d’identifiants 3, 4, 5, 6, 7 et 8. La colonne suivante commence à **197 738 503**, soit 12 385 142 octets plus tôt que l’extrapolation erronée d’une longueur universelle de 7. Le deuxième champ est un **vecteur numérique REALSXP**, même nombre d’éléments, avec attributs. D’après le [dictionnaire](https://datadryad.org/dataset/doi:10.5061/dryad.q2bvq83rn), il devrait être `ts`, à confirmer via ses attributs et valeurs dans une qualification séparée.

| Place publique | Lignes |
|---|---:|
| Bitstamp | **938 483** |
| Binance | 941 399 |
| GDAX | 941 539 |
| Bitfinex | 938 703 |
| Kraken | 936 970 |

Onze catégories de la liste connue reconnues, cinq autres agrégées anonymement. Nombre de lignes distinct du nombre de minutes distinctes (ni horaire, doublons, instrument ni prix vérifiés). Prochain jalon : achever la copie et son MD5 éditeur, confirmer les métadonnées de `ts` et le symbole Bitstamp ; l’historique de réception n’est pas encore attesté. Aucun score n’est autorisé par cette vérification.

Reproduction : `python check.py quote-cache`, avec les plages complètes et leurs SHA-256. [Protocole](PROTOCOL.md). Aucun prix ni timestamp individuel lu ou publié.
