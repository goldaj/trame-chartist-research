# J+1 : la garde de publication DTS change un tiers des informations disponibles

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). La requête officielle a retrouvé **61 éditions attendues sur 61** et **60 raccords exacts** de clôture à ouverture de septembre à novembre 2021, y compris au changement de libellé. Cela contrôle la continuité dans l’API actuelle, pas la provenance de tous les millésimes.

Avec la règle du [bulletin](https://fiscaldata.treasury.gov/static-data/published-reports/dts/DailyTreasuryStatement_20211217.pdf#page=3) et une heure de marge, remplacer « prochain jour civil » par « prochain jour ouvré » change la dernière édition utilisée à minuit UTC sur **30 des 91 origines (32,97 %)**. La garde ouvrée emploie une observation plus ancienne d’un jour civil sur 26 origines, de deux jours sur quatre. Les deux bras ont une édition lors de ces 30 changements : pas un simple effet de filtrage de données manquantes.

Cette mesure prépare une qualification J+1, **pas** un backtest. Il manque encore un contrôle de millésimes/errata par éditions et une preuve (ou garde conservatrice préspécifiée) de disponibilité. Ne pas traiter les 91 origines comme 91 publications indépendantes. Rejeu `python check.py`, [API officielle](https://fiscaldata.treasury.gov/api-documentation/), aucun solde brut, prix BTC, ordre ou réserve.
