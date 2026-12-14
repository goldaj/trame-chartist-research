# VALID — confondre pause et plateau change largement les dates retenues

Sur les mêmes heures UTC complètes BTC/USD Bitstamp, avec une seule première fermeture par heure :

| Année | Heures | Plateau actif, I sauté | I lu comme plateau | Les deux | Temps/sens différents au sein des deux |
|---|---:|---:|---:|---:|---:|
| 2016 | 8 783 | 1 256 | 1 381 | 638 | 152 / 104 |
| 2021 | 8 759 | 175 | 420 | 168 | 6 / 2 |

En 2021, **252 des 420 fermetures naïves (60 %)** n'existent pas dans la règle typée. Le fait que seules 0,70 % des minutes aient un volume déclaré nul ne garantit donc pas un effet négligeable sur un motif rare. Inversement, 618 fermetures 2016 et 7 fermetures 2021 existent seulement dans la règle typée. En 2016, **739** motifs typés occupent plus de cinq minutes UTC pour cinq symboles actifs ; il n'y en a que sept en 2021.

Même heure de départ, même longueur UTC, mais événements gratuits de silence traités différemment. Aucun calcul de prévision, lien causal au volume réel ou confirmation de la source. Tout futur backtest devrait comparer le témoin qui confond les minutes et le masque commun, puis séparer âge et signe ; ne pas ajuster opportunément l'embargo aux résultats.

Reproduction : `python valid_typed_neutral_market.py` depuis la racine des CSV épinglés, scripts auxiliaires joints. Pas de prix individuels ni lecture de réserve.
