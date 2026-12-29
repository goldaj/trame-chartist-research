# Monde — Rang de la position de clôture dans les plages historiques des pairs

**Négatif pour le signal proposé.** La pondération de vote par position de clôture rapportée aux sept clôtures précédentes ne surpasse pas durablement le signe propre ou les témoins. Des bras alternatifs approchent ou dépassent ponctuellement 60 %, mais aucun ne transporte un gain robuste.

[Protocole avant test](PROTOCOL.md), commit 8aa7d4e47c08f36bf96f87f4819281631c0701fa. Même panel Bitstamp et 16 SHA, grille et 148 TRAIN validés ; 24/24 BA LAST/PEER-SIGN/COUNT parent exactes. 300 fixtures de rang, rescaling et cas H=L, 188 préfixes ; 11/13 valeurs de vote réalisables dans les fixtures (0,2,3,4,5,6,7,8,9,10,12). Deux replays exacts 4,916 s/4,777 s, Python un thread. Un appel de commande a échoué avant calcul car la commande de mesure externe n'était pas installée ; reprise par mesure native du shell, aucun changement de protocole ou de données. Réserve fermée.

| TEST | n | LAST | COUNT | RANGE-POS | BODY-POS | DRAW | RISE | ROT | REV | LAG7 | POS-SIGN | Borne RANGE-POS vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 365 | 51,005 | 51,651 | 52,717 | 53,032 | 51,204 | 50,571 | 50,206 | 52,667 | 49,109 | 50,775 | -1,360 |
| BTC 2020–21 | 731 | 57,362 | 57,365 | 58,793 | 59,335 | 58,606 | 57,666 | 57,019 | 58,995 | 57,469 | 52,042 | -0,632 |
| ETH 2019 | 365 | 56,510 | 52,652 | 54,747 | 56,363 | 54,727 | 53,287 | 52,836 | 55,031 | 53,170 | 48,435 | -6,614 |
| ETH 2020–21 | 731 | 55,271 | 57,356 | 56,031 | 57,164 | 56,210 | 55,547 | 56,971 | 55,064 | 57,509 | 52,138 | -1,823 |
| XRP 2019 | 365 | 58,100 | 56,267 | 55,897 | 56,199 | 58,560 | 56,983 | 56,727 | 55,935 | 56,659 | 60,558 | -6,779 |
| XRP 2020–21 | 731 | 56,684 | 55,998 | 54,861 | 54,731 | 57,411 | 53,424 | 54,340 | 54,800 | 56,175 | 55,136 | -4,284 |
| LTC 2019 | 365 | 53,709 | 54,557 | 54,782 | 53,649 | 54,497 | 54,414 | 56,441 | 54,782 | 55,653 | 48,288 | -1,407 |
| LTC 2020–21 | 731 | 53,245 | 51,372 | 53,970 | 52,936 | 53,825 | 54,173 | 51,654 | 53,970 | 53,178 | 52,507 | -1,976 |

## Contrôles et limites

- BTC 2020–21 : RANGE-POS **58,793 %** vs LAST 57,362 (47R36D, borne −0,632 pp), vs COUNT −0,564 pp. Le témoin inversé vaut 58,995, 16 décisions différentes ; le rang de BODY-POS dans la seule bougie donne **59,335 %**, 31R19D vs LAST, borne +0,161 et +0,300 vsCOUNT, mais −0,074 vs PEER-SIGN et −1,018 vs REV. Sur 2019 BODY-POS 53,032, borne −0,288 vsLAST, −1,478 vsCOUNT ; aucun transport. Les 62 différences de code RANGE/BODY et 35 RANGE/DRAW sur731 ne constituent pas une différence de source, ni un gain. Respectivement 67 et 59 décisions changées (les comptes de codes et décisions sont des marges, car les décodeurs sont refits).
- XRP 2019 POS-SIGN **60,558 %** ponctuel, 30R21D vs LAST, borne −0,701, et borne +0,141 vs COUNT. 2020–21 55,136, inférieur à LAST56,684, borne −3,632. Pas de score confirmé. DRAW-ONLY récent 58,149, borne +0,325 vsCOUNT mais −0,935 vsLAST ; pas de transport.
- ETH et LTC ne confirment pas RANGE-POS. LTC récent RISE 54,173, borne +1,239 vsCOUNT mais −1,150 vsLAST ; 2019 54,414, borne −1,263 vsLAST. Les rangs de drawdown et de rebond sont des transformations différentes, mais leurs codes sont souvent identiques ; ne pas multiplier les variantes de durée après lecture.
- Aucun usage de données privées ou de réserve, aucun comparatif TWIN par origine disponible. Les bornes de différence sur ces cohortes exploratoires ne sont pas les bornes absolues sur lot indépendant requises pour l'objectif. Pas d'ajustement à partir des TEST ni affirmation d'une rentabilité.

**Comptage :** 104 scores TEST (24 parent reproduits, 80 nouveaux). Le rejeu exact ne compte pas comme un lot supplémentaire.
