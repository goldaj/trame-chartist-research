# WORLD · Récurrence des demi-motifs après retrait du mouvement médian des pairs

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregates.json) · [Récurrence J1](../20261230_d1_ordinal_half_motif_recurrence/REPORT.md).

**Conclusion négative.** 24/24 BA de référence reproduites, 64 nouvelles évaluations, 88 avec rejeux. 26/64 alias de LAST, 0/64 borne positive contre LAST, 4/64 contre COUNT (trois alias de LAST et un témoin retardé ETH 2019), aucun score ≥60 %. Le renversement simultané des demi-fenêtres est un invariant exact (REV=RES sur 8/8 fenêtres) ; ce n'est pas une confirmation indépendante.

| Actif et période | n | LAST | COUNT | RES-Q | NAT | RES | SIGN | TERM | JOINT | ROT | REV | LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 365 | 51,005 | 51,651 | 51,005 | 51,005 | 51,005 | 52,634 | 51,005 | 51,005 | 51,337 | 51,005 | 49,360 |
| BTC 2020–21 | 731 | 57,362 | 57,365 | 57,362 | 57,362 | 57,362 | 48,745 | 57,362 | 57,362 | 54,227 | 57,362 | 54,629 |
| ETH 2019 | 365 | 56,510 | 52,652 | 53,818 | 54,816 | 56,510 | 46,956 | 51,387 | 50,936 | 56,510 | 56,510 | 56,931 |
| ETH 2020–21 | 731 | 55,271 | 57,356 | 52,546 | 53,653 | 55,271 | 47,190 | 53,584 | 53,391 | 55,271 | 55,271 | 54,609 |
| XRP 2019 | 365 | 58,100 | 56,267 | 50,558 | 57,828 | 58,100 | 52,700 | 53,401 | 58,100 | 56,576 | 58,100 | 55,762 |
| XRP 2020–21 | 731 | 56,684 | 55,998 | 49,312 | 54,463 | 56,684 | 50,850 | 54,168 | 56,684 | 56,626 | 56,684 | 56,040 |
| LTC 2019 | 365 | 53,709 | 54,557 | 53,498 | 53,709 | 53,529 | 54,572 | 51,599 | 55,068 | 53,709 | 53,529 | 55,435 |
| LTC 2020–21 | 731 | 53,245 | 51,372 | 52,735 | 53,245 | 51,806 | 50,197 | 50,078 | 51,378 | 53,245 | 51,806 | 54,619 |

- BTC 2020–21 : NAT et RES donnent 57,362 % exactement LAST. Le code RES diffère de NAT sur 357/731 dates, avec 521 dates de support, mais **aucune décision distincte** ; les deux plafonds égaux à LAST. SIGN bénéficie de 731/731 en support, mais 48,745 % (103R/163D, classe 0 36R80D / classe 1 67R83D), borne −12,391 points contre LAST. TERM distingue les rangs terminaux, plafond 58,428 %, aucune décision différente. JOINT distingue 716 codes de NAT sur 731, support 363, aucun changement de décision, plafond libre 58,651 % et soutenu 57,515 %. Aucun motif n'atteint 60 %, même avec oracle soutenu BTC.
- **XRP 2019 : plafond libre JOINT 61,833 %**, mais seulement 173/365 dates soutenues, plafond soutenu **58,514 %**, réalisé 58,100 % (alias de LAST). L'information rétrospective non soutenue ne constitue pas un signal transférable. Le meilleur plafond soutenu de tous les candidats est NAT XRP 2019, 58,816 %, réalisé 57,828 %, borne −1,968 LAST. 
- Les 4 bornes positives COUNT se limitent à ETH 2019, dont RES/ROT/REV sont des alias LAST, et LAG7 56,931 % avec 15 différences ; aucune borne positive LAST. Ni le retrait du facteur médian ni la complexification du motif ne rendent le contenu directionnel robuste. Ne pas retuner les seuils ou la taille de fenêtre.

## Reproduction
16 SHA-256 de données pré-2022 gelées, 6 561 motifs ternaires et contrôles indépendants des comparaisons, 188 préfixes recalculés, 24/24 BA parent. Python 3.12.16, NumPy 2.3.5, 1 CPU ; deux exécutions 3,034 et 2,994 s, sortie identique SHA-256 `5544efc375e096ec573566a759993e627474db1be1a442525e81822651ae653a`. 

`python run.py BTC_2018_2019 BTC_2020_2021 ETH_2018_2019 ETH_2020_2021 XRP_2018_2021 LTC_2018_2021`

Réserve fermée ; aucun prix ni vecteur par origine publié, aucune transaction, aucun PnL. Agrégats uniquement. Aucun modèle promu. 
