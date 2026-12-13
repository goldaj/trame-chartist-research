# H+1 · Archives reçues, deux mois encore non qualifiés

Les deux ZIP officiels Binance Data Vision fixés dans le protocole ont répondu HTTP 200 : février et juillet 2021. Les deux requêtes séparées vers les fichiers CHECKSUM ont expiré avant réponse (curl 28). Conformément au protocole, **ni février ni juillet n'a été lu ni scoré**. Les empreintes calculées sur les ZIP reçus sont provisoires et ne remplacent pas les empreintes officielles :

```
21723e4951ba30037cb8417278b7cf4a38d47c625b1cb5ac97864d539ae6d407  BTCUSDT-1m-2021-02.zip
b7befce6203924e3c782ad19859bbe7d4fe38a2bd2d525101235cc6fc6fc10a8  BTCUSDT-1m-2021-07.zip
2157176 BTCUSDT-1m-2021-02.zip
2322442 BTCUSDT-1m-2021-07.zip
```

Le contrôle sur novembre, déjà qualifié par son checksum, reproduit **719 heures**, **77** contrastes inter-places et **47** erreurs accessibles ; **63** de ces contrastes changent seulement l'heure (36 erreurs), **11** l'existence de la fermeture (8 erreurs), **1** le côté à heure égale (1 erreur), **2** le côté et l'heure (2 erreurs). Pour le témoin à place unique, **29/40** ne changent que l'heure et **11/40** l'existence. Ce contrôle précise le résultat déjà publié, ce n'est pas une réplication temporelle. Aucun fit ni réserve.

Prochain pas : récupérer uniquement les deux empreintes Binance au prochain cycle, sans retélécharger les ZIP si leurs copies intactes sont disponibles ; vérifier qu'elles correspondent avant d'exécuter la réplication. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures provisoires](partial_metrics.json).

**Reprise 23 h 30 UTC.** Une seule nouvelle tentative par empreinte avec délai de connexion porté à 8 s : les deux expirent avant réponse. Le lecteur web ne peut pas ouvrir les deux fichiers ; le téléchargement du [journal de corrections Binance](https://github.com/binance/binance-public-data#updates) n'a pas répondu non plus. Les ZIP restent reçus mais pas validés. Ce blocage ne concerne que la réplication de ces deux mois ; ne pas substituer une empreinte calculée localement à celle de la place.
