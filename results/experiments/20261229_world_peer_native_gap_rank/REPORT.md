# Rang du gap natif des pairs J+1

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/a704c082a185fb6cf6b83a284c859210f9330b49). 224/224 BA parent exactes, 80 nouvelles évaluations, 304 évaluations/rejeux. 16 SHA, 32888 fixtures (512 nouvelles), 188 préfixes, deux exécutions identiques octet pour octet (33,806 / 33,650 s, 3 697 953 octets de sortie complète). Metrics.json conserve toutes les BA du parent et les comparaisons prévues des nouveaux bras. L'archive brute reste privée. Prix d'une bougie précédente, ouverture et clôture courante uniquement, pas de preuve de temps de réception. Réserve fermée.

## Résultat principal : un témoin franchit ponctuellement 60 %, pas une confirmation

Le bras retardé de sept jours **PEER-GAP-LAG** vaut **60,080 %** sur BTC 2020–21 contre LAST 57,362 %, COUNT 57,365 %, BODY-POS 59,335 %. 34 réparations de la classe 0, aucune réparation de classe 1 ; 19 dommages de la classe 1, aucun de classe 0. Delta +2,718 points vs LAST, borne +1,003 ; vs COUNT +1,294, vs BODY-POS −0,741, vs VOL-RANK +0,809. Le poids direct du gap est moins bon : 56,970 %, borne −3,378 vs LAST. Le témoin retardé est donc plus favorable que la vraie pondération. En 2019, PEER-GAP-LAG fait seulement 52,367 % (18R/14D), borne −1,872 vs LAST et −3,027 vs BODY-POS ; il ne se transporte pas au reste du panel. Cette valeur est exploratoire sur une période déjà réutilisée, ce n'est pas le seuil confirmé : aucune réserve, pas de retune, pas de promotion. Un contrôle absolu des intervalles et une validation indépendante seraient requis pour toute déclaration de 60 %.

| Actif / fenêtre | LAST | COUNT | BODY-POS | GAP-RANK | GAP-SHARE | GAP-LAG | b95 GAP-LAG vs LAST |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 51,005 | 51,651 | 53,032 | 48,843 | 50,754 | 52,367 | -1,872 |
| BTC 2020–2021 | 57,362 | 57,365 | 59,335 | 56,970 | 58,523 | 60,080 | 1,003 |
| ETH 2019–2019 | 56,510 | 52,652 | 56,363 | 55,883 | 53,845 | 53,541 | -7,117 |
| ETH 2020–2021 | 55,271 | 57,356 | 57,164 | 55,810 | 56,819 | 56,777 | -0,927 |
| XRP 2019–2019 | 58,100 | 56,267 | 56,199 | 57,866 | 56,403 | 57,843 | -3,408 |
| XRP 2020–2021 | 56,684 | 55,998 | 54,731 | 57,877 | 53,514 | 56,265 | -3,165 |
| LTC 2019–2019 | 53,709 | 54,557 | 53,649 | 53,408 | 55,571 | 56,344 | 0,326 |
| LTC 2020–2021 | 53,245 | 51,372 | 52,936 | 51,509 | 52,255 | 52,357 | -2,616 |

## BTC — détail des 10 bras (BA, corrections/dommages et bornes vs repères)

| Bras | 2019 BA | 2019 R/D | 2019 b95 LAST | 2020–21 BA | 2020–21 R/D | 2020–21 b95 LAST | b95 COUNT | b95 BODY | b95 VOL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PEER-GAP-RANK | 48,843 | 21/30 | -6,098 | 56,970 | 50/58 | -3,378 | -2,110 | -4,510 | -2,791 |
| PEER-BODY-RANK | 49,857 | 27/32 | -5,419 | 58,177 | 54/52 | -1,662 | -1,136 | -3,063 | -1,646 |
| PEER-RETURN-RANK | 50,589 | 31/33 | -4,200 | 58,180 | 58/55 | -1,792 | -1,172 | -3,262 | -1,604 |
| PEER-GAP-SHARE | 50,754 | 17/19 | -3,413 | 58,523 | 33/30 | -0,836 | -0,678 | -2,283 | -0,823 |
| PEER-GAP-INV | 50,272 | 27/31 | -4,774 | 56,817 | 54/64 | -3,405 | -2,147 | -4,655 | -2,770 |
| PEER-GAP-ROT | 50,655 | 22/24 | -3,791 | 57,175 | 31/36 | -2,342 | -2,422 | -4,133 | -2,634 |
| PEER-GAP-LAG | 52,367 | 18/14 | -1,872 | 60,080 | 34/19 | 1,003 | 1,294 | -0,741 | 0,809 |
| PEER-GAP-MAX | 50,472 | 16/19 | -3,801 | 58,272 | 32/31 | -0,733 | -1,177 | -2,567 | -0,935 |
| PEER-GAP-JOINT | 51,769 | 14/12 | -1,633 | 58,205 | 19/16 | -0,386 | -0,759 | -2,497 | -1,380 |
| PEER-SHARE-LAG | 52,766 | 27/21 | -1,128 | 59,541 | 55/40 | -0,306 | 0,046 | -1,764 | -0,157 |

## Diagnostics et limites

- GAP-RANK et GAP-LAG diffèrent en code sur 71/365 et 131/731 origines BTC, et GAP-RANK/GAP-SHARE sur 37/365 et 79/731 ; 36 vecteurs de décision distincts sur 38, états inédits GAP-LAG 9 puis 13 occurrences. La part retardée du gap vaut 59,541 % sur récent mais borne −0,306 vs LAST. L'écart entre variété des codes et interventions reste important.
- 3/80 bornes positives LAST (deux témoins retardés et ETH GAP-MAX). 1/80 contre LAST et COUNT, aucun contre LAST, COUNT, BODY-POS et VOL-RANK simultanément. Le gain de classe0 du témoin retardé est digne de diagnostic, mais il dégrade la classe1 et échoue au transport ; ne pas sélectionner ses sept jours avec le MONITOR. Évaluer une éventuelle source réelle d'information distincte et contrôler la direction de LAST plutôt que rechercher le meilleur décalage. Aucun 60 % confirmé.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures agrégées sélectionnées](metrics.json).
