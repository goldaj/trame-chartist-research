# Statistiques des primary dealers — filtre de disponibilité

Audit documentaire, 22 décembre 2026. **Aucun backtest.** Hypothèse à instruire : les positions nettes, financements et défauts de livraison agrégés des primary dealers pourraient distinguer les états de liquidité insuffisamment représentés par les taux seuls.

## Sources officielles
- [Présentation NY Fed](https://www.newyorkfed.org/markets/counterparties/primary-dealers-statistics) : données généralement mises à jour le jeudi vers 16 h 15, heure de New York, portant sur la semaine précédente. Les valeurs sont susceptibles d'être révisées. La structure des séries varie par période (bloc 2015–2021 pertinent).
- [Explication contemporaine de 2013](https://libertystreeteconomics.newyorkfed.org/2013/08/information-on-dealer-activity-in-specific-treasury-issues-now-available/) : diffusion le jeudi après-midi, une semaine après collecte ; confirme le décalage d'observation/diffusion, pas une heure effective par date.
- [Spécimen de publication](https://www.newyorkfed.org/medialibrary/media/banking/reportingforms/primarystats/dealpdf.pdf) : annonce de diffusion à 16 h 15, avertissement de révisions.

## Décision
Ne pas rattacher les valeurs aux dates de semaine observée ; ne pas supposer que le CSV actuel est le millésime original. L'heure nominale correspond à 20 h 15 UTC l'été américain et 21 h 15 UTC l'hiver (conversion de fuseau uniquement). Elle ne prouve ni disponibilité précise ni absence de report férié. Aucune archive de première diffusion vérifiée dans ce contrôle. Un décalage uniforme ne corrigerait pas des révisions de valeurs. Exclu du token monde jusqu'à identification de snapshots historiques fiables et de leur disponibilité réelle.

Pour une éventuelle étude future : figer les séries et versions avant résultats, établir le timestamp de publication par observation et contrôler les révisions ; comparer sur dates identiques une représentation taux seul, puis taux + financement/positions, avec témoin de retard et témoin d'information égale. Aucun prix de marché, fichier de réserve 2022–2026, ordre ou prévision utilisé. Aucune modification du modèle.