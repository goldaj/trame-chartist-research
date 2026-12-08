# H1-554 MARKBASIS — qualification interrompue au téléchargement

[Binance USD-M](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data) documente séparément les bougies du mark et de l’indice. L’idée est de mesurer comment le mark s’écarte de l’indice et du spot sur les mêmes heures clôturées, sans le confondre avec un échange exécuté ni avec un taux de financement. La [plateforme d’archives](https://github.com/binance/binance-public-data) sert des fichiers mensuels accompagnés d’empreintes pour ses jeux publics.

Les quatre requêtes candidates bornées (deux archives novembre 2020, deux CHECKSUM) ont expiré sans fichier. On n’a pas confirmé si ces chemins existent ni leur couverture. **Ni zéro observation par le marché, ni score nul : couverture inconnue.** Ne pas remplacer un des canaux par le spot ni assimiler un prix de référence à une arrivée observée. Avant de relancer, confirmer un index d’archives ou tester un petit échantillon via les API publiques officielles dans un nouveau protocole ; ne pas répéter en boucle le même lot.

[Protocole préalable](PROTOCOL.md) · [Sonde et vérification](../../../research/token_grammar/markbasis_probe_h1.sh). Aucun ajustement, ni ordre ou accès aux réserves.
