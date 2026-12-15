# WORLD : le cuivre CFTC change de catégorie même quand les chiffres se réconcilient

Le [13 novembre 2009, la CFTC a annoncé](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm) que certaines positions cuivre étaient reclassées de la catégorie swap dealers vers producteurs/transformateurs/utilisateurs dans le rapport désagrégé. Le format historique Legacy n’était pas visé par cet avis. L’édition arrêtée le **9 novembre** est mise à jour le **13 novembre**, même jour que l’annonce : ne pas la classer automatiquement comme méthode antérieure parce que son étiquette est le 9. L’édition d’observation du 17 est datée du 20 pour la mise à jour. Pas d’heure de réception attestée.

Contrôle sur le cuivre COMEX `085692`, futures seuls, positions nettes longues moins courtes :

| Édition (date d’observation) | Producteurs | Swap dealers | Net fusionné | Part fusionnée de l’intérêt ouvert |
|---|---:|---:|---:|---:|
| [3 novembre](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2009/futures/other_lf110309.htm) | −53 498 | +42 637 | −10 861 | −7,72 % |
| [9 novembre](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2009/futures/other_lf110909.htm) | −64 752 | +53 948 | −10 804 | −7,52 % |
| [17 novembre](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2009/futures/other_lf111709.htm) | −67 573 | +56 152 | −11 421 | −7,54 % |

Du 3 au 9 : −11 254 chez les producteurs et +11 311 chez les swaps, mais **seulement +57 contrats sur la somme**. Cela ne permet pas de déduire le volume reclassé ni d’attribuer l’écart à l’annonce plutôt qu’à de vrais changements simultanés. Du 9 au 17 : 14/14 valeurs de la ligne des différences sont égales aux niveaux soustraits. **Une réconciliation parfaite ne détecte pas à elle seule une modification de nomenclature.** Pour un token mondial, versionner le découpage des catégories et abstention de ce canal autour d’une rupture non réconciliée ; la somme fusionnée est un témoin qui gomme un transfert interne à périmètre inchangé, pas un substitut à Legacy ni un signal de marché établi.

Le [catalogue CFTC du 9](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalViewable/cot110909.html) permet d’ouvrir l’édition longue Other si l’URL d’archive directe échoue. [Protocole](PROTOCOL.md), [transcription et contrôle](check.js) (`node check.js`), [métriques](metrics.json). Aucun backtest, pas de prix ni de réserve.
