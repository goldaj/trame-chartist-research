# Horloge de chaîne : attendre des descendants change souvent l'heure observée

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Quatre pages de l'[API Esplora](https://github.com/blockstream/esplora/blob/master/API.md), `https://blockstream.info/api/blocks/HAUTEUR`, début de page 700000/700010/700020/700030. **40 blocs contigus** de 2021, 39 liens de parenté vérifiés, valeurs de poids et de compte positives. Aucune transaction ou adresse demandée. Les horodatages déclarés n'ont pas d'inversion dans *ce lot* (écart adjacent minimal 30 s). La médiane calculée sur le bloc courant et ses dix prédécesseurs correspond **30/30** fois au champ MTP retourné. Cela ne mesure pas quand un nœud a reçu les blocs.

| Proxy avec descendants | Blocs évaluables | Délai min / médian / max | Créneau horaire UTC différent |
|---|---:|---:|---:|
| Horodatage cumulatif maximal jusqu'au 3ᵉ descendant | 37 | 205 / 1 306 / 5 763 s | 16/37 |
| Jusqu'au 6ᵉ descendant | 34 | 928 / 3 214 / 9 191 s | 26/34 |

Un token étiqueté directement avec l'heure déclarée du bloc serait souvent affecté à la mauvaise fenêtre **par rapport à la règle de confirmation choisie**. Les mêmes métadonnées permettent de compter les blocs, poids et transactions sans s'appuyer sur un millésime d'un fournisseur : ne permettent pas de reconstruire les adresses actives sans une définition et un traitement distincts, ni de vérifier l'heure d'arrivée ou la vue d'époque. Pour un futur essai : utiliser présence/âge comme témoin, prolonger l'échantillon avant toute estimation ; une marge additionnelle ne doit pas être présentée comme une réception prouvée.

Nommage `HAUTEUR.json`, puis `python check.py DOSSIER` imprime quatre empreintes et agrégats. Aucun fit, score BTC ou accès réservé.