# Vote des pairs pondéré par stabilité de la marque — J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/d7f3d3e35ae84444849afb3f08e52e43ec7fee46/results/experiments/20261228_world_d1_peer_mark_stability/PROTOCOL.md). 80 évaluations dont 8 replays d'identité ; 2 500 fixtures OHLC et 512 triplets signe-poids. BTC/ETH/XRP/LTC USD, 16 archives Bitstamp natives SHA-256 vérifiées, 330/695 TRAIN et 365/731 DEV, toutes dates communes avant 2022. Les accords proviennent des deux bougies déjà résolues, clôtures/milieux du range, pas d'un bid/ask. Modèle figé avant chaque fenêtre, cible close-to-close inchangée.

| Bras | BTC 19 | ETH 19 | XRP 19 | LTC 19 | BTC 20–21 | ETH 20–21 | XRP 20–21 | LTC 20–21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 51,005 | 56,510 | 58,100 | 53,709 | 57,362 | 55,271 | 56,684 | 53,245 |
| COUNT | 51,968 | 53,396 | 56,689 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| W | 52,553 | 56,128 | 51,418 | 58,919 | 54,531 | 51,181 | 51,832 | 51,188 |
| W-SIGN | 51,137 | 53,680 | 56,893 | 54,377 | 56,740 | 53,157 | 55,409 | 51,041 |
| TOTAL | 53,417 | 56,334 | 53,582 | 56,914 | 57,147 | 51,347 | 54,355 | 54,047 |
| U | 52,718 | 54,452 | 56,976 | 57,838 | 53,841 | 55,050 | 55,117 | 48,228 |
| W-LAG | 48,912 | 52,797 | 56,018 | 52,335 | 52,922 | 53,075 | 54,214 | 50,152 |
| ROT | 54,165 | 55,432 | 49,216 | 57,267 | 56,194 | 52,895 | 53,707 | 51,783 |
| OWN-W | 51,271 | 54,452 | 55,882 | 48,994 | 56,384 | 54,982 | 56,351 | 51,222 |
| ALLMARK | 52,553 | 56,128 | 51,418 | 58,919 | 54,531 | 51,181 | 51,832 | 51,188 |

BA en %.

- BTC W 52,553 % en 2019 contre COUNT 51,968 %, +4 correctes nettes, borne −2,698, et ROT meilleur. 2020/21 W 54,531 contre COUNT 59,011 %, −30 nettes, borne −7,530. W-SIGN, TOTAL, U et tous les autres enrichissements sous COUNT. En 2020/21, le vote pondéré diffère du vote à poids décalés sur 590/731 jours, de la rotation des poids sur 147/731 et change le signe du vote brut sur 35/731 dates. Ceci n'établit pas l'utilité directionnelle.
- LTC W 58,919 % en 2019, +16 nettes et borne +1,661 vs COUNT ; pas d'attribution vs ROT (−0,551) ni TOTAL (−0,403). 2020/21 W 51,188 %, −1 nette vs COUNT, pas de transport. LTC TOTAL 54,047 % en 2020/21, +20 nettes vs COUNT, borne −0,188. Aucune autre cible ne confirme le gain.
- **Identité exacte** : pour chaque pair, si s est son signe binaire et w=1+nombre d'accords des trois autres marques, la somme des quatre signes vaut s(2w−4). Sur trois pairs, ALLMARK = 2W−4×net. COUNT donne net, donc reparamétriser ALLMARK en W préserve chaque index ; égalité exacte des probabilités et décisions pour les huit cohortes. Ce n'est pas un expert alternatif.

Pas de promotion ni 60% confirmé. TWIN gelé descriptif, non apparié. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python evaluate.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. Agrégats uniquement, réserve fermée.
