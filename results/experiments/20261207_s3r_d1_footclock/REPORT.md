# D1-183 FOOTCLOCK — 32 dates d'archive CFTC vérifiées

[Protocole](../../../research/s3r_d1/PROTOCOL_183_FOOTCLOCK.md) · [Collecteur](../../../research/s3r_d1/footclock_d1_183.py) · [Manifestes et empreintes](metrics.json)

Qualification de données, pas de nouveau modèle ni backtest. 32 dates de situation présélectionnées. Sur 29, le pied de page est unique, la date de situation et le contrat CME Bitcoin 133741 correspondent, intérêt ouvert et positions longues/courtes des fonds à levier correspondent au TFF épinglé, et l'édition date d'avant 2022. Délais observés : 20 × 3 jours, 5 × 6 jours et un cas à chacun de 8, 31, 36 et 39 jours. Le fichier du [28 décembre 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/financial_lf122821.htm) indique une mise à jour le 3 janvier 2022 et est exclu d'une utilisation pré-2022.

Deux autres cas rejetés : 31 mars 2020 (erreur réseau, non relancée) et [25 septembre 2018](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/financial_lf092518.htm), où le contenu téléchargé s'annonce au **18 septembre**. L'URL seule n'est donc pas une preuve d'identité. Le pied ne prouve ni la minute de première diffusion ni la stabilité de toutes les versions. Source : rapports financiers Futures Only de l'[archive CFTC](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalViewable/index.htm). Pas de série brute redistribuée (3,27 Mo en cache local), pas de bougies 2022–26.

Fixtures rapport/date/contrat/pied/valeur et replay par cache sans requête dupliquée, métriques identiques. Avant tout fit : achever le contrôle d'identité et d'horloge sur les dates restantes par lots frugaux, garder les trous et utiliser au mieux une borne prudente explicitement qualifiée pour D1.
