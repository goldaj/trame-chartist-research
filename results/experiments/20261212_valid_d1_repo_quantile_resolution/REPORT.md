# VALID : la dispersion SOFR change souvent d'un chiffre, moins souvent de manière certaine
Comptage sur 247 transitions 2019 avec deux distributions observées, dont 124 avec origine admissible sur les dates de cible de H2 2019. Deux transitions manquantes exclues sans raccord.

| Demi-largeur supposée par quantile | IQR : signes certains sur 2019 | Queue : signes certains sur 2019 | IQR sur H2 | Queue sur H2 |
|---|---:|---:|---:|---:|
| 0 bp (valeur brute) | 139 | 188 | 73 | 95 |
| 0,25 bp | 38 | 94 | 25 | 52 |
| 0,50 bp | 19 | 58 | 14 | 37 |
| 1,00 bp | 11 | 37 | 8 | 23 |

Sous hypothèse demi-bp, 19/139 mouvements IQR annuels (13,67 %) et 14/73 H2 (19,18 %) ont encore un signe strict garanti. Des copies sur des dates sans nouvelle édition ne comptent pas comme innovations. Chaque signe garanti concorde avec le signe brut. Ceci ne prouve pas l'ampleur d'une erreur source : intervalle de sensibilité, ni règle officiellement vérifiée sur l'arrondi des quantiles ni pouvoir prédictif. Le test [J+1](../20261212_d1_sofr_2019_dispersion/REPORT.md) a déjà testé la dispersion brute sans gain robuste. Ne pas traiter des signes incertains comme nuls certains.

Aucun prix ou label lu. Rejouer `python check.py SOFR.json`, même archive et [helper calendrier](../20261212_world_sofr_calendar_2019/check.py) renommé `calendar_input.py`. 
