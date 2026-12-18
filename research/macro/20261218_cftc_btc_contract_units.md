# CFTC BTC : la pondération par contrats déforme le token de positionnement

Dans le [rapport officiel TFF futures-only arrêté au 8 janvier 2019](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf010819.htm), les deux contrats Bitcoin sont simultanément présents. La CFTC avait [annoncé le début de l'inclusion de CFE](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm) le 22 décembre 2017 ; elle précise aussi que les classifications de participants pouvaient changer à mesure du traitement des déclarations.

| Contrat | Code CFTC | BTC / contrat | Open interest (contrats) | Open interest (BTC nominaux) | Long − short des leveraged funds (contrats) |
|---|---|---:|---:|---:|---:|
| Cboe Futures Exchange | 1330E1 | 1 | 4 173 | 4 173 | −1 642 |
| CME | 133741 | 5 | 3 764 | 18 820 | −38 |

CFE pèse **52,58 % par nombre de contrats**, mais **18,15 % par exposition nominale BTC**. Le net agrégé des leveraged funds, rapporté à l'open interest des deux marchés, vaut **−21,17 % en mélangeant les unités** contre **−7,97 % après conversion correcte** : `(-1642 - 5*38)/(4173 + 5*3764)`. Ce sont des dérivés à exposition BTC, pas des avoirs ni des flux spot. Le ratio propre à une place ne dépend pas du multiplicateur ; l'agrégat en dépend.

Le pied de page porte le **8 février 2019**, soit **31 jours après l'observation**, en accord avec le [rattrapage annoncé après l'interruption des publications](https://www.cftc.gov/PressRoom/PressReleases/7864-19). C'est une date de mise à jour du document, pas une heure de réception mesurée. Ne pas antidater la ligne au vendredi suivant l'observation. Une [archive de décembre 2019](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf120319.htm) confirme le multiplicateur CME, pas une continuité de couverture CFE.

**Décision pour le test de grammaire.** Sur un panel reconstruit par millésime et par code, comparer trois tokens : ratio CME seul, ratios séparés avec masque de disponibilité, puis agrégat normalisé par exposition. Ne pas combler une place absente par zéro sans preuve ; conserver le compte de places observées et l'âge de chaque rapport. Ne traiter comme nouveau signal qu'une publication attestée, pas le transport d'une valeur identique sur des dizaines d'origines horaires. Tester contre CUT/TWIN et un témoin qui ne voit que l'âge/la présence, à origines et cibles identiques ; ne pas sélectionner sur la réserve.

Un exemple de contrôle d'unités et de chronologie, pas un backtest ni une indication directionnelle. Aucun accès à la réserve 2022–2026.
