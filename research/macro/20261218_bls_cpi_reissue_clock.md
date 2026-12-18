# CPI américain : ne pas antidater les publications ni leurs corrections

**Audit de disponibilité, pas un backtest.** Deux mois consécutifs, annoncés en janvier et février 2021. Dates et heures en UTC. Les nombres sont des origines sur des grilles continues, pas des lignes effectivement présentes dans CUT ou TWIN.

| Mois de mesure | Embargo BLS | Première origine H+1 nominale | Première origine J+1 nominale | Origines prématurées si jointure à la fin du mois |
|---|---|---|---|---|
| 2020-12 | 13 janv. 13 h 30 | 13 janv. 14 h | 14 janv. 0 h | 302 H, 13 J |
| 2021-01 | 10 févr. 13 h 30 | 10 févr. 14 h | 11 févr. 0 h | 230 H, 10 J |

Sources : [communiqué de décembre](https://www.bls.gov/news.release/archives/cpi_01132021.htm), [communiqué de janvier](https://www.bls.gov/news.release/archives/cpi_02102021.htm). Conversion : les deux dates sont à 8 h 30 New York en heure standard. Pour reproduire le tableau, arrondir l’heure d’embargo à l’origine suivante sur chaque grille, puis soustraire la clôture du mois observé (premier jour du mois suivant, 0 h UTC) en unités de la grille. Un embargo prouve seulement que la diffusion ne devait pas commencer plus tôt, pas qu’un pipeline a reçu le document à cette heure.

**Deux révisions à distinguer.** Les communiqués archivés indiquent une réédition le 19 janvier et le 11 février, corrigeant à chaque fois 29 séries relatives spéciales désaisonnalisées dans les tableaux 2 et 6. Les cellules corrigées nécessitent une version originale distincte ou un reçu de la réédition. Ne pas généraliser cette correction à tous les chiffres du communiqué. En outre, le [BLS a publié le 8 février 2021 des facteurs saisonniers recalculés pour 2016–2020](https://www.bls.gov/cpi/notices/2021/seasonal-adjustment.htm), deux jours avant la prochaine annonce mensuelle. La date seule ne suffit pas pour activer ce paquet à 0 h UTC. Un join qui recopie une série révisée sur sa date de mesure n’est pas récupérable par le seul décalage d’un mois.

Pour un essai causal, séparer le taux annuel non désaisonnalisé cité dans le communiqué, le taux mensuel désaisonnalisé, et un choc relatif à une prévision réellement horodatée avant l’annonce. Avec les reçus encore manquants, aucune de ces variantes n’est qualifiée sur ce lot. Pas de score de direction BTC, aucun accès à la réserve 2022–2026.
