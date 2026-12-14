# GRAM · Le retour après un saut distingue le trajet du dernier pas

[Protocole](PROTOCOL.md) · [Code](check.js) · [Métriques](metrics.json)

25 224/65 536 chemins synthétiques (38,49 %) ferment : 18 776 ferment plus tard que le premier retour quelconque. Sur front identique, aire et dernier pas sont opposés 9 312 fois (36,92 %) ; l’aire est nulle 11 110 fois (44,04 %). Le signe du premier saut interne est opposé à l’aire 8 700 fois (34,49 %). Ex. `−1,+2,+1,−2` : retour à zéro après avoir visité −1, +1 et +2 ; aire positive, dernier pas négatif. Aucun retour qualifié avec des pas unitaires : pour changer de côté il faut repasser par le niveau avant la clôture, contradiction avec des visites consécutives. L’amplitude de saut est donc une condition du mécanisme, pas un paramètre anodin.

524 288 préfixes et 65 536 tests miroir sans échec. Aucun entraînement ni BTC. Si transfert, quantifier le pas en TRAIN et geler une grille causale ; comparer d’abord taux des sauts, fronts et contenu à fenêtre identique, puis un témoin qui enlève le saut en conservant les autres pas. Rejouer : `node check.js`.