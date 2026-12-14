# VALID — Sur ce lot, observer le milieu n’ajoute rien aux deux extrêmes

276 fenêtres brutes Bitfinex BTC/USD, identifiées avant test ; cinq écartées faute de prix exécuté pendant la première minute d’ancrage. Dans les 271 autres, le premier passage entre bandes opposées possède **toujours une exécution strictement intermédiaire dans la bande centrale**.

| Largeur | 2019 | 2020 | 2021 | Avec milieu / Deux extrêmes |
|---|---:|---:|---:|---:|
| ±5 pb | 33 | 24 | 57 | **114 / 114** |
| ±10 pb | 13 | 10 | 32 | **55 / 55** |

Aucun passage des deux extrêmes au même timestamp, aucun cas qui ne soit qualifié qu’en attendant la dernière visite opposée. Dans ce pré-échantillon la version exigeant le milieu et son témoin de portée ont la même frontière sur toutes les traversées ; ne pas ajuster de modèle dessus ni retoucher la largeur sur ce résultat. Cela ne contredit pas les contre-exemples synthétiques : ils ne se réalisent simplement pas sur ce support. Pas d’information sur l’instant de réception au-delà de l’horodatage d’exécution, ni score BTC. Gel `1bf368a17940dcfa21b8c202174cc5efc9f03f38`, rejeu `python run.py CACHE_BITFINEX_GELÉ`.
