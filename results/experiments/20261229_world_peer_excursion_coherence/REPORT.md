# Cohérence des excursions des pairs · J+1

Préenregistrement d475f8325f6f89cddb020b53a99dd890f4a3ff2a, [protocole](PROTOCOL.md). 104 scores (48/48 BA des six références parent exactes), 20 712 fixtures, 188 préfixes, 16 SHA, 148 TRAIN. Deux replays exacts 8,265 et 7,984 secondes. Première exécution s'arrête pendant les fixtures par oubli de la fonction `cmp3`, ajout de la fonction déjà définie dans le pilote, sans résultat de marché ni changement de protocole avant relance. Source BTC/ETH/XRP/LTC USD Bitstamp, même origine et support, réserve fermée.

| Actif / période | LAST | PEER-SIGN | COUNT | RANGE-POS | BODY-POS | CENTRAL | ECOUNT | COH5 | NETCOMP5 | ROT-TIME5 | LAG5 | ABS-COH | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 52,368 | 51,651 | 52,717 | 53,032 | 53,148 | 49,657 | 50,107 | 47,847 | 51,506 | 51,104 | 50,107 | 50,654 |
| BTC 2020–21 | 57,362 | 56,740 | 57,365 | 58,793 | 59,335 | 57,267 | 57,828 | 57,126 | 55,450 | 51,083 | 56,780 | 57,126 | 56,869 |
| ETH 2019 | 56,510 | 52,593 | 52,652 | 54,747 | 56,363 | 53,767 | 55,138 | 51,856 | 47,025 | 57,451 | 50,918 | 56,510 | 56,247 |
| ETH 2020–21 | 55,271 | 57,646 | 57,356 | 56,031 | 57,164 | 55,644 | 50,907 | 49,233 | 49,290 | 54,497 | 52,477 | 55,271 | 56,846 |
| XRP 2019 | 58,100 | 56,267 | 56,267 | 55,897 | 56,199 | 55,701 | 56,131 | 55,777 | 55,973 | 55,113 | 57,142 | 57,278 | 53,756 |
| XRP 2020–21 | 56,684 | 55,998 | 55,998 | 54,861 | 54,731 | 54,620 | 53,134 | 53,724 | 54,137 | 51,279 | 54,556 | 55,444 | 53,433 |
| LTC 2019 | 53,709 | 54,332 | 54,557 | 54,782 | 53,649 | 56,411 | 48,859 | 53,986 | 52,920 | 53,679 | 52,883 | 53,386 | 51,224 |
| LTC 2020–21 | 53,245 | 51,973 | 51,372 | 53,970 | 52,936 | 53,149 | 49,584 | 51,284 | 53,952 | 52,033 | 53,847 | 51,713 | 53,076 |

### Le mouvement des pairs ne transporte pas la forme des excursions
- BTC récent : COH5 57,126 contre LAST 57,362 (16R/21D, borne −1,502 pp), COUNT 57,365 (borne −2,733) et BODY 59,335 (borne −4,433). Il dépasse les témoins NETCOMP 55,450 (borne +0,041) et ROT-TIME5 51,083 (+3,178), insuffisant face aux témoins simples. 103/731 codes COH5 différents du net, 603 de la rotation et 413 du retard, mais ABS-COH rend les mêmes décisions que COH5 pour BTC. ECOUNT 57,828 (borne −2,008 vs LAST). En 2019 COH5 50,107 et tous les nouveaux bras ≤51,506. Le code nul ne se produit dans aucune des huit fenêtres (pas preuve d'impossibilité).
- ETH récent COH5 49,233 contre LAST55,271 ; XRP COH5 53,724 contre LAST56,684 ; LTC NETCOMP5 53,952 vs COUNT51,372 (96R/68D, borne +0,088), mais −0,327 vsLAST53,245 et −1,316 vsLAG. Aucun des nouveaux bras ne dépasse LAST avec borne strictement positive.
- Les conditions de transport ne sont pas satisfaites. Ne pas retoucher les seuils ou les neuf clôtures sur ces résultats. Aucun 60 % confirmé et aucune interprétation financière. Les actifs ne sont pas des validations indépendantes à cause des marchés corrélés. CUT/TWIN non reproduits sur les origines exactes ; toutes les analyses sont historiques exploratoires.

`python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>` (les fichiers par année sont vérifiés en SHA par le code avec découpe UTC fixée). [Agrégats](metrics.json), sans sortie par cas, prix ni poids publiés.
