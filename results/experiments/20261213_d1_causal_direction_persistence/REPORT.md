# J+1 — Quand TWIN s’est trompé la veille, répéter le dernier sens aggrave le score

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Règle, mêmes 1 824 jours | BA direction BTC | BA transition vs persistance |
|---|---:|---:|
| TWIN | **54,521 %** | **53,619 %** |
| Répéter le dernier sens | 46,624 % | 50,000 % |
| Répéter seulement après erreur TWIN la veille | 49,047 % | 50,708 % |
| Répéter seulement à ≤1 point de marge | 52,225 % | 52,341 % |
| Répéter le sens vieux de deux jours | 49,763 % | 49,869 % |
| Même retard, seulement après erreur vieille de deux jours | 51,796 % | 51,504 % |
| Même retard, seulement à ≤1 point de marge | 53,777 % | 53,071 % |

Le lendemain inverse le signe dans **968/1 824** cas. TWIN trouve **63,43 %** de ces inversions, contre **43,81 %** d’exacts quand le sens persiste : c’est un compromis, pas un score global de 63 %. Répéter après erreur ajoute 373 erreurs pour 280 réparations ; l’écart de BA reste négatif dans les deux périodes et l’IC apparié par blocs 28 j va de **−8,053 à −2,922 points**. Retarder de deux jours ne renverse pas le verdict. Le bras retardé à petite marge a un IC couvrant zéro, pas un gain.

Avec 1 095 désaccords, choisir chaque fois le bon bras entre TWIN et le dernier signe donne un **plafond rétrospectif de 80,631 %**, sans rapport avec ce qu'un routeur observé obtient. Ici, l'occasion de corriger n'est pas le frein ; **l'échec connu de la veille ne localise pas les corrections utiles**. Ne pas sélectionner après coup le seuil ou l'inverse de cette règle. Les deux premiers jours sont exclus uniformément pour disposer du témoin t−2. Rejouer `python run.py ARCHIVE_LOCALE_TWIN`, deux sorties identiques, aucun ajustement, réserve fermée.
