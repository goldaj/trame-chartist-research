# WORLD — Un rendement en pourcentage peut inverser le sens quand le prix devient négatif
Les tableaux EIA [WTI Cushing spot](https://www.eia.gov/dnav/pet/hist/rwtcd.htm) et [Brent Europe spot](https://www.eia.gov/dnav/pet/hist/rbrted.htm) livrent six séances appariées du 17 au 24 avril 2020. Sur les cinq transitions du WTI, deux traversent zéro. Le log-rendement est impossible sur ces deux transitions et **le rendement proportionnel indique à tort une baisse lors du rebond** : il divise par une référence négative. Le Brent ne traverse pas zéro sur ces mêmes dates.

Une différence signée ou la différence de `asinh(prix/échelle)` préserve le sens, y compris au passage de dollars à cents avec échelle convertie. L'échelle fixe de 10 USD n'est ici qu'un contrôle ; pour un modèle, l'ajuster seulement sur l'historique déjà disponible. Garder un indicateur séparé « passage de zéro » et le type de série. Ne pas remplacer le spot négatif par un Brent positif ou par le règlement d’un contrat NYMEX. [L’EIA décrit séparément les futures WTI et leur échéance](https://www.eia.gov/TODAYINENERGY/detail.php?id=43495) ; [le CME avait rappelé le support des prix négatifs le 15 avril](https://www.cmegroup.com/notices/clearing/2020/04/Chadv20-160.html).

C’est une fixture de conversion avec six séances, non une preuve de prévision. Tableaux actuels : pas de première réception d’époque attestée. Aucune valeur utilisée comme signal BTC.

[Protocole](PROTOCOL.md) · [Code](check.js) (JSON `{"wti":[…],"brent":[…]}` depuis les deux tableaux en stdin) · [Agrégats](results.json).
