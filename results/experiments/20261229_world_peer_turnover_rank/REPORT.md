# Rang relatif de l'activité notionnelle des pairs

[Préenregistrement 6af6f148](https://github.com/goldaj/trame-chartist-research/commit/6af6f1484f37802479efebf12ad2bf20154ca664) · [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Réserve fermée.

**Le proxy notionnel clôture × volume n'apporte ici que peu d'information de rang distincte du volume base normalisé** : différence dans 6 puis26 origines BTC, 10/26 ETH, 6/17 XRP, 9/26 LTC, sur 365 puis731 jours. Comparer les activités relatives à leur médiane passée au lieu des volumes absolus élimine l'échelle de chaque actif. Ce n'est pas le volume USD effectivement échangé et la comparaison ne prouve pas une identité algébrique entre les deux signaux.

| Actif / TEST | n | LAST | PEER-SIGN | COUNT | TURNOVER | VOLUME | PRICE | TURNOVER-ROT | TURNOVER-REVERSE | TURNOVER-LAG7 | TURNOVER-ONLY | VOLUME-ONLY | TURNOVER-ROT-ONLY | Différences TURNOVER/VOLUME |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 365 | 51,005 | 52,368 | 51,651 | 50,222 | 50,705 | 50,987 | 51,735 | 51,253 | 52,150 | 51,005 | 51,104 | 52,001 | 6 |
| BTC 2020–21 | 731 | 57,362 | 56,740 | 57,365 | 57,693 | 56,872 | 57,620 | 57,926 | 58,474 | 57,742 | 56,991 | 57,356 | 57,675 | 26 |
| ETH 2019 | 365 | 56,510 | 52,593 | 52,652 | 52,513 | 54,433 | 56,412 | 55,413 | 50,848 | 55,501 | 51,769 | 56,070 | 55,892 | 10 |
| ETH 2020–21 | 731 | 55,271 | 57,646 | 57,356 | 57,191 | 56,778 | 55,464 | 54,497 | 56,639 | 56,182 | 57,909 | 57,357 | 55,216 | 26 |
| XRP 2019 | 365 | 58,100 | 56,267 | 56,267 | 58,348 | 58,198 | 55,626 | 57,051 | 57,315 | 56,357 | 57,496 | 57,240 | 57,081 | 6 |
| XRP 2020–21 | 731 | 56,684 | 55,998 | 55,998 | 57,615 | 56,351 | 57,075 | 56,542 | 58,303 | 54,614 | 57,510 | 56,992 | 56,788 | 17 |
| LTC 2019 | 365 | 53,709 | 54,332 | 54,557 | 55,008 | 55,390 | 54,970 | 54,737 | 55,338 | 57,132 | 54,212 | 55,165 | 55,038 | 9 |
| LTC 2020–21 | 731 | 53,245 | 51,973 | 51,372 | 50,078 | 52,216 | 52,952 | 52,280 | 52,126 | 51,481 | 50,916 | 52,817 | 51,724 | 26 |

BTC 2020–21 TURNOVER 57,693 % vs LAST 57,362 (47R51D, borne −1,567 pp), VOLUME56,872, rotation57,926, inversion58,474, retard57,742. Borne contre VOLUME−0,597 pp, rotation−2,364 ; en 2019 TURNOVER50,222 contre LAST51,005, VOLUME50,705. Les vrais rangs changent 200 codes contre rotation et 140 contre inversion (récent), mais les témoins sans appariement réel font mieux descriptivement. Seulement 14 codes du modèle TURNOVER vus TRAIN, zéro inédit pour BTC récent (20 inédits pour ETH). Aucun transport.

ETH TURNOVER-ONLY 57,909 récent et borne +0,302 vs LAST, mais PEER-SIGN57,646 et COUNT57,356, borne vs COUNT−1,291, et 2019 51,769 contre LAST56,510. XRP TURNOVER57,615 récent, mieux que VOLUME56,351 à la borne +0,307 pp mais sous témoin inversion58,303 et sans gain robuste vs LAST ; LTC retard2019 57,132 mais récent51,481. Ne pas retuner les poids de rang ou choisir la polarité sur les mêmes dates.

**Contrôles** : 216 fixtures exhaustives ordinales, rangs moyens doublés, somme12, inversion exacte des poids (vote inversé =8×compte−vote), invariance réindexation/échelle, 11 valeurs réalisables sur 13 nominales ; 188 préfixes, 16 SHA, 16/16 BA parents reproduites exactement (erreur max 0). Deux exécutions identiques 4,020/3,675 s, SHA-256 local 78cd88d1b21ccc8113606ea124a7db8e33501f551699b18802e5999ef543a58e. 96 scores, 16 reprises et 80 nouveaux. TRAIN 148 journées, CAL non utilisée. Aucun export de prix ni choix par cas, pas de signal d'achat/vente ni promotion. Pour la suite privilégier des informations non redondantes et non une autre pondération du même ensemble.
